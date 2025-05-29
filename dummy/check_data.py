import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# Load dataset that was created earlier
file_path = "/mnt/data/user_feature_snapshot.csv"
df = pd.read_csv(file_path)

# ---------------------------------------------------------
# 1. Sanity‑check helpers
# ---------------------------------------------------------
def check_range(col, low=None, high=None):
    if low is not None and (df[col] < low).any():
        print(f"[FAIL] {col}: values below {low}")
    if high is not None and (df[col] > high).any():
        print(f"[FAIL] {col}: values above {high}")
    else:
        print(f"[PASS] {col}: within [{low}, {high}]")

def check_enum(col, allowed):
    invalid = df[~df[col].isin(allowed)][col].unique()
    if len(invalid):
        print(f"[FAIL] {col}: invalid values {invalid}")
    else:
        print(f"[PASS] {col}: all values valid")

# ---------------------------------------------------------
# 2. Validate ranges & enums
# ---------------------------------------------------------
print("=== RANGE CHECKS ===")
check_range("age", 18, 75)
check_range("credit_score", 300, 850)
check_range("digital_engagement_score", 0, 100)
check_range("churn_risk_score", 0, 1)
check_range("product_count", 0, 6)

print("\n=== ENUM CHECKS ===")
check_enum("gender", ["MALE", "FEMALE"])
check_enum("marital_status", ["SINGLE", "MARRIED", "OTHER"])
check_enum("education_level", ["HIGH_SCHOOL", "BACHELOR", "MASTER", "DOCTORATE", "OTHER"])
check_enum("employment_status", ["STUDENT", "EMPLOYED", "SELF_EMPLOYED", "RETIRED", "UNEMPLOYED"])
check_enum("risk_band", ["LOW", "MEDIUM", "HIGH"])
check_enum("kyc_status", ["VERIFIED", "PENDING", "FAILED"])
check_enum("urban_rural", ["URBAN", "RURAL"])

# Verify product_count equals sum of individual flags
mismatch = df[df["product_count"] != (
    df["has_savings_account"].astype(int) +
    df["has_credit_card"].astype(int) +
    df["has_mortgage"].astype(int) +
    df["has_auto_loan"].astype(int) +
    df["has_investment_account"].astype(int) +
    df["has_insurance_policy"].astype(int)
)]
print(f"\nProduct count mismatches: {len(mismatch)} rows")

# ---------------------------------------------------------
# 3. Quick summary statistics
# ---------------------------------------------------------
print("\n=== SUMMARY STATISTICS ===")
print(df[["age", "monthly_income", "credit_score", "product_count"]].describe())

# ---------------------------------------------------------
# 4. Visualisations
# ---------------------------------------------------------

# Age distribution
plt.figure()
df["age"].hist(bins=20)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.show()

# Income distribution (log scale for better view)
plt.figure()
df["monthly_income"].hist(bins=30)
plt.yscale('log')
plt.title("Monthly Income Distribution (Log Y)")
plt.xlabel("Income (million VND)")
plt.ylabel("Frequency (log scale)")
plt.show()

# Credit score histogram
plt.figure()
df["credit_score"].hist(bins=20)
plt.title("Credit Score Distribution")
plt.xlabel("Credit Score")
plt.ylabel("Frequency")
plt.show()

# Digital engagement vs churn risk scatter
plt.figure()
plt.scatter(df["digital_engagement_score"], df["churn_risk_score"], alpha=0.3)
plt.title("Digital Engagement vs Churn Risk")
plt.xlabel("Digital Engagement Score")
plt.ylabel("Churn Risk Score")
plt.show()

# Product count bar chart
plt.figure()
df["product_count"].value_counts().sort_index().plot(kind="bar")
plt.title("Distribution of Product Count")
plt.xlabel("Number of Products Held")
plt.ylabel("Number of Customers")
plt.show()
