import firebase_admin
from firebase_admin import credentials, firestore
from datetime import datetime
import random

# Initialize Firebase
cred = credentials.Certificate('serviceAccountKey.json')
firebase_admin.initialize_app(cred)
db = firestore.client()


# Sample Users Data
users_data = [
    {"user_id": "user_001", "name": "Sakshi Mhase", "email": "sakshi@example.com"},
    {"user_id": "user_002", "name": "Rahul Patil", "email": "rahul@example.com"},
    {"user_id": "user_003", "name": "Neha Sharma", "email": "neha@example.com"},
    {"user_id": "user_004", "name": "Amit Joshi", "email": "amit@example.com"},
    {"user_id": "user_005", "name": "Priya Deshmukh", "email": "priya@example.com"}
]

# Insert Users into Firestore
for user in users_data:
    user_doc = {
        "user_id": user["user_id"],
        "name": user["name"],
        "email": user["email"],
    }
    db.collection("users").document(user["user_id"]).set(user_doc)
    print(f"Inserted user: {user['name']} with ID: {user['user_id']}")
