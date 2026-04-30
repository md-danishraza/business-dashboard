from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import pathlib

app = FastAPI(title="Data Analytics Dashboard API")

# Setup CORS to allow React frontend to communicate with this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For production, specify your frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Relative path up one directory from 'backend', into 'data/processed'
DATA_DIR = pathlib.Path(__file__).parent.parent / 'data' / 'processed'

def read_data(filename):
    """Helper function to load CSV data and return dict."""
    filepath = DATA_DIR / filename
    try:
        df = pd.read_csv(filepath)
        
        # Convert dataframe to 'object' dtype first, 
        # so pandas accepts 'None' without converting it back to 'NaN'
        df = df.astype(object).where(pd.notnull(df), None)
        return df.to_dict(orient='records')
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail=f"Data file '{filename}' not found. Did you run the analysis script?")

@app.get('/health')
def health_check():
    return {"status": "ok"}

@app.get('/api/revenue')
def get_revenue():
    return read_data('monthly_revenue.csv')

@app.get('/api/top-customers')
def get_top_customers():
    return read_data('top_customers.csv')

@app.get('/api/categories')
def get_categories():
    return read_data('category_performance.csv')

@app.get('/api/regions')
def get_regions():
    return read_data('regional_analysis.csv')

# Note: Run this with: uvicorn backend.main:app --reload