import json
import sqlite3
import numpy as np
from ingest import get_embedding_client

def cosine_similarity(vector_a, vector_b):
    a = np.array(vector_a)
    b = np.array(vector_b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def get_top_chunks(query, top_k=3, db_path="rag_database.db"):
    embedding_client = get_embedding_client()
    query_result = embedding_client.generate_embeddings([query])
    query_vector = query_result.data[0].embedding

    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()
    cursor.execute("SELECT file_name, chunk_text, vector FROM chunks")
    rows = cursor.fetchall()
    connection.close()

    scored = []
    for file_name, chunk_text_value, vector_json in rows:
        chunk_vector = json.loads(vector_json)
        score = cosine_similarity(query_vector, chunk_vector)
        scored.append((score, file_name, chunk_text_value))

    scored.sort(key=lambda x: x[0], reverse=True)
    return scored[:top_k]

if __name__ == "__main__":
    query = "What is RAG?"
    results = get_top_chunks(query)
    print(f"\nQuery: {query}")
    for score, file_name, chunk_text_value in results:
        print(f"\n[{score:.3f}] {file_name}")
        print(f"  {chunk_text_value[:100]}...")