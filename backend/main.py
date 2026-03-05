from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
from pathlib import Path


app = FastAPI()


# CORS SETUP

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# PATH SETUP

BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DATA_DIR = BASE_DIR / "data" / "processed"

def load_csv(filename):
    file_path = PROCESSED_DATA_DIR / filename
    df = pd.read_csv(file_path)
    return df.to_dict(orient="records")
# returns list of dictionaries


@app.get("/")
def home():
    return {"message": "API is running"}

@app.get("/api/revenue")
def get_revenue():
    return load_csv("monthly_revenue.csv")

@app.get("/api/top-customers")
def get_top_customers():
    return load_csv("top_customers.csv")

@app.get("/api/categories")
def get_categories():
    return load_csv("category_performance.csv")

@app.get("/api/regions")
def get_regions():
    return load_csv("regional_analysis.csv")
