from bson import ObjectId
from datetime import datetime, timezone

from app.database.mongodb import mongodb


documents_collection = mongodb.get_collection("documents")


def find_by_file_hash(file_hash: str):
    return documents_collection.find_one({
        "fileHash": file_hash
    })


def create_document(
    file_hash: str,
    file_name: str,
    file_path: str
):
    now = datetime.now(timezone.utc)

    document = {
        "fileHash": file_hash,
        "originalFileName": file_name,
        "filePath": file_path,
        "totalChunks": 0,
        "createdAt": now,
        "updatedAt": now
    }

    result = documents_collection.insert_one(document)

    document["_id"] = result.inserted_id

    return document


def get_all_documents():
    return list(
        documents_collection.find().sort("createdAt", -1)
    )


def get_document_by_id(document_id: str):
    if not ObjectId.is_valid(document_id):
        return None

    return documents_collection.find_one({
        "_id": ObjectId(document_id)
    })


def update_chunk_count(document_id: str, total_chunks: int):
    if not ObjectId.is_valid(document_id):
        return False

    result = documents_collection.update_one(
        {"_id": ObjectId(document_id)},
        {
            "$set": {
                "totalChunks": total_chunks,
                "updatedAt": datetime.now(timezone.utc)
            }
        }
    )

    return result.modified_count > 0


def delete_document(document_id: str):
    if not ObjectId.is_valid(document_id):
        return False

    result = documents_collection.delete_one({
        "_id": ObjectId(document_id)
    })

    return result.deleted_count > 0
