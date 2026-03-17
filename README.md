# Trade Opportunities API

## Project Overview

The **Trade Opportunities API** is a FastAPI-based backend service that analyzes market data for different sectors in India and generates **AI-powered trade opportunity reports**.

The API collects recent sector-related news, processes the data using **Google Gemini 2.5 Flash**, and produces a **structured markdown market analysis report** including market trends, opportunities, risks, and trade insights.

This project demonstrates the integration of:

* FastAPI backend development
* AI-powered analysis using Google Gemini
* Real-time data collection
* Secure API design
* Structured report generation

---

# System Architecture

```
User Request
     │
     ▼
FastAPI Endpoint (/analyze/{sector})
     │
     ▼
API Key Authentication
     │
     ▼
Input Validation
     │
     ▼
News Collection Service
     │
     ▼
AI Analysis Service (Gemini 2.5 Flash)
     │
     ▼
Markdown Report Generator
     │
     ▼
JSON API Response
```

---

# Project Structure

```
trade-opportunities-api
│
├── app
│   ├── main.py
│   │
│   ├── routes
│   │   └── analyze.py
│   │
│   ├── services
│   │   ├── ai_service.py
│   │   ├── search_service.py
│   │   └── report_generator.py
│   │
│   ├── security
│   │   ├── auth.py
│   │   └── rate_limiter.py
│   │
│   └── models
│       └── sector_model.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

---

# Setup Instructions

## 1. Clone the repository

```
git clone https://github.com/yourusername/trade-opportunities-api.git
cd trade-opportunities-api
```

---

## 2. Install dependencies

```
pip install -r requirements.txt
```

---

## 3. Configure environment variables

Create a `.env` file in the root directory:

```
GEMINI_API_KEY=your_gemini_api_key
API_KEY=trade123
```

---

## 4. Run the FastAPI server

```
python -m uvicorn app.main:app --reload
```

---

## 5. Open API documentation

```
http://127.0.0.1:8000/docs
```

FastAPI will provide an interactive Swagger UI for testing endpoints.

---

# API Usage

## Endpoint

```
GET /analyze/{sector}
```

Example request:

```
GET /analyze/technology
```

Request header:

```
x-api-key: trade123
```

---

# Example Response

```
{
  "sector": "technology",
  "market_data": [
    "India IT industry surpasses $300 billion amid AI-driven challenges",
    "Technology Sector in India: Strategic Review - 2026 - Nasscom"
  ],
  "report": "# Technology Sector Trade Opportunity Report..."
}
```

---

# AI Integration

The system uses **Google Gemini 2.5 Flash** to analyze market news and generate a structured market analysis report.

The generated report contains:

* Market Overview
* Opportunities
* Risks
* Future Outlook
* Trade Insights

---

# Security Features

* API Key authentication
* Input validation
* Error handling
* Modular architecture

---

# Technologies Used

* FastAPI
* Python
* Google Gemini API
* Requests
* XML parsing
* Markdown report generation

---

# Future Improvements

* Rate limiting per user
* Caching of frequently requested sectors
* Integration with financial market APIs
* Database support for historical reports

---

# Author

Likhith Kuncham
AI / Data Science Graduate
