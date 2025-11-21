import firebase_admin
from firebase_admin import credentials, firestore
from datetime import datetime
import random

# Initialize Firebase
cred = credentials.Certificate('serviceAccountKey.json')
firebase_admin.initialize_app(cred)
db = firestore.client()

# Fetch users and recipes
users = [doc.id for doc in db.collection("users").stream()]
recipes = [doc.id for doc in db.collection("recipes").stream()]

interaction_types = ["view", "like", "cook_attempt"]

def add_interaction(recipe_name, user_id, interaction_type=None, notes=None):
    # If interaction_type is None, pick a random one
    if interaction_type not in interaction_types:
        interaction_type = random.choice(interaction_types)

    timestamp_str = datetime.now().strftime("%Y%m%d%H%M%S%f")
    doc_id = f"{recipe_name.replace(' ', '_')}_{user_id}_{timestamp_str}"

    data = {
        "interaction_id": doc_id,
        "recipe_name": recipe_name,
        "user_id": user_id,
        "interaction_type": interaction_type,
        "timestamp": datetime.now()
    }
    if interaction_type == "cook_attempt":
        if not notes:
            notes = random.choice(["Came out tasty!", "Too spicy", "Perfect texture"])
        data["notes"] = notes

    db.collection("interactions").document(doc_id).set(data)
    print(f"Added {interaction_type} for {recipe_name} by {user_id}")

# Generate interactions
for recipe in recipes:
    for _ in range(random.randint(2, 5)):
        user = random.choice(users)
        add_interaction(recipe, user)

