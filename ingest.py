import json
import sqlite3
from chunking import load_documents, chunk_text
from foundry_local_sdk import Configuration, FoundryLocalManager

def get_embedding_client():
    try:
        config = Configuration(app_name="foundry_local_rag")
        FoundryLocalManager.initialize(config)
    except Exception:
        pass
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model("qwen3-embedding-0.6b")
    model.download(lambda p: print(f"\rDownloading: {p:.1f}%", end="", flush=True))
    print()
    model.load()
    return model.get_embedding_client()

def ingest_documents(folder_path, db_path="rag_database.db"):
    embedding_client = get_embedding_client()
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()

    documents = load_documents(folder_path)
    total_chunks = 0

    for file_name, content in documents:
        chunks = chunk_text(content)
        result = embedding_client.generate_embeddings(chunks)

        for chunk_text_value, embedding_data in zip(chunks, result.data):
            vector_json = json.dumps(embedding_data.embedding)
            cursor.execute(
                "INSERT INTO chunks (file_name, chunk_text, vector) VALUES (?, ?, ?)",
                (file_name, chunk_text_value, vector_json),
            )
            total_chunks += 1

    connection.commit()
    connection.close()
    print(f"\nIngested {total_chunks} chunks from {len(documents)} documents.")

if __name__ == "__main__":
    ingest_documents("documents")