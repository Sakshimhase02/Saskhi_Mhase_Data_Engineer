import pandas as pd

# Load CSV Files

recipes = pd.read_csv("recipe.csv")
ingredients = pd.read_csv("ingredients.csv")
steps = pd.read_csv("steps.csv")
interactions = pd.read_csv("interactions_clean.csv")

report = []


# 1. VALIDATION RULES


def check_required_fields(df, fields, df_name):
    errors = []
    for field in fields:
        missing = df[df[field].isnull()]
        for _, row in missing.iterrows():
            errors.append(f"{df_name}: Missing required field '{field}' in record {row.to_dict()}")
    return errors

def check_positive_numeric(df, field, df_name):
    errors = []
    invalid = df[df[field] <= 0]
    for _, row in invalid.iterrows():
        errors.append(f"{df_name}: Field '{field}' must be positive -> {row.to_dict()}")
    return errors

def check_non_empty_array(df, field, df_name):
    errors = []
    for _, row in df.iterrows():
        if pd.isna(row[field]) or str(row[field]).strip() == "":
            errors.append(f"{df_name}: '{field}' must not be empty -> {row.to_dict()}")
    return errors

def check_valid_interaction_type(df):
    valid_types = ["view", "like", "cook_attempt"]
    errors = []
    for _, row in df.iterrows():
        if row["interaction_type"] not in valid_types:
            errors.append(f"Interactions: Invalid interaction_type '{row['interaction_type']}' -> {row.to_dict()}")
    return errors

# 2. APPLY VALIDATION RULES


# Recipes Validation
report += check_required_fields(recipes, ["recipe_id", "description", "servings", "author_id"], "Recipes")
report += check_positive_numeric(recipes, "servings", "Recipes")
report += check_non_empty_array(recipes, "tags", "Recipes")

# Ingredients Validation
report += check_required_fields(ingredients, ["recipe_id", "item", "quantity"], "Ingredients")

# Steps Validation
report += check_required_fields(steps, ["recipe_id", "step_no", "step_text"], "Steps")
report += check_positive_numeric(steps, "step_no", "Steps")

# Interactions Validation
report += check_required_fields(interactions, ["interaction_id", "recipe_name", "user_id", "interaction_type"], "Interactions")
report += check_valid_interaction_type(interactions)


# 3. BUILD REPORT

valid_count = (
    recipes.shape[0] +
    ingredients.shape[0] +
    steps.shape[0] +
    interactions.shape[0]
) - len(report)

total_records = (
    recipes.shape[0] +
    ingredients.shape[0] +
    steps.shape[0] +
    interactions.shape[0]
)

# Save report to UTF-8 file
with open("validation_report.txt", "w", encoding="utf-8") as f:
    f.write("🔥 DATA QUALITY VALIDATION REPORT\n\n")
    f.write(f"Total Records Checked: {total_records}\n")
    f.write(f"Valid Records: {valid_count}\n")
    f.write(f"Invalid Records: {len(report)}\n\n")

    if len(report) == 0:
        f.write("🎉 All records passed validation successfully!")
    else:
        f.write("❌ INVALID RECORDS:\n")
        for error in report:
            f.write(f"- {error}\n")

# Console output (Unicode-free)
print(f"Validation complete! Total Records: {total_records}, Valid: {valid_count}, Invalid: {len(report)}")
print("Check 'validation_report.txt' for full details.")
