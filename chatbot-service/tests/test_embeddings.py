from app.embeddings.model import embedding_model

documents = [
    "Enterprise knowledge management system.",
    "Retrieval augmented generation uses external documents."
]

document_vectors = embedding_model.embed_documents(documents)

query_vector = embedding_model.embed_query(
    "What is enterprise knowledge management?"
)

print("Documents:", len(document_vectors))
print("Document dimensions:", len(document_vectors[0]))
print("Query dimensions:", len(query_vector))
print("Normalized:", sum(x * x for x in query_vector) ** 0.5)
