# main.py
# Entry point — interactive chatbot

from data_loader import load_excel
from document_builder import build_documents
from vector_store import get_or_create_vector_store
from chatbot_engine import get_llm, get_prompt, answer_question


def main():
    print("=" * 60)
    print("Excel Chatbot — Employee Q&A")
    print("=" * 60)

    print("\nInitializing...\n")

    df = load_excel()
    docs = build_documents(df)
    vectorstore = get_or_create_vector_store(docs)
    llm = get_llm()
    prompt = get_prompt()

    print("\n" + "=" * 60)
    print("Chatbot ready. Ask anything about the employees.")
    print("Type 'exit' or 'quit' to leave.")
    print("=" * 60 + "\n")

    while True:
        try:
            question = input("\nYou: ").strip()

            if not question:
                continue

            if question.lower() in ["exit", "quit", "bye"]:
                print("Goodbye, Pankaj.")
                break

            print("\nThinking...\n")
            answer, sources = answer_question(vectorstore, llm, prompt, question)

            print(f"Bot: {answer}")
            names = ", ".join([doc.metadata.get("name", "Unknown") for doc in sources])
            print(f"\n(Based on data from: {names})")

        except KeyboardInterrupt:
            print("\n\nGoodbye.")
            break
        except Exception as e:
            print(f"\nError: {e}")
            print("Please try again with a different question.")


if __name__ == "__main__":
    main()