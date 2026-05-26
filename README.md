# Invoice Expense Classification API

A production-ready machine learning REST API built with FastAPI that classifies invoice or expense text descriptions into predefined business categories.

This project demonstrates strong ML fundamentals, clean backend architecture, and professional deployment readiness.

## Project Overview

The objective of this project is to accept a short text description of an invoice or expense and predict its appropriate accounting category using a trained machine learning model. 

It provides:
- A `POST /predict` endpoint for single predictions.
- A `POST /predict/batch` endpoint for bulk classification.
- A `GET /health` endpoint for monitoring.
- Built-in Swagger documentation.

## Features

- **Text Classification**: Preprocesses text and applies a TF-IDF vectorizer + Logistic Regression classifier.
- **Confidence Scoring**: Returns a confidence score alongside the predicted category.
- **Batch Processing**: Supports classifying multiple invoices in a single API call.
- **Production Architecture**: Organized logically into routing, schemas, configuration, and ML layers.
- **Docker Support**: Containerized using a slim Python image for easy deployment.
- **Unit Testing**: Contains Pytest cases for endpoint validation.

## Tech Stack

- **Python 3.11+**
- **FastAPI & Uvicorn** (Web Framework & ASGI server)
- **Scikit-Learn, Pandas, Numpy** (Machine Learning & Data Processing)
- **Joblib** (Model Serialization)
- **Pytest** (Unit Testing)
- **Docker** (Containerization)

## Project Structure

```text
invoice-expense-classification-api/
│
├── app/
│   ├── main.py                 # FastAPI application entrypoint
│   ├── api/
│   │   └── routes.py           # API endpoint definitions
│   ├── model/
│   │   ├── predictor.py        # Inference layer for predictions
│   │   ├── model.pkl           # Trained Logistic Regression model (Generated)
│   │   └── vectorizer.pkl      # Trained TF-IDF vectorizer (Generated)
│   ├── schemas/
│   │   └── prediction.py       # Pydantic validation schemas
│   ├── config/
│   │   └── settings.py         # Application configuration
│   └── utils/
│       └── preprocess.py       # Text cleaning utility
│
├── data/
│   ├── invoices.csv            # Training dataset (Generated)
│   └── sample_predictions.json # Sample test cases
│
├── tests/
│   └── test_api.py             # Pytest unit tests
│
├── requirements.txt            # Python dependencies
├── Dockerfile                  # Docker build instructions
├── README.md                   # Project documentation
├── .gitignore                  # Git ignore file
├── scripts/
│   ├── generate_data.py        # Script to generate synthetic data
│   ├── train.py                # Script to train the model
│   └── evaluate.py             # Script to evaluate against unseen data
└── run.py                      # Development server runner
```

## ML Approach

The project intentionally uses a robust, interpretable traditional ML approach:
- **Preprocessing**: Lowercasing, removing special characters, and stripping extra whitespaces.
- **Vectorization**: `TfidfVectorizer` (TF-IDF) to convert text into numeric feature vectors (using 1-grams and 2-grams).
- **Classification**: `LogisticRegression` to predict the category.

This avoids unnecessary deep learning complexity while still providing excellent accuracy (typically >90%) on standard business text.

## Dataset Information

The `data/invoices.csv` dataset contains synthetic, realistic business descriptions across 6 categories:
1. Logistics
2. Office Supplies
3. Cloud/Software
4. Utilities
5. Travel
6. Inventory

It avoids repetitive wording and captures natural business language, vendor names, and billing terminology.

### Unseen Data Generalization

To prove the model's robustness and generalization capabilities beyond the generated synthetic dataset, an out-of-distribution evaluation script (`scripts/evaluate.py`) is included. It tests the trained model against a completely unseen, hand-curated dataset (`data/unseen_invoices.csv`). This rigorous evaluation demonstrates that the model successfully learns semantic boundaries rather than overfitting to exact strings. You can run it via:

```bash
python scripts/evaluate.py
```

---

## Setup Instructions

### 1. Virtual Environment Setup

It is highly recommended to use a virtual environment to manage dependencies cleanly.

```bash
# Create virtual environment
python -m venv venv

# Activate environment (Windows)
.\venv\Scripts\activate

# Activate environment (Mac/Linux)
source venv/bin/activate
```

### 2. Dependency Installation

Once the environment is active, install the required packages:

```bash
pip install -r requirements.txt
```

### 3. Generating Data (Optional)

If `data/invoices.csv` does not exist, you can generate it using:

```bash
python scripts/generate_data.py
```

### 4. Training the Model

Before running the API, you must train the model to generate the `.pkl` artifact files.

```bash
python scripts/train.py
```

*Example Output:*
> Model Accuracy: 93.5%  
> Training completed successfully.  
> Model saved to app/model/model.pkl

### 5. Running the API

Start the FastAPI development server:

```bash
# Using the provided script
python run.py

# Or using uvicorn directly
uvicorn app.main:app --reload
```

---

## API Examples

> **Windows PowerShell Users:** In PowerShell, `curl` is an alias for `Invoke-WebRequest` which uses different syntax. Make sure to type `curl.exe` instead of `curl` in the commands below to use the native cURL tool!

### Single Prediction

**Request:**
```bash
curl -X 'POST' \
  'http://127.0.0.1:8000/predict' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "text": "AWS monthly cloud hosting bill"
}'
```

**Response:**
```json
{
  "category": "Cloud/Software",
  "confidence": 0.94
}
```

### Batch Prediction

**Request:**
```bash
curl -X 'POST' \
  'http://127.0.0.1:8000/predict/batch' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "texts": [
    "Uber trip from airport to hotel",
    "Printer toner and A4 sheets procurement"
  ]
}'
```

**Response:**
```json
{
  "predictions": [
    {
      "text": "Uber trip from airport to hotel",
      "category": "Travel",
      "confidence": 0.88,
      "error": null
    },
    {
      "text": "Printer toner and A4 sheets procurement",
      "category": "Office Supplies",
      "confidence": 0.91,
      "error": null
    }
  ]
}
```

## Swagger Documentation

FastAPI provides automatic interactive API documentation. When the server is running, visit:
- **Swagger UI:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **ReDoc:** [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

## Running Tests

To run the test suite, ensure your virtual environment is active and run:

```bash
pytest tests/
```

## Docker Usage

To run the API inside a Docker container:

```bash
# Build the Docker image
docker build -t invoice-classifier .

# Run the Docker container
docker run -p 8000:8000 invoice-classifier
```
The API will be available at `http://localhost:8000`.

## Future Improvements

- Add OAuth2 authentication.
- Connect to a Postgres database to log predictions for continuous model improvement.
- Implement more advanced NLP (like spaCy embeddings) if the category complexity scales significantly.
- Future improvements could include semantic embeddings using Word2Vec, FastText, Sentence Transformers, or BERT embeddings for improved contextual understanding and classification confidence.
