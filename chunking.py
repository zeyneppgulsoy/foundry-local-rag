import os

def chunk_text(text, chunk_size=300, overlap=50):
    # Splits text into overlapping chunks of a fixed character length
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end].strip())
        start += chunk_size - overlap
    return chunks

def load_documents(folder_path):
    # Reads all .txt files in the given folder
    documents = []
    for file_name in os.listdir(folder_path):
        if file_name.endswith(".txt"):
            file_path = os.path.join(folder_path, file_name)
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
            documents.append((file_name, content))
    return documents

if __name__ == "__main__":
    docs = load_documents("documents")
    for file_name, content in docs:
        chunks = chunk_text(content)
        print(f"\n{file_name} -> {len(chunks)} chunk(s)")
        for i, chunk in enumerate(chunks):
            print(f"  Chunk {i}: {chunk[:60]}...")