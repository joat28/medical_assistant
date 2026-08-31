from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from langchain_text_splitters import RecursiveCharacterTextSplitter

from config.config import settings
from src.ingestion.ingestion import ingest_documents

load_dotenv()

embedding_engine = OpenAIEmbeddings(model=settings.OPEN_AI_EMBEDDINGS_MODEL)
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=settings.CHUNK_SIZE,
    chunk_overlap=settings.CHUNK_OVERLAP,
)


def index_documents(docs: list) -> None:
    chunks = text_splitter.split_documents(docs)
    QdrantVectorStore.from_documents(
        documents=chunks,
        embedding=embedding_engine,
        url=settings.QDRANT_URL,
        collection_name=settings.QDRANT_COLLECTION,
    )
    print(f"Indexed {len(chunks)} chunks into '{settings.QDRANT_COLLECTION}'.")


if __name__ == "__main__":
    pdfs = list(settings.DATA_RAW_DIR.glob("*.pdf"))
    docs = ingest_documents(pdfs)
    index_documents(docs)
