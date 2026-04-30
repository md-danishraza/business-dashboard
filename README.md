# End-to-End Data Pipeline & Fullstack Dashboard

This repository contains the complete solution for the technical assignment, covering data ingestion, cleaning, transformation (pandas), API development (FastAPI), and frontend visualization (React).

## Folder Structure

```
├── backend/
│ ├── main.py               # FastAPI server
│ └── requirements.txt      # Python dependencies
├── data/
│ ├── raw/                  # Generated mock raw CSVs
│ └── processed/            # Output from cleaning and analysis
├── frontend/
│ ├── App.jsx               # React Dashboard Application
│ └── package.json          # (Standard React Vite configs not included for brevity)
├── tests/
│ └── test_cleaning.py      # Pytest unit tests (Bonus Task)
├── generate_mock_data.py   # Helper script to simulate raw data
├── clean_data.py           # Part 1 logic
├── analyze.py              # Part 2 logic
└── README.md
```

#### How to Run the Project

1. Setup Environment

Ensure Python 3.9+ is installed. Create a virtual environment and install dependencies:

```
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r backend/requirements.txt

```

2. Generate Mock Data (Since none was provided)

```
python generate_mock_data.py
```

3. Run the Data Pipeline

Execute the cleaning script, followed by the analysis script:

```
python clean_data.py
python analyze.py
```

Outputs will be printed to stdout and saved in data/processed/.

4. Start the Backend API

Start the FastAPI server on port 8000:

```
uvicorn backend.main:app --reload

```

You can view the API documentation at http://localhost:8000/docs

5. Start the Frontend Application

If you are running this within a standard React Vite environment:

```
cd frontend
npm install
npm run dev
```

#### Assumptions Made

- Data Sources: Because datasets weren't provided, I created a robust generate_mock_data.py script.

- Revenue Logic: AOV (Average Order Value) and Monthly Revenue are derived purely from orders with a completed status to prevent inflated financial reporting.

- Date calculations: Churn uses 90 days based on the mathematical max() date found in the orders dataset, not the actual datetime.now(), ensuring the logic works consistently on historical data.
