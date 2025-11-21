import pandas as pd

# Load the interactions CSV
interactions = pd.read_csv("interactions.csv")

# Strip whitespace from interaction_type
interactions["interaction_type"] = interactions["interaction_type"].astype(str).str.strip()

# Replace empty strings or "nan" strings with default "view"
interactions["interaction_type"] = interactions["interaction_type"].replace({"": "view", "nan": "view"})

# Replace actual NaN values with "view"
interactions["interaction_type"] = interactions["interaction_type"].fillna("view")

# Make everything lowercase to match validation rules
interactions["interaction_type"] = interactions["interaction_type"].str.lower()

# Save back to a clean CSV
interactions.to_csv("interactions_clean.csv", index=False)

print("Cleaned interactions CSV saved as 'interactions_clean.csv'")
