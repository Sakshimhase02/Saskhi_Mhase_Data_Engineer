* * * * *

**SECTION 1 --- INTRODUCTION**
============================

Modern recipe applications handle thousands of recipes, ingredients, user interactions, and behavioral metrics. To maintain data quality and perform meaningful analytics, a structured pipeline is required.\
This project focuses on building an end-to-end data pipeline consisting of:

-   Data modeling

-   Firebase storage

-   ETL (Extract--Transform--Load)

-   Data cleaning & validation

-   Dataset normalization

-   Exploratory Data Analysis (EDA)

-   Insights & reporting

The system uses **candidate's own recipe (Veg Drumsticks)** as seed data and generates **synthetic users, interactions, and recipes**.

The final outcome is a fully cleaned dataset, charts, and insights that reflect user behavior and recipe performance.

* * * * *

🔧 2. Setup Instructions
========================

✅ Step 1 --- Install Required Libraries
-------------------------------------

Open terminal:

`pip install firebase-admin pandas`

* * * * *

✅ Step 2 --- Add Firebase Service Key/Firebase setup
-----------------------------------

Place your downloaded Firebase key in project folder:

Go to Firebase Console → Project Settings → Service Accounts.

Click "Generate New Private Key".

Download the JSON file and rename it to serviceAccount.json.

Place it in the project root directory.

Do NOT upload this file to GitHub.

`serviceAccountKey.json`

* * * * *

✅ Step 3 --- Run Scripts in Order
-------------------------------

### 1️⃣ Insert Data Into Firebase

`python export_recipes.py
python export_users.py
python export_interactions.py`

### 2️⃣ Export Firestore Data to CSV

`python firebase_to_csv.py`

### 3️⃣ Clean Interaction Data

`python clean_interactions.py`

### 4️⃣ Validate Datasets

`python validate_data.py`

Output generated:

-   **validation_report.txt**

### 5️⃣ Run Analytics

`python analytics.py`

**SECTION 2 --- PROJECT OBJECTIVES**
==================================

The goals of this project are:

### **Functional Objectives**

1.  Design a clean and scalable **data model** for recipes.

2.  Create synthetic but realistic **users, interactions, ingredients, and steps**.

3.  Build a **data cleaning and validation engine**.

4.  Normalize Firestore-like data into **CSV tables**.

5.  Implement a **data analytics module** using Pandas.

6.  Generate meaningful **charts, metrics, and insights**.

### **Technical Objectives**

1.  Apply Python ETL patterns.

2.  Work with structured CSV data.

3.  Perform EDA using Pandas and Matplotlib.

4.  Produce analytics-ready datasets.

5.  Maintain data integrity using validation rules.

* * * * *

**SECTION 3 --- PROJECT WORKFLOW (HIGH-LEVEL FLOW DIAGRAM)**
==========================================================

 `┌────────────────────┐
                │ 1. Data Modeling   │
                └─────────┬──────────┘
                          │
                ┌─────────▼──────────┐
                │ 2. Firebase Source │
                │    Data Setup      │
                └─────────┬──────────┘
                          │
                ┌─────────▼──────────┐
                │ 3. ETL Pipeline    │
                │ (Extract & Clean)  │
                └─────────┬──────────┘
                          │
                ┌─────────▼──────────┐
                │ 4. Validation       │
                │   Engine            │
                └─────────┬──────────┘
                          │
                ┌─────────▼──────────┐
                │ 5. Normalized CSV  │
                │    Generation      │
                └─────────┬──────────┘
                          │
                ┌─────────▼──────────┐
                │ 6. Analytics (EDA) │
                └─────────┬──────────┘
                          │
                ┌─────────▼──────────┐
                │ 7. Reports & Charts│
                └─────────────────────┘`

* * * * *

**SECTION 4 --- DATA MODELING (DETAILED)**
========================================

This project uses a hybrid model combining:

-   Firestore-style denormalized documents

-   Normalized CSV tables for analytics

* * * * *

**4.1 Entity Relationship Diagram (Textual ERD)**
-------------------------------------------------

`USERS (user_id)
    1 ──── *
INTERACTIONS (interaction_id)
    * ──── 1
RECIPES (recipe_id)
    1 ──── * INGREDIENTS (recipe_id)
    1 ──── * STEPS (recipe_id)`

* * * * *

**4.2 Schema Definitions**
--------------------------

### **A. Recipes Table**

| Field | Type | Description |
| --- | --- | --- |
| recipe_id | string | Primary key |
| name | string | Recipe title |
| description | string | Details |
| servings | int | No. of servings |
| prep_time | int | Minutes |
| difficulty | easy/medium/hard | Optional |
| tags | list | Category tags |
| author_id | string | Reference to users |
| total_views | int | Aggregated |
| total_likes | int | Aggregated |
| total_cook_attempts | int | Aggregated |

