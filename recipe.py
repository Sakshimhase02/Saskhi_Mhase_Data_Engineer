import firebase_admin
from firebase_admin import credentials, firestore
import pandas as pd
from datetime import datetime
import random

# Initialize Firebase
cred = credentials.Certificate('serviceAccountKey.json')
firebase_admin.initialize_app(cred)
db = firestore.client()

#  YOUR MAIN RECIPE (Veg Drumsticks)

veg_drumsticks = {
    "name": "Veg Drumsticks",
    "description": "Crispy vegetarian drumsticks made with potatoes, peas, carrots and bread crumbs.",
    "servings": 2,
    "ingredients": [
        {"item": "Boiled potatoes (mashed)", "quantity": "150 g"},
        {"item": "Grated carrots", "quantity": "60 g"},
        {"item": "Boiled green peas", "quantity": "40 g"},
        {"item": "Finely chopped capsicum", "quantity": "30 g"},
        {"item": "Green chili (finely chopped)", "quantity": "1 piece"},
        {"item": "Cornflour", "quantity": "10 g"},
        {"item": "Bread crumbs (for binding)", "quantity": "15 g"},
        {"item": "Bread crumbs (for coating)", "quantity": "40 g"},
        {"item": "Oil (inside mixture)", "quantity": "10 ml"},
        {"item": "Oil for shallow frying", "quantity": "50–70 ml"},
        {"item": "Red chili powder", "quantity": "2 g"},
        {"item": "Garam masala", "quantity": "2 g"},
        {"item": "Cumin powder", "quantity": "2 g"},
        {"item": "Salt", "quantity": "5 g"}
    ],
    "steps": [
        "Add all vegetables and spices to mixing bowl and mix into soft dough.",
        "Divide mixture into 4 portions and shape around ice cream sticks.",
        "Roll drumsticks in bread crumbs to coat evenly.",
        "Heat oil in pan and shallow fry until golden brown and crisp.",
        "Serve hot."
    ],
    "author_id": "user_001",
    "tags": ["Vegetarian", "Snack", "Fried"],
    "created_on": datetime.now(),
    "updated_on": datetime.now(),
    "total_views": 0,
    "total_likes": 0,
    "total_cook_attempts": 0
}

# Insert Veg Drumsticks with document ID as recipe name
db.collection("recipes").document(veg_drumsticks["name"]).set(veg_drumsticks)
print("Inserted Veg Drumsticks recipe ✔")


#  15–20 SYNTHETIC RECIPES

recipe_names = [
    "Paneer Butter Masala", "Dal Tadka", "Masala Dosa", "Aloo Paratha",
    "Chicken Biryani", "Egg Curry", "Vegetable Khichdi", "Chole Bhature",
    "Pav Bhaji", "Sambar Rice", "Mango Lassi", "Poha", "Upma",
    "Fried Rice", "Jeera Rice", "Lemon Rice", "Curd Rice", "Veg Momos",
    "Chilli Paneer", "Masala Maggi"
]

def create_fake_recipe(name):
    return {
        "name": name,
        "description": f"A delicious {name} recipe.",
        "servings": random.choice([1,2,3,4]),
        "ingredients": [
            {"item": "Salt", "quantity": "1 tsp"},
            {"item": "Oil", "quantity": "2 tbsp"},
            {"item": "Water", "quantity": "1 cup"}
        ],
        "steps": [
            "Prepare ingredients.",
            "Cook using standard process.",
            "Serve hot."
        ],
        "author_id": f"user_{random.randint(2,10)}",
        "tags": ["Indian", "Quick"],
        "created_on": datetime.now(),
        "updated_on": datetime.now(),
        "total_views": 0,
        "total_likes": 0,
        "total_cook_attempts": 0
    }

# Insert 15–20 synthetic recipes with document ID as recipe name
for name in recipe_names[:15]:  # take first 15
    db.collection("recipes").document(name).set(create_fake_recipe(name))

print("Inserted 15 synthetic recipes ✔")
