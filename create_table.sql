CREATE TABLE user_feature_snapshot (
    -- Unique identifiers
    customer_id VARCHAR(255), -- Unique identifier for the user
    snapshot_date DATE,      -- Date of snapshot

    -- Demographics
    age INT,
    gender VARCHAR(255),
    marital_status VARCHAR(255),
    education_level VARCHAR(255),
    employment_status VARCHAR(255),
    occupation VARCHAR(255),
    income_band VARCHAR(255),
    num_dependents INT,

    -- Location
    region VARCHAR(255),
    urban_rural VARCHAR(255),
    geo_latitude FLOAT,
    geo_longitude FLOAT,

    -- Financial Behavior
    account_tenure_months INT,
    avg_monthly_balance FLOAT,
    monthly_income FLOAT,
    monthly_spending FLOAT,
    loan_repayment_ratio FLOAT,
    overdraft_count_3m INT,
    missed_loan_payments INT,
    loan_to_deposit_ratio FLOAT,
    investment_activity_score FLOAT,

    -- Product Holding (Binary Flags)
    has_savings_account BOOLEAN,
    has_credit_card BOOLEAN,
    has_mortgage BOOLEAN,
    has_auto_loan BOOLEAN,
    has_investment_account BOOLEAN,
    has_insurance_policy BOOLEAN,
    product_count INT,
    product_breadth INT,

    -- Digital Behavior
    online_logins_30d INT,
    mobile_app_logins_30d INT,
    digital_txn_ratio FLOAT,
    digital_engagement_score FLOAT,

    -- Risk & Compliance
    credit_score INT,
    risk_band VARCHAR(255),
    kyc_status VARCHAR(255),
    aml_flag BOOLEAN,
    fraud_risk_score FLOAT,

    -- Engagement & Derived Metrics
    recency_days INT,
    frequency_90d INT,
    monetary_value_90d FLOAT,
    churn_risk_score FLOAT,
    customer_lifetime_value FLOAT,

    -- Psychographic / Recent Events
    recent_salary_increase_flag BOOLEAN,
    received_inheritance_flag BOOLEAN,
    contacted_by_agent BOOLEAN,
    brand_loyalty_score FLOAT,

    -- Target (for ML Training)
    next_product_needed VARCHAR(255),

    -- Additional Optional Fields
    carbon_footprint_score FLOAT,
    social_media_activity_score FLOAT,
    external_credit_score INT,
    utility_payment_consistency FLOAT
);

CREATE TABLE customers (
    user_id              TEXT,
    age                  DOUBLE PRECISION,
    occupation           TEXT,
    income_tier          TEXT,
    marital_status       TEXT,
    household_size       DOUBLE PRECISION,
    preferred_language   TEXT,
    products             TEXT,
    tenure_years         DOUBLE PRECISION,
    avg_balance          DOUBLE PRECISION,
    cc_limit_util        TEXT,
    mortgage_outstanding DOUBLE PRECISION,
    investments_aum      DOUBLE PRECISION,
    monthly_salary       DOUBLE PRECISION,
    top_mcc              TEXT,
    ecom_pos_ratio       DOUBLE PRECISION,
    overseas_share       DOUBLE PRECISION,
    avg_bill_pay_amt     DOUBLE PRECISION,
    cash_wd_freq         DOUBLE PRECISION,
    mobile_login_freq    DOUBLE PRECISION,
    days_since_push      DOUBLE PRECISION,
    preferred_channel    TEXT,
    offer_ctr            DOUBLE PRECISION,
    offer_accepts        DOUBLE PRECISION,
    offer_fatigue        DOUBLE PRECISION,
    declined_offer_cat   TEXT,
    day_time             TEXT,
    season_flag          TEXT,
    geo_region           TEXT,
    weather              TEXT,
    rt_spending_trigger  TEXT,
    clv_score            DOUBLE PRECISION,
    churn_risk           DOUBLE PRECISION,
    propensity_scores    TEXT,
    price_sensitivity    DOUBLE PRECISION,
    peer_cluster_vec     TEXT,
    usage_journey        TEXT
);

ALTER TABLE customers
    OWNER TO bhdl;