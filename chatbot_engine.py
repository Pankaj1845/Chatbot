# chatbot_engine.py
# The "brain" — combines retriever (ChromaDB) + LLM (Llama 3.1)

from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from config import LLM_MODEL, OLLAMA_BASE_URL


def get_llm():
    """Initialize the Llama 3.1 model."""
    print(f" Loading LLM: {LLM_MODEL}")
    return ChatOllama(
        model=LLM_MODEL,
        base_url=OLLAMA_BASE_URL,
        temperature=0.2  # Lower = more factual / less creative
    )


def get_prompt():
    """The instructions we give Llama for each question."""
    return ChatPromptTemplate.from_template("""
You are a helpful assistant that answers questions about employees of XYZ Bank.
Answer the user's question using ONLY the data below.
If the answer is not in the data, say "I couldn't find that information in the employee database."
Be concise, friendly, and accurate.

EMPLOYEE DATA:
{context}

USER QUESTION: {question}

ANSWER:
""")


def answer_question(vectorstore, llm, prompt, question, k=5):
    """Take a user question, retrieve relevant employees, generate an answer."""
    # Step 1: Retrieve relevant employees from ChromaDB
    relevant_docs = vectorstore.similarity_search(question, k=k)
    
    # Step 2: Combine their profiles as context
    context = "\n\n---\n\n".join([doc.page_content for doc in relevant_docs])
    
    # Step 3: Format the prompt with context + question
    final_prompt = prompt.format(context=context, question=question)
    
    # Step 4: Send to Llama 3.1 and get response
    response = llm.invoke(final_prompt)
    
    return response.content, relevant_docs