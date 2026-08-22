from generate import answer_query

def main():
    print("RAG Assistant (type 'exit' to quit)")
    while True:
        query = input("\nYou: ")
        if query.lower() == "exit":
            break
        answer = answer_query(query)
        print(f"Assistant: {answer}")ex

if __name__ == "__main__":
    main()