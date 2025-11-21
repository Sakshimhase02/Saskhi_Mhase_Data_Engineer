import pandas as pd
import matplotlib.pyplot as plt

# Load Cleaned Data

recipes = pd.read_csv("recipe.csv")
ingredients = pd.read_csv("ingredients.csv")
steps = pd.read_csv("steps.csv")
interactions = pd.read_csv("interactions_clean.csv")

# A helper function to save histogram
def save_histogram(values, title, xlabel, filename):
    plt.figure(figsize=(10,5))
    plt.hist(values, bins=10)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig(filename)     # <-- SAVES IMAGE
    plt.close()
    print(f"Saved: {filename}")


# 1. Top Ingredients (convert to histogram values)


top_ing = ingredients['item'].value_counts().head(10)
save_histogram(
    top_ing.values,
    "Histogram: Top 10 Ingredients",
    "Ingredients (Frequency)",
    "hist_top_ingredients.png"
)

# 2. Preparation Time

if 'prep_time' in recipes.columns:
    save_histogram(
        recipes['prep_time'].dropna(),
        "Histogram: Preparation Time",
        "Prep Time (Minutes)",
        "hist_prep_time.png"
    )

# 3. Difficulty Distribution


if 'difficulty' in recipes.columns:
    diff_counts = recipes['difficulty'].value_counts()
    save_histogram(
        diff_counts.values,
        "Histogram: Difficulty Levels",
        "Difficulty",
        "hist_difficulty.png"
    )

# 4. Likes Distribution

if 'total_likes' in recipes.columns:
    save_histogram(
        recipes['total_likes'].dropna(),
        "Histogram: Recipe Likes",
        "Likes",
        "hist_likes.png"
    )

# 5. Most Viewed Recipes

top_viewed = interactions[interactions['interaction_type']=="view"]['recipe_name'].value_counts().head(10)
save_histogram(
    top_viewed.values,
    "Histogram: Most Viewed Recipes",
    "Views",
    "hist_top_viewed.png"
)

# 6. Most Liked Recipes

top_liked = interactions[interactions['interaction_type']=="like"]['recipe_name'].value_counts().head(10)
save_histogram(
    top_liked.values,
    "Histogram: Most Liked Recipes",
    "Likes",
    "hist_top_liked.png"
)

# 7. Most Cook Attempts

top_cook = interactions[interactions['interaction_type']=="cook_attempt"]['recipe_name'].value_counts().head(10)
save_histogram(
    top_cook.values,
    "Histogram: Top Cook Attempts",
    "Cook Attempts",
    "hist_cook_attempts.png"
)

# 8. Ingredients in High Engagement Recipes

eng = interactions.groupby("recipe_name")["interaction_type"].count().reset_index()
high_eng = eng.sort_values("interaction_type", ascending=False).head(10)
top_names = high_eng["recipe_name"].tolist()

top_ing_engage = ingredients[ingredients['recipe_id'].isin(top_names)]['item'].value_counts().head(10)
save_histogram(
    top_ing_engage.values,
    "Histogram: Ingredients in High Engagement Recipes",
    "Ingredient Frequency",
    "hist_ing_engagement.png"
)

# 9. Steps Per Recipe

steps_count = steps.groupby("recipe_id")["step_no"].count()
save_histogram(
    steps_count.values,
    "Histogram: Steps Per Recipe",
    "Steps",
    "hist_steps.png"
)

# 10. Ingredients Per Recipe

ingredients_count = ingredients.groupby("recipe_id")["item"].count()
save_histogram(
    ingredients_count.values,
    "Histogram: Ingredients Per Recipe",
    "Ingredients",
    "hist_ingredients.png"
)

print("\n✅ All histogram images saved successfully in your folder!")
