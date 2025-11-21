import pandas as pd

# Load Cleaned Data

recipes = pd.read_csv("recipe.csv")
ingredients = pd.read_csv("ingredients.csv")
steps = pd.read_csv("steps.csv")
interactions = pd.read_csv("interactions_clean.csv")  # cleaned interactions

# 1. Most Common Ingredients

top_ingredients = ingredients['item'].value_counts().head(10)
print("1️⃣ Top 10 Ingredients:\n", top_ingredients)

# 2. Average Preparation Time

if 'prep_time' in recipes.columns:
    avg_prep_time = recipes['prep_time'].mean()
    print("\n2️⃣ Average Preparation Time:", avg_prep_time, "minutes")
else:
    print("\n2️⃣ 'prep_time' column not found in recipes.")

# 3. Difficulty Distribution

if 'difficulty' in recipes.columns:
    difficulty_dist = recipes['difficulty'].value_counts()
    print("\n3️⃣ Difficulty Distribution:\n", difficulty_dist)
else:
    print("\n3️⃣ 'difficulty' column not found in recipes.")

# 4. Correlation Between Prep Time and Likes

if 'prep_time' in recipes.columns and 'total_likes' in recipes.columns:
    correlation = recipes[['prep_time', 'total_likes']].corr().iloc[0,1]
    print("\n4️⃣ Correlation between prep time and likes:", correlation)
else:
    print("\n4️⃣ Cannot compute correlation; required columns missing.")

# 5. Most Frequently Viewed Recipes

top_viewed = interactions[interactions['interaction_type']=='view']['recipe_name'].value_counts().head(10)
print("\n5️⃣ Top Viewed Recipes:\n", top_viewed)

# 6. Recipes with Most Likes

top_liked = interactions[interactions['interaction_type']=='like']['recipe_name'].value_counts().head(10)
print("\n6️⃣ Top Liked Recipes:\n", top_liked)

# 7. Recipes with Most Cook Attempts

top_cook_attempts = interactions[interactions['interaction_type']=='cook_attempt']['recipe_name'].value_counts().head(10)
print("\n7️⃣ Recipes with Most Cook Attempts:\n", top_cook_attempts)

# 8. Ingredients Associated with High Engagement

engagement = interactions.groupby('recipe_name')['interaction_type'].count().reset_index()
high_engagement = engagement.sort_values('interaction_type', ascending=False).head(10)
top_recipes = high_engagement['recipe_name'].tolist()

top_ingredients_engagement = ingredients[ingredients['recipe_id'].isin(top_recipes)]
print("\n8️⃣ Ingredients in High Engagement Recipes:\n", top_ingredients_engagement['item'].value_counts())

# 9. Average Steps per Recipe

avg_steps = steps.groupby('recipe_id')['step_no'].count().mean()
print("\n9️⃣ Average Steps per Recipe:", avg_steps)

# 10. Average Ingredients per Recipe

avg_ingredients = ingredients.groupby('recipe_id')['item'].count().mean()
print("\n🔟 Average Ingredients per Recipe:", avg_ingredients)

print("\n✅ Analytics completed. (No CSV files created)")
