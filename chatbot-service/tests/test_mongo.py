from app.database.mongodb import mongodb

try:
    mongodb.connect()

    print("Database:", mongodb.database.name)
    print("Collections:", mongodb.database.list_collection_names())

finally:
    mongodb.close()
