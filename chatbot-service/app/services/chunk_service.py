from datetime import datetime, timezone
from bson import ObjectId

from app.database.mongodb import mongodb
from app.models.chunk import ChunkModel


chunks_collection = mongodb.get_collection("chunks")


def create_chunks(chunks: list[ChunkModel]):

    if not chunks:
        return []

    now = datetime.now(timezone.utc)

    chunks_data = []

    for chunk in chunks:

        chunk_data = chunk.model_dump(
            by_alias=True,
            exclude={"id", "created_at", "updated_at"}
        )

        chunk_data["documentId"] = ObjectId(
            chunk.document_id
        )

        chunk_data["createdAt"] = now
        chunk_data["updatedAt"] = now

        chunks_data.append(chunk_data)

    result = chunks_collection.insert_many(chunks_data)

    for chunk, inserted_id in zip(chunks, result.inserted_ids):
        chunk.id = str(inserted_id)
        chunk.created_at = now
        chunk.updated_at = now

    return chunks


def get_chunks_by_document_id(document_id: str):

    if not ObjectId.is_valid(document_id):
        return []

    chunks = chunks_collection.find({
        "documentId": ObjectId(document_id)
    }).sort("chunkIndex", 1)

    result = []

    for chunk in chunks:

        chunk["_id"] = str(chunk["_id"])
        chunk["documentId"] = str(chunk["documentId"])

        result.append(
            ChunkModel.model_validate(chunk)
        )

    return result


def delete_chunks_by_document_id(document_id: str):

    if not ObjectId.is_valid(document_id):
        return 0

    result = chunks_collection.delete_many({
        "documentId": ObjectId(document_id)
    })

    return result.deleted_count