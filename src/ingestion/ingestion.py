import os
from pathlib import Path
from config.config import settings
from langchain_community.document_loaders import PyPDFLoader
from dotenv import load_dotenv
load_dotenv()

# read documents
def ingest_documents(files: list[str]) -> list:
    try:
        docs = []
        for file in files:
            loader = PyPDFLoader(file)
            doc = loader.load()
            docs.extend(doc)
        return docs
    except Exception as e:
        print(f"Error ingesting documents: {e}")
        return []

if __name__ == "__main__":
    docs = ingest_documents(settings.DATA_RAW_DIR.glob("*.pdf"))
    print(len(docs))