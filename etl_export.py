import firebase_admin
from firebase_admin import credentials, firestore
import pandas as pd
from datetime import datetime

# Initialize Firebase

cred = credentials.Certificate("serviceAccountKey.json")
firebase_admin.initialize_app(cred)
db = firestore.client()

# Export Recipes + Normalize into 3 tables

recipes_ref = db.collection("recipes").stream()

recipe_rows = []
ingredient_rows = []
step_rows = []

for doc in recipes_ref:
    data = doc.to_dict()
    recipe_id = doc.id  # recipe name used as ID

    # -------- Recipes Table --------
    recipe_rows.append({
        "recipe_id": recipe_id,
        "description": data.get("description"),
        "servings": data.get("servings"),
        "author_id": data.get("author_id"),
        "tags": ",".join(data.get("tags", [])),
        "created_on": data.get("created_on"),
        "updated_on": data.get("updated_on"),
        "total_views": data.get("total_views"),
        "total_likes": data.get("total_likes"),
        "total_cook_attempts": data.get("total_cook_attempts")
    })

    # -------- Ingredients Table --------
    for item in data.get("ingredients", []):
        ingredient_rows.append({
            "recipe_id": recipe_id,
            "item": item.get("item"),
            "quantity": item.get("quantity")
        })

    # -------- Steps Table --------
    for index, step in enumerate(data.get("steps", []), start=1):
        step_rows.append({
            "recipe_id": recipe_id,
            "step_no": index,
            "step_text": step
        })

# Export Interactions

interactions_ref = db.collection("interactions").stream()
interaction_rows = []

for doc in interactions_ref:
    data = doc.to_dict()
    interaction_rows.append({
        "interaction_id": doc.id,
        "recipe_name": data.get("recipe_name"),
        "user_id": data.get("user_id"),
        "interaction_type": data.get("interaction_type"),
        "notes": data.get("notes"),
        "timestamp": data.get("timestamp")
    })


# Convert to CSV files

pd.DataFrame(recipe_rows).to_csv("recipe.csv", index=False)
pd.DataFrame(ingredient_rows).to_csv("ingredients.csv", index=False)
pd.DataFrame(step_rows).to_csv("steps.csv", index=False)
pd.DataFrame(interaction_rows).to_csv("interactions.csv", index=False)

print("CSV files generated successfully:")
print("recipe.csv")
print("ingredients.csv")
print("steps.csv")
print("interactions.csv")
