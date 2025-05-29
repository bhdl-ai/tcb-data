import numpy as np
import pandas as pd
from faker import Faker
from datetime import date
import random
import ace_tools as tools

fake = Faker()
np.random.seed(123)
random.seed(123)

# ---------------------------
# ENUM / CONSTANTS
# ---------------------------
GENDERS = ["MALE", "FEMALE"]
MARITALS = ["SINGLE", "MARRIED", "OTHER"]
EDUCATIONS = ["HIGH_SCHOOL", "BACHELOR", "MASTER", "DOCTORATE", "OTHER"]
EMPLOYMENTS = ["STUDENT", "EMPLOYED", "SELF_EMPLOYED", "RETIRED", "UNEMPLOYED"]
RISK_BANDS = ["LOW", "MEDIUM", "HIGH"]
KYC_STATUSES = ["VERIFIED", "PENDING", "FAILED"]
URBAN_RURAL = ["URBAN", "RURAL"]
REGIONS = ["NORTH", "CENTRAL", "SOUTH"]
PRODUCT_LIST = [
    "CREDIT_CARD",
    "PERSONAL_LOAN",
    "MORTGAGE",
    "INSURANCE",
    "INVESTMENT_ACCOUNT",
    "AUTO_LOAN",
    "NONE",
]

# ---------------------------
# Segment definitions
# ---------------------------
segments = [
    dict(
        name="STUDENT",
        weight=0.18,
        age_mu=20,
        age_sigma=2,
        income_mu=5,
        income_sigma=2,
        credit_prob=0.60,
        mortgage_prob=0.0,
        auto_loan_prob=0.02,
        invest_prob=0.01,
        insurance_prob=0.02,
        account_tenure_beta=(1, 3),
        login_mu=8,
    ),
    dict(
        name="YOUNG_PRO",
        weight=0.32,
        age_mu=29,
        age_sigma=4,
        income_mu=15,
        income_sigma=5,
        credit_prob=0.90,
        mortgage_prob=0.10,
        auto_loan_prob=0.08,
        invest_prob=0.10,
        insurance_prob=0.08,
        account_tenure_beta=(2, 5),
        login_mu=14,
    ),
    dict(
        name="YOUNG_FAMILY",
        weight=0.22,
        age_mu=36,
        age_sigma=5,
        income_mu=25,
        income_sigma=7,
        credit_prob=0.85,
        mortgage_prob=0.35,
        auto_loan_prob=0.25,
        invest_prob=0.15,
        insurance_prob=0.35,
        account_tenure_beta=(3, 5),
        login_mu=10,
    ),
    dict(
        name="PREMIUM",
        weight=0.12,
        age_mu=43,
        age_sigma=6,
        income_mu=60,
        income_sigma=20,
        credit_prob=0.98,
        mortgage_prob=0.20,
        auto_loan_prob=0.15,
        invest_prob=0.50,
        insurance_prob=0.55,
        account_tenure_beta=(4, 4),
        login_mu=16,
    ),
    dict(
        name="RETIREE",
        weight=0.08,
        age_mu=60,
        age_sigma=5,
        income_mu=18,
        income_sigma=7,
        credit_prob=0.30,
        mortgage_prob=0.02,
        auto_loan_prob=0.01,
        invest_prob=0.05,
        insurance_prob=0.40,
        account_tenure_beta=(5, 3),
        login_mu=3,
    ),
    dict(
        name="SME_OWNER",
        weight=0.08,
        age_mu=46,
        age_sigma=8,
        income_mu=80,
        income_sigma=40,
        credit_prob=0.75,
        mortgage_prob=0.15,
        auto_loan_prob=0.10,
        invest_prob=0.30,
        insurance_prob=0.18,
        account_tenure_beta=(4, 4),
        login_mu=12,
    ),
]

# Helper functions
def truncated_normal(mu, sigma, lower, upper, size=1):
    values = np.random.normal(mu, sigma, size * 5)
    return values[(values >= lower) & (values <= upper)][:size]

def choose_weighted(options, probs):
    return np.random.choice(options, p=probs)

