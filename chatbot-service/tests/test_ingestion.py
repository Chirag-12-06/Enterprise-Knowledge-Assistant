from app.ingestion.pipeline import process_pdf

file_path = "tests/sample/s1.pdf"

chunks = process_pdf(file_path)

print("Total chunks:", len(chunks))

for index, chunk in enumerate(chunks[:3]):

    print(f"\nChunk {index + 1}")

    print("Content:", chunk.page_content[:200])

    print("Metadata:", chunk.metadata)
