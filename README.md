# Sales Analytics Dashboard

This project is a Full Stack Sales Analytics Dashboard built as a technical assignment.

It processes raw CSV sales data, performs data cleaning and analysis using Python, exposes analytics APIs using FastAPI, and visualizes the results in a React dashboard.

---

## Tech Stack

Backend:
- Python
- Pandas
- FastAPI

Frontend:
- React
- Vite
- Recharts
- Axios

---

## Project Structure
project/
│
├── data/
│ ├── customers.csv
│ ├── orders.csv
│
├── scripts/
│ ├── clean_data.py
│ ├── analysis.py
│
├── server/
│ └── main.py
│
├── frontend/
│ └── React dashboard
│
└── README.md


---

## Features

- Data cleaning and preprocessing using Pandas
- Monthly revenue analysis
- Top customer identification
- Product category performance
- Regional revenue analysis
- REST APIs using FastAPI
- Interactive dashboard built with React

---

## API Endpoints

GET /api/revenue  
GET /api/categories  
GET /api/top-customers  
GET /api/regions  

---

## How to Run

### Backend

---

## Features

- Data cleaning and preprocessing using Pandas
- Monthly revenue analysis
- Top customer identification
- Product category performance
- Regional revenue analysis
- REST APIs using FastAPI
- Interactive dashboard built with React

---

## API Endpoints

GET /api/revenue  
GET /api/categories  
GET /api/top-customers  
GET /api/regions  

---

## How to Run

### Backend
cd server
uvicorn main:app --reload


Server runs on:
http://localhost:8000


---

### Frontend

cd frontend
npm install
npm run dev

Frontend runs on:
http://localhost:5173


---

## Dashboard Components

- RevenueChart (Line chart)
- CategoryChart (Bar chart)
- TopCustomers (Table)
- RegionSummary (Table)

---

## Output

The dashboard visualizes cleaned sales data and provides insights into revenue trends, top customers, and regional performance.