def income_to_band(income):
    # income in million VND
    if income < 5:
        return "<5M"
    elif income < 10:
        return "5-10M"
    elif income < 20:
        return "10-20M"
    elif income < 50:
        return "20-50M"
    else:
        return ">50M"

def loan_repayment_ratio(has_loan):
    return np.random.uniform(0.05, 0.5) if has_loan else 0.0

def generate_snapshot(segment):
    age = int(truncated_normal(segment["age_mu"], segment["age_sigma"], 18, 75)[0])
    gender = random.choice(GENDERS)
    marital_status = choose_weighted(MARITALS, [0.4, 0.55, 0.05])
    education_level = choose_weighted(EDUCATIONS, [0.25, 0.45, 0.20, 0.05, 0.05])
    employment_status = (
        "STUDENT" if age <= 23 else
        "RETIRED" if age >= 60 else
        choose_weighted(["EMPLOYED", "SELF_EMPLOYED", "UNEMPLOYED"], [0.7, 0.2, 0.1])
    )
    occupation = (
        "STUDENT" if employment_status == "STUDENT" else
        fake.job().upper().replace(" ", "_")[:30]
    )
    income = max(1.0, np.random.lognormal(np.log(segment["income_mu"]), 0.3))
    income_band = income_to_band(income)
    dependents = np.random.poisson(1.8) if marital_status == "MARRIED" else 0

    region = choose_weighted(REGIONS, [0.4, 0.15, 0.45])
    urban_rural = choose_weighted(URBAN_RURAL, [0.7, 0.3])
    # Rough Vietnam lat/lon bounds
    geo_latitude = round(np.random.uniform(8.5, 23.5), 6)
    geo_longitude = round(np.random.uniform(102.1, 109.5), 6)

    # Financials
    tenure_years = np.random.beta(*segment["account_tenure_beta"]) * 20
    account_tenure_months = int(max(6, tenure_years * 12))
    avg_balance = np.random.gamma(2 + income / 30, 2)
    monthly_income = income
    tx_freq_month = np.random.poisson(30) + 1
    monthly_spending = tx_freq_month * np.random.gamma(2, income / 2)
    has_credit_card = np.random.rand() < segment["credit_prob"]
    has_mortgage = np.random.rand() < segment["mortgage_prob"]
    has_auto_loan = np.random.rand() < segment["auto_loan_prob"]
    has_invest = np.random.rand() < segment["invest_prob"]
    has_insurance = np.random.rand() < segment["insurance_prob"]
    has_savings = True  # assume every user has a savings account
    product_flags = [
        has_savings,
        has_credit_card,
        has_mortgage,
        has_auto_loan,
        has_invest,
        has_insurance,
    ]
    product_count = sum(product_flags)
    product_breadth = product_count  # simplified
    loan_to_deposit_ratio = (monthly_spending / (avg_balance + 1e-6)) if (has_mortgage or has_auto_loan) else 0.0
    overdraft_count_3m = np.random.poisson(0.3)
    missed_loan_payments = np.random.poisson(0.1 if has_mortgage or has_auto_loan else 0.02)
    investment_activity_score = int(has_invest * np.random.uniform(40, 100))

    # Digital
    online_logins = int(np.random.normal(segment["login_mu"], 2))
    mobile_logins = max(0, int(np.random.normal(segment["login_mu"] + 2, 3)))
    digital_txn_ratio = round(np.clip(np.random.uniform(0.4, 0.95) if urban_rural == "URBAN" else np.random.uniform(0.2, 0.7), 0, 1), 2)
    digital_engagement_score = round(np.clip(online_logins * 3 + mobile_logins * 2, 0, 100), 1)

    # Risk & Compliance
    credit_score = int(np.clip(np.random.normal(650, 60), 300, 850))
    risk_band = (
        "LOW" if credit_score >= 700 else
        "MEDIUM" if credit_score >= 600 else
        "HIGH"
    )
    kyc_status = choose_weighted(KYC_STATUSES, [0.95, 0.04, 0.01])
    aml_flag = np.random.rand() < 0.01
    fraud_risk_score = round(np.random.uniform(0, 100) if aml_flag else np.random.uniform(0, 50), 1)

    # Engagement
    recency_days = int(np.random.exponential(12))
    frequency_90d = tx_freq_month * 3
    monetary_value_90d = round(monthly_spending * 3, 2)
    churn_risk_score = round(1 / (1 + np.exp(-(-0.03 * recency_days + 0.8 * product_count - 0.02 * digital_engagement_score))), 3)
    customer_lifetime_value = round(monthly_income * tenure_years * 0.4, 2)

    # Psychographic & events
    recent_salary_increase_flag = np.random.rand() < 0.1
    received_inheritance_flag = np.random.rand() < 0.02
    contacted_by_agent = np.random.rand() < 0.15
    brand_loyalty_score = round(np.random.uniform(30, 90), 1)

    # Additional
    carbon_footprint_score = round(np.random.uniform(20, 90), 1)
    social_media_activity_score = round(np.random.uniform(20, 100) if urban_rural == "URBAN" else np.random.uniform(10, 60), 1)
    external_credit_score = int(np.clip(credit_score + np.random.normal(0, 10), 300, 850))
    utility_payment_consistency = round(np.random.uniform(0.7, 1.0), 2)

    # Target label
    next_product_needed = random.choice(PRODUCT_LIST)

    # Build record
    record = {
        "customer_id": fake.uuid4(),
        "snapshot_date": date.today().isoformat(),
        "age": age,
        "gender": gender,
        "marital_status": marital_status,
        "education_level": education_level,
        "employment_status": employment_status,
        "occupation": occupation,
        "income_band": income_band,
        "num_dependents": dependents,
        "region": region,
        "urban_rural": urban_rural,
        "geo_latitude": geo_latitude,
        "geo_longitude": geo_longitude,
        "account_tenure_months": account_tenure_months,
        "avg_monthly_balance": round(avg_balance, 2),
        "monthly_income": round(monthly_income, 2),
        "monthly_spending": round(monthly_spending, 2),
        "loan_repayment_ratio": round(loan_repayment_ratio(has_mortgage or has_auto_loan), 2),
        "overdraft_count_3m": overdraft_count_3m,
        "missed_loan_payments": missed_loan_payments,
        "loan_to_deposit_ratio": round(loan_to_deposit_ratio, 2),
        "investment_activity_score": investment_activity_score,
        "has_savings_account": has_savings,
        "has_credit_card": has_credit_card,
        "has_mortgage": has_mortgage,
        "has_auto_loan": has_auto_loan,
        "has_investment_account": has_invest,
        "has_insurance_policy": has_insurance,
        "product_count": product_count,
        "product_breadth": product_breadth,
        "online_logins_30d": online_logins,
        "mobile_app_logins_30d": mobile_logins,
        "digital_txn_ratio": digital_txn_ratio,
        "digital_engagement_score": digital_engagement_score,
        "credit_score": credit_score,
        "risk_band": risk_band,
        "kyc_status": kyc_status,
        "aml_flag": aml_flag,
        "fraud_risk_score": fraud_risk_score,
        "recency_days": recency_days,
        "frequency_90d": frequency_90d,
        "monetary_value_90d": monetary_value_90d,
        "churn_risk_score": churn_risk_score,
        "customer_lifetime_value": customer_lifetime_value,
        "recent_salary_increase_flag": recent_salary_increase_flag,
        "received_inheritance_flag": received_inheritance_flag,
        "contacted_by_agent": contacted_by_agent,
        "brand_loyalty_score": brand_loyalty_score,
        "next_product_needed": next_product_needed,
        "carbon_footprint_score": carbon_footprint_score,
        "social_media_activity_score": social_media_activity_score,
        "external_credit_score": external_credit_score,
        "utility_payment_consistency": utility_payment_consistency,
    }
    return record

# ---------------------------
# Generate dataset
# ---------------------------
n_customers = 1000
segment_indices = np.random.choice(len(segments), size=n_customers, p=[s["weight"] for s in segments])

records = [generate_snapshot(segments[i]) for i in segment_indices]
df = pd.DataFrame.from_records(records)

# Save to CSV
file_path = "/mnt/data/user_feature_snapshot.csv"
df.to_csv(file_path, index=False)

# Display first 10 rows to user
tools.display_dataframe_to_user("User Feature Snapshot (First 10)", df.head(10))
