from app.ingestion.loader import load_pdf
from app.ingestion.splitter import split_documents


def process_pdf(file_path: str):

    documents = load_pdf(file_path)

    chunks = split_documents(
        documents,
        chunk_size=500,
        chunk_overlap=100
    )

    return chunks
