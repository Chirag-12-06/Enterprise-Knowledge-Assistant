from datetime import datetime, timezone
from bson import ObjectId

from app.database.mongodb import mongodb
from app.models.document import DocumentModel


documents_collection = mongodb.get_collection("documents")


def create_document(document: DocumentModel):

    now = datetime.now(timezone.utc)

    document_data = document.model_dump(
        by_alias=True,
        exclude={"id", "created_at", "updated_at"},
        exclude_none=True
    )

    document_data["createdAt"] = now
    document_data["updatedAt"] = now

    result = documents_collection.insert_one(document_data)

    document.id = str(result.inserted_id)
    document.created_at = now
    document.updated_at = now

    return document


def find_by_file_hash(file_hash: str):

    document = documents_collection.find_one({
        "fileHash": file_hash
    })

    if document:
        document["_id"] = str(document["_id"])

        if document.get("knowledgeBaseId"):
            document["knowledgeBaseId"] = str(
                document["knowledgeBaseId"]
            )

        return DocumentModel.model_validate(document)

    return None


def get_all_documents():

    documents = documents_collection.find().sort(
        "createdAt", -1
    )

    result = []

    for document in documents:

        document["_id"] = str(document["_id"])

        if document.get("knowledgeBaseId"):
            document["knowledgeBaseId"] = str(
                document["knowledgeBaseId"]
            )

        result.append(
            DocumentModel.model_validate(document)
        )

    return result


def get_document_by_id(document_id: str):

    if not ObjectId.is_valid(document_id):
        return None

    document = documents_collection.find_one({
        "_id": ObjectId(document_id)
    })

    if document:
        document["_id"] = str(document["_id"])

        if document.get("knowledgeBaseId"):
            document["knowledgeBaseId"] = str(
                document["knowledgeBaseId"]
            )

        return DocumentModel.model_validate(document)

    return None


def update_chunk_count(document_id: str, chunk_count: int):

    if not ObjectId.is_valid(document_id):
        return False

    result = documents_collection.update_one(
        {"_id": ObjectId(document_id)},
        {
            "$set": {
                "chunkCount": chunk_count,
                "updatedAt": datetime.now(timezone.utc)
            }
        }
    )

    return result.matched_count > 0


def delete_document(document_id: str):

    if not ObjectId.is_valid(document_id):
        return False

    result = documents_collection.delete_one({
        "_id": ObjectId(document_id)
    })

    return result.deleted_count > 0