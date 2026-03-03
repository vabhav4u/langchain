from rag_chain import build_rag_chain

def main():

    chain = build_rag_chain()

    while True:
        query = input("\nAsk a question (type 'exit' to quit): ")

        if query.lower() == "exit":
            break

        response = chain.run(query)
        print("\nResponse:\n", response)


if __name__ == "__main__":
    main()