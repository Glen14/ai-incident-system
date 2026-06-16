# AI-Powered IT Incident Classifier

An end-to-end machine learning system that automatically classifies IT support tickets by **category** and **priority** using NLP.

## What it does

- Accepts a plain-English IT ticket description
- Predicts the **category** (Network, Hardware, Software, Access, Security)
- Predicts the **priority** (High, Medium, Low)
- Returns a **confidence score**
- Stores all predictions in PostgreSQL
- Displays live metrics on a web dashboard

## Tech Stack

| Layer | Technology |
|---|---|
| ML Model | Scikit-learn (TF-IDF + Logistic Regression) |
| API | FastAPI + Uvicorn |
| Database | PostgreSQL |
| Dashboard | HTML + Chart.js |
| Language | Python 3.11 |
| Container | Docker |

## Project Structure