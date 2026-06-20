# vector_store.py
# Embeds documents using Ollama and stores them in ChromaDB

import os
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from config import EMBEDDING_MODEL, CHROMA_DB_PATH, COLLECTION_NAME, OLLAMA_BASE_URL



def get_embeddings():
    print(f" Loading embedding model: {EMBEDDING_MODEL}")
    return OllamaEmbeddings(
        model=EMBEDDING_MODEL,
        base_url=OLLAMA_BASE_URL
    )

def build_vector_store(documents):
    """Embed documents and store in ChromaDB."""
    embeddings = get_embeddings()

    print(f" Creating ChromaDB at: {CHROMA_DB_PATH}")
    print(f" Embedding {len(documents)} documents... (this may take 2-5 min)")

    vectorstore = Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        collection_name=COLLECTION_NAME,
        persist_directory=CHROMA_DB_PATH,
    )

    print(" ChromaDB built successfully!")
    return vectorstore


def load_vector_store():
    """Load existing ChromaDB from disk (no re-embedding)."""
    embeddings = get_embeddings()

    print(f" Loading existing ChromaDB from: {CHROMA_DB_PATH}")
    vectorstore = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=CHROMA_DB_PATH,
    )

    count = vectorstore._collection.count()
    print(f" Loaded ChromaDB with {count} documents")
    return vectorstore


def get_or_create_vector_store(documents=None):
    """Smart loader: load if exists, else build fresh."""
    if os.path.exists(CHROMA_DB_PATH) and os.listdir(CHROMA_DB_PATH):
        print("  ChromaDB already exists — loading from disk")
        return load_vector_store()
    else:
        if documents is None:
            raise ValueError("No documents provided to build ChromaDB!")
        print(" ChromaDB not found — building fresh")
        return build_vector_store(documents)


# ---------- Test this file independently ----------
if __name__ == "__main__":
    from data_loader import load_excel
    from document_builder import build_documents

    print("=" * 60)
    print(" Testing vector_store.py")
    print("=" * 60)

    df = load_excel()
    docs = build_documents(df)

    vectorstore = get_or_create_vector_store(docs)

    # Quick search test
    print("\n Test query: 'Managing Director in Charlotte'")
    print("-" * 50)
    results = vectorstore.similarity_search("Managing Director in Charlotte", k=2)
    for i, doc in enumerate(results, 1):
        print(f"\n Match {i} (name: {doc.metadata.get('name')}):")
        print(doc.page_content[:400])
        print("...")