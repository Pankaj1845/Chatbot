# config.py
# ----------------------------------------
# All configuration / settings in one place
# ----------------------------------------

# Path to your Excel file
EXCEL_FILE_PATH = r"C:\Users\pankaj.ez.kumar\OneDrive - Accenture\Emp_Dataset.xlsx"

# Columns we don't need (SharePoint metadata)
COLUMNS_TO_SKIP = ["ID", "Item Type", "Path"]

# Ollama model names
LLM_MODEL = "llama3.1:8b"
EMBEDDING_MODEL = "nomic-embed-text"

# ChromaDB settings (we'll use these in Step 5)
CHROMA_DB_PATH = "./chroma_db"
COLLECTION_NAME = "employees"
OLLAMA_BASE_URL = "http://127.0.0.1:11434"