from pymongo import MongoClient
from pymongo.errors import ServerSelectionTimeoutError

# Connect to MongoDB
client = MongoClient(
    "mongodb://localhost:27017/",
    serverSelectionTimeoutMS=5000
)

# Check MongoDB connection
try:
    client.admin.command("ping")
    print("MongoDB connected successfully!")

except ServerSelectionTimeoutError:
    print("MongoDB connection failed!")
    raise

# Create database
db = client["MovieTicketDB"]

# Create collections
movies_collection = db["movies"]
bookings_collection = db["bookings"]
