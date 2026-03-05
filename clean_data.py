import pandas as pd
import numpy as np
from pathlib import Path
import argparse
import sys



# PATH SETUP

BASE_DIR = Path(__file__).parent   
RAW_DATA_DIR = BASE_DIR / "data" / "raw"  #where original CSV files are
PROCESSED_DATA_DIR = BASE_DIR / "data" / "processed"  #where cleaned files will be saved



# DATA LOADING FUNCTION

def load_csv(file_path):
    # Loads a CSV file safely with error handling.
    try:
        df = pd.read_csv(file_path)
        print(f"Loaded {file_path.name} successfully.")
        return df
    except FileNotFoundError:
        print(f"Error: {file_path} not found.")
        sys.exit(1)
    except pd.errors.EmptyDataError:
        print(f"Error: {file_path} is empty.")
        sys.exit(1)



# CLEANING FUNCTIONS (To Implement)

def clean_customers(df):

    print("Cleaning customers data...")

    # Rows before cleaning
    rows_before = len(df)

    
    # 1 Remove duplicates
    
    df = df.sort_values("signup_date")
    df = df.drop_duplicates(subset="customer_id", keep="last")

    
    # 2 Lowercase email
    
    df["email"] = df["email"].str.lower()

    
    # 3 Email validation
    
    df["is_valid_email"] = df["email"].apply(
        lambda x: isinstance(x, str) and "@" in x and "." in x
    )

    
    # 4 Parse signup_date   into proper datetime format
    
    df["signup_date"] = pd.to_datetime(df["signup_date"], errors="coerce")

    
    # 5 Remove whitespace
    
    df["name"] = df["name"].str.strip()
    df["region"] = df["region"].str.strip()

    
    # 6 Fill missing region
    
    df["region"] = df["region"].fillna("Unknown")

    rows_after = len(df)

    print(f"Rows before cleaning: {rows_before}")
    print(f"Rows after cleaning: {rows_after}")

    return df


def parse_date(val):

    formats = ("%Y-%m-%d", "%d/%m/%Y", "%m-%d-%Y")

    for fmt in formats:
        try:
            return pd.to_datetime(val, format=fmt)
        except:
            pass

    return pd.NaT   #no valid date
    
def clean_orders(df):

    print("Cleaning orders data...")

    rows_before = len(df)

    
    # 1 Parse order_date
    
    df["order_date"] = df["order_date"].apply(parse_date)

    
    # 2 Drop unrecoverable rows
    
    df = df.dropna(subset=["order_id", "customer_id"], how="all")

    
    # 3 Fill missing amount
    
    df["amount"] = df["amount"].fillna(
        df.groupby("product")["amount"].transform("median")
    )

    
    # 4 Normalize status values
    
    status_map = {
        "done": "completed",
        "completed": "completed",
        "canceled": "cancelled",
        "cancelled": "cancelled",
        "pending": "pending",
        "refunded": "refunded"
    }

    df["status"] = df["status"].str.lower().map(status_map)

    
    # 5 Create order_year_month
    df["order_year_month"] = df["order_date"].dt.to_period("M").astype(str)

    rows_after = len(df)

    print(f"Rows before cleaning: {rows_before}")
    print(f"Rows after cleaning: {rows_after}")

    return df



# MAIN EXECUTION

def main():
    # Ensure processed directory exists
    PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)

    # Load raw data
    customers_df = load_csv(RAW_DATA_DIR / "customers.csv")
    orders_df = load_csv(RAW_DATA_DIR / "orders.csv")

    # Clean data
    customers_clean = clean_customers(customers_df) #cleaned DataFrame
    orders_clean = clean_orders(orders_df)

    # Save cleaned files
    customers_clean.to_csv(PROCESSED_DATA_DIR / "customers_clean.csv", index=False)
    orders_clean.to_csv(PROCESSED_DATA_DIR / "orders_clean.csv", index=False)

    print("Cleaning completed successfully.")


if __name__ == "__main__":
    main()
