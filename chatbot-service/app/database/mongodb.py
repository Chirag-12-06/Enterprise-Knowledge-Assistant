from pymongo import MongoClient
from pymongo.database import Database

from app.config.settings import settings


class MongoDB:

    def __init__(self):
        self.client = MongoClient(
            settings.MONGODB_URI,
            serverSelectionTimeoutMS=5000
        )

        self.database: Database = self.client[
            settings.DATABASE_NAME
        ]

    def get_collection(self, collection_name: str):
        return self.database[collection_name]

    def close(self):
        self.client.close()

    def connect(self):
        try:
            self.client.admin.command("ping")

            self.get_collection("documents").create_index(
                "fileHash",
                unique=True
            )

            print("MongoDB Atlas connected successfully!")

        except Exception as error:
            print(f"MongoDB connection failed: {error}")
            raise


mongodb = MongoDB()
