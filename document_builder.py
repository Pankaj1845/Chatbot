# document_builder.py
# Converts DataFrame rows to LangChain Documents

import pandas as pd
from langchain_core.documents import Document
from config import COLUMNS_TO_SKIP


def build_documents(df):
    useful_columns = [col for col in df.columns if col not in COLUMNS_TO_SKIP]
    print(f" Using {len(useful_columns)} columns (skipped {len(COLUMNS_TO_SKIP)}: {COLUMNS_TO_SKIP})")
    
    documents = []
    for idx, row in df.iterrows():
        text_lines = []
        for col in useful_columns:
            value = row[col]
            if pd.notna(value) and str(value).strip() != "":
                text_lines.append(f"{col}: {value}")
        
        chunk_text = "\n".join(text_lines)
        doc = Document(
            page_content=chunk_text,
            metadata={"row_id": idx, "name": str(row.get("Name", "Unknown"))}
        )
        documents.append(doc)
    
    print(f" Created {len(documents)} documents")
    return documents


if __name__ == "__main__":
    from data_loader import load_excel
    df = load_excel()
    docs = build_documents(df)
    
    print("\n Sample document 1:")
    print("-" * 50)
    print(docs[0].page_content)
    print("Metadata:", docs[0].metadata)
    
    print("\n Sample document 2:")
    print("-" * 50)
    print(docs[1].page_content)
    print("Metadata:", docs[1].metadata)