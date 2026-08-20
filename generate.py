from foundry_local_sdk import Configuration, FoundryLocalManager
from retrieval import get_top_chunks

def get_chat_client():
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model("phi-3.5-mini")
    model.download(lambda p: print(f"\rDownloading: {p:.1f}%", end="", flush=True))
    print()
    model.load()
    return model.get_chat_client()

def answer_query(query, top_k=3):
    results = get_top_chunks(query, top_k=top_k)
    context = "\n\n".join(chunk_text for _, _, chunk_text in results)

    system_prompt = (
        "Answer the user's question using only the context below. "
        "If the answer is not in the context, say 'I don't know based on the provided documents.'\n\n"
        f"Context:\n{context}"
    )

    chat_client = get_chat_client()
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": query},
    ]
    response = chat_client.complete_chat(messages)
    return response.choices[0].message.content

if __name__ == "__main__":
    query = "What is RAG?"
    answer = answer_query(query)
    print(f"\nQuestion: {query}")
    print(f"Answer: {answer}")