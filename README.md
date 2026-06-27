# 🩺 Health Prediction Application

An AI-powered Health Prediction Application built using **FastAPI**, **Streamlit**, **SQLite**, **SQLAlchemy**, and **Google Gemini AI**.

The application allows users to manage patient blood test records and generates AI-powered health observations based on blood test values.

---

# Features

* Create, Read, Update, and Delete (CRUD) patient records
* AI-generated health observations using Google Gemini API
* Patient dashboard with health statistics
* Search patient records
* Input validation
* SQLite database for persistent storage
* Professional Streamlit user interface
* FastAPI REST API backend

---

# Tech Stack

### Backend

* FastAPI
* SQLAlchemy
* SQLite
* Pydantic

### Frontend

* Streamlit
* Pandas

### AI

* Google Gemini API

### Language

* Python 3

---

# Project Structure

```
health_prediction_app/
│
├── backend/
│   ├── ai.py
│   ├── config.py
│   ├── crud.py
│   ├── database.py
│   ├── dependencies.py
│   ├── health_analyzer.py
│   ├── main.py
│   ├── models.py
│   └── schemas.py
│
├── frontend/
│   ├── api.py
│   └── app.py
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

# Patient Information

The application stores the following information for each patient:

* Full Name
* Date of Birth
* Email Address
* Glucose
* Haemoglobin
* Cholesterol
* AI Generated Health Remarks

---

# AI Prediction

After entering valid blood test values, the application sends the data to **Google Gemini AI**.

The AI generates:

* Health Observation
* Risk Assessment
* Lifestyle Recommendations
* Medical Disclaimer

The generated report is automatically stored in the patient's Remarks field.

---

# Data Validation

The application validates:

* Valid email format
* Date of birth cannot be in the future
* Blood test values must be numeric
* Duplicate email addresses are not allowed

---

# Dashboard

The dashboard displays:

* Total Patients
* Average Glucose
* High-Risk Patients

---

# Installation

## Clone Repository

```bash
git clone <repository-url>
cd health_prediction_app
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file in the project root.

Example:

```
GEMINI_API_KEY=YOUR_API_KEY
```

---

# Running the Backend

```bash
uvicorn backend.main:app --reload
```

Backend URL:

```
http://127.0.0.1:8000
```

API Documentation:

```
http://127.0.0.1:8000/docs
```

---

# Running the Frontend

Open a new terminal.

```bash
streamlit run frontend/app.py
```

---

# API Endpoints

| Method | Endpoint       | Description       |
| ------ | -------------- | ----------------- |
| GET    | /patients      | Get all patients  |
| GET    | /patients/{id} | Get patient by ID |
| POST   | /patients      | Create patient    |
| PUT    | /patients/{id} | Update patient    |
| DELETE | /patients/{id} | Delete patient    |

---

# Future Improvements

* User Authentication
* PDF Health Report Export
* Email Notifications
* Health Trend Visualization
* Cloud Database Integration
* Multi-user Support

---

# Challenges Faced

* Integrating the Gemini AI API with FastAPI
* Managing CRUD operations using SQLAlchemy
* Handling validation and duplicate records
* Designing a clean Streamlit interface
* Keeping AI-generated remarks synchronized after updates

---

# Author

**Shraddha Vaidya**

B.Tech Computer Science Engineering

AI/ML Enthusiast

---

