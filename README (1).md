# AI Product Classification & Enrichment Workflow

An end-to-end FastAPI application that ingests product CSV data,
classifies products by tone/category, detects potential concerns, and
generates AI-powered summaries using the OpenAI API.

This project demonstrates backend API development, AI integration,
structured data processing, and workflow automation.

------------------------------------------------------------------------

## 🚀 Features

-   CSV file upload endpoint
-   Data validation & cleaning
-   AI-powered product enrichment
-   Automatic tone classification
-   Concern detection logic
-   Summary generation
-   Processed CSV export
-   Interactive Swagger UI

------------------------------------------------------------------------

## 🛠 Tech Stack

-   Python
-   FastAPI
-   Uvicorn
-   Pandas
-   OpenAI API
-   python-dotenv

------------------------------------------------------------------------

## 📂 Project Structure

ai-product-classification-workflow/ │ ├── app.py ├── workflow.py ├──
requirements.txt ├── .gitignore ├── .env.example │ ├── sample_data/ │
└── products_sample.csv │ └── output/

------------------------------------------------------------------------

## ⚙️ Installation

### 1. Clone the repository

git clone `<your-repo-url>`{=html} cd ai-product-classification-workflow

### 2. Create a virtual environment

python -m venv venv venv`\Scripts`{=tex}`\activate   `{=tex}\# Windows

### 3. Install dependencies

pip install -r requirements.txt

### 4. Configure environment variables

Create a `.env` file in the root directory:

OPENAI_API_KEY=your_key_here

------------------------------------------------------------------------

## ▶️ Running the Application

Start the server:

uvicorn app:app --reload

Open in browser:

http://127.0.0.1:8000/docs

Upload a CSV file and review the generated output file in the `output/`
directory.

------------------------------------------------------------------------

## 🧠 Example Workflow

1.  Upload product CSV
2.  Data validated and cleaned
3.  Each product processed:
    -   Tone assigned
    -   Concerns identified
    -   AI summary generated
4.  Enriched CSV saved automatically

------------------------------------------------------------------------

## 📈 What This Demonstrates

-   API design using FastAPI
-   AI API integration in a production-style workflow
-   File handling & validation
-   Structured data transformation
-   Clean project architecture
-   Environment management best practices

------------------------------------------------------------------------

## 🔒 Security Notes

-   API keys stored securely via environment variables
-   `.env` excluded from version control
-   Virtual environments ignored via `.gitignore`

------------------------------------------------------------------------

## 📌 Future Improvements

-   Docker containerization
-   Async processing
-   Frontend UI
-   Database storage layer
-   Deployment to cloud (Render / Railway / AWS)

------------------------------------------------------------------------

Built as a portfolio project demonstrating applied AI engineering.