* * * * *

### **B. Ingredients Table**

| Field | Type | Description |
| --- | --- | --- |
| recipe_id | string | FK |
| item | string | Ingredient name |
| quantity | string | e.g., "150 g" |

* * * * *

### **C. Steps Table**

| Field | Type | Description |
| --- | --- | --- |
| recipe_id | string | FK |
| step_no | int | Order index |
| step_text | string | Instruction |

* * * * *

### **D. Users Table**

| Field | Type |
| --- | --- |
| user_id | string |
| name | string |
| email | string |
| joined_on | date |

* * * * *

### **E. Interactions Table**

| Field | Type |
| --- | --- |
| interaction_id | string |
| recipe_id | string |
| recipe_name | string |
| user_id | string |
| interaction_type | view/like/cook_attempt |
| notes | string |
| timestamp | ISO string |

* * * * *

**SECTION 5 --- DATA GENERATION**
===============================

### **5.1 Candidate Recipe**

The seed data is your own recipe **Veg Drumsticks**.

Ingredients & steps entered manually, then exported to data pipeline.

* * * * *

### **5.2 Synthetic Recipes (15--20 items)**

Auto-generated with:

-   Random recipe names

-   Random difficulty levels

-   Synthetic tags

-   Random ingredients

* * * * *

### **5.3 Synthetic Users (10--20 users)**

Used to simulate:

-   views

-   likes

-   cook attempts

* * * * *

### **5.4 Auto-generated Interactions**

Random selection:

-   user_id

-   recipe_id

-   timestamps

-   interaction types

This creates realistic behavioral analytics.

* * * * *

**SECTION 6 --- ETL PIPELINE (Extract → Transform → Load)**
=========================================================

`RAW Firestore-like Data
        │
        ▼
Extract using Python
        │
        ▼
Clean & Standardize Fields
        │
        ▼
Validate (missing, invalid, inconsistent)
        │
        ▼
Normalize into Tables
        │
        ▼
Export to Final Structured CSVs`

* * * * *

**SECTION 7 --- VALIDATION ENGINE**
=================================

You implemented validation rules for:

### **Recipe Validation**

-   Non-null fields

-   Positive servings

-   Prep time must be numeric

### **Ingredients Validation**

-   Quantity not empty

-   Ingredient name must be string

### **Steps Validation**

-   Step number ordered

-   Text not empty

### **Interactions Validation**

-   interaction_type ∈ {view, like, cook_attempt}

-   Valid timestamp

A summary is stored in **validation_report.txt**.

* * * * *

**SECTION 8 --- FINAL CLEANED DATASET STRUCTURE**
===============================================

### **8.1 Final Files**

| File Name | Description |
| --- | --- |
| recipe.csv | Clean recipes |
| ingredients.csv | Normalized ingredients |
| steps.csv | Ordered steps |
| interactions_clean.csv | Cleaned interactions |

* * * * *

**SECTION 9 --- ANALYTICS & EDA**
===============================

Metrics computed:

### **1\. Most common ingredients**

Uses `value_counts()`.

### **2\. Average preparation time**

Mean of prep_time column.

### **3\. Difficulty distribution**

Histogram / bar chart.

### **4\. Correlation between prep_time & likes**

Correlation matrix.

### **5\. Top viewed recipes**

Based on interactions.

### **6\. Most liked recipes**

### **7\. Most attempted recipes**

### **8\. Ingredients in high-engagement recipes**

### **9\. Average steps per recipe**

### **10\. Average ingredients per recipe**

Charts generated using:

-   Matplotlib

-   Histograms

-   Bar charts

-   Scatter plots

-   Pie charts

* * * * *

**SECTION 10 --- RESULTS & INSIGHTS**
===================================

Main findings include:

-   Some ingredients frequently appear (potato, onion, oil).

-   Recipes with shorter prep time tend to get more likes.

-   Difficulty is skewed towards "easy."

-   Some recipes attract more engagement due to ingredient familiarity.

* * * * *

**SECTION 11 --- CONCLUSION**
===========================

This project successfully delivers a complete **data engineering + analytics pipeline**, including:

-   Structured data model

-   Cleaned datasets

-   Validation checks

-   Normalized CSV exports

-   Analytical insights & charts

Your own recipe played a central role as the seed dataset, ensuring personalization and originality.

* * * * *

**SECTION 12 --- FUTURE WORK**
============================

You can extend this project by adding:

-   Sentiment analysis from user notes

-   Recommendation engine

-   Firebase → BigQuery connector

-   Dashboard in Power BI / Tableau

**AUTHOR**
Sakshi Mhase