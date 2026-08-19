from foundry_local_sdk import Configuration, FoundryLocalManager
import numpy as np

def cosine_similarity(vector_a, vector_b):
    a = np.array(vector_a)
    b = np.array(vector_b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def main():
    config = Configuration(app_name="foundry_local_rag")
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance

    model = manager.catalog.get_model("qwen3-embedding-0.6b")
    model.download(lambda p: print(f"\rDownloading: {p:.1f}%", end="", flush=True))
    print()
    model.load()

    embedding_client = model.get_embedding_client()

    sentences = [
        "The computer is running.",
        "The laptop is on.",
        "I like cold coffee.",
    ]

    result = embedding_client.generate_embeddings(sentences)
    vectors = [item.embedding for item in result.data]

    print("\n--- Similarity Results ---")
    print(f"'{sentences[0]}' vs '{sentences[1]}':", cosine_similarity(vectors[0], vectors[1]))
    print(f"'{sentences[0]}' vs '{sentences[2]}':", cosine_similarity(vectors[0], vectors[2]))

if __name__ == "__main__":
    main()