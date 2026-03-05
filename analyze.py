import pandas as pd
from pathlib import Path
import sys


# ==============================
# PATH SETUP
# ==============================

BASE_DIR = Path(__file__).parent
RAW_DATA_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DATA_DIR = BASE_DIR / "data" / "processed"


# ==============================
# LOAD CSV FUNCTION
# ==============================

def load_csv(file_path):
    try:
        df = pd.read_csv(file_path)
        print(f"Loaded {file_path.name}")
        return df
    except FileNotFoundError:
        print(f"Error: {file_path} not found.")
        sys.exit(1)


# ==============================
# MAIN ANALYSIS
# ==============================

def main():

    # Load datasets
    customers = load_csv(PROCESSED_DATA_DIR / "customers_clean.csv")
    orders = load_csv(PROCESSED_DATA_DIR / "orders_clean.csv")
    products = load_csv(RAW_DATA_DIR / "products.csv")

    print("Datasets loaded successfully")

    # ------------------------------
    # MERGE 1
    # ------------------------------

    orders_with_customers = pd.merge(
        orders,
        customers,
        on="customer_id",
        how="left"
    )

    print("Merged orders with customers")

    # ------------------------------
    # MERGE 2
    # ------------------------------

    full_data = pd.merge(
        orders_with_customers,
        products,
        left_on="product",
        right_on="product_name",
        how="left"
    )

    print("Merged with products")

    print("Analysis pipeline ready")

    # ==============================
    # MONTHLY REVENUE
    # ==============================

    completed_orders = full_data[full_data["status"] == "completed"]

    monthly_revenue = (
        completed_orders
        .groupby("order_year_month")["amount"]
        .sum()
        .reset_index()
    )

    monthly_revenue.to_csv(
        PROCESSED_DATA_DIR / "monthly_revenue.csv",
        index=False
    )

    print("Monthly revenue generated")

    # ==============================
    # TOP CUSTOMERS
    # ==============================

    top_customers = (
        completed_orders
        .groupby(["customer_id", "name", "region"])["amount"]
        .sum()
        .reset_index()
    )

    top_customers = top_customers.sort_values(
        by="amount",
        ascending=False
    ).head(10)

    top_customers = top_customers.rename(
        columns={"amount": "total_spend"}
    )



    # Find latest order date
    latest_date = pd.to_datetime(full_data["order_date"]).max()

    # Calculate last order date per customer
    last_orders = (
        completed_orders
        .groupby("customer_id")["order_date"]
        .max()
        .reset_index()
    )

    last_orders["order_date"] = pd.to_datetime(last_orders["order_date"])

    # Calculate churn
    last_orders["churned"] = (
        latest_date - last_orders["order_date"]
    ).dt.days > 90

    # Merge churn flag with top customers
    top_customers = pd.merge(
        top_customers,
        last_orders[["customer_id", "churned"]],
        on="customer_id",
        how="left"
    )

    top_customers.to_csv(
    PROCESSED_DATA_DIR / "top_customers.csv",
    index=False
    )

    print("Top customers generated")



    # ==============================
    # CATEGORY PERFORMANCE
    # ==============================

    category_performance = (
        completed_orders
        .groupby("category")
        .agg(
            total_revenue=("amount", "sum"),
            avg_order_value=("amount", "mean"),
            order_count=("order_id", "count")
        )
        .reset_index()
    )

    category_performance.to_csv(
        PROCESSED_DATA_DIR / "category_performance.csv",
        index=False
    )

    print("Category performance generated")


    # ==============================
    # REGIONAL ANALYSIS
    # ==============================

    regional_analysis = (
        completed_orders
        .groupby("region")
        .agg(
            number_of_customers=("customer_id", "nunique"),
            number_of_orders=("order_id", "count"),
            total_revenue=("amount", "sum")
        )
        .reset_index()
    )

    # Average revenue per customer
    regional_analysis["avg_revenue_per_customer"] = (
        regional_analysis["total_revenue"] /
        regional_analysis["number_of_customers"]
    )

    regional_analysis.to_csv(
        PROCESSED_DATA_DIR / "regional_analysis.csv",
        index=False
    )

    print("Regional analysis generated")

if __name__ == "__main__":
    main()