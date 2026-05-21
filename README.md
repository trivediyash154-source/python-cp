# FraudShield — Credit Card Fraud Detection System

AI-powered fraud detection web app built with Python, Flask, and Scikit-learn.

---

## Quick Start

```bash
# 1. Install dependencies
pip install flask werkzeug scikit-learn pandas numpy joblib

# 2. Train the ML model (run once)
python train_model.py

# 3. Start the app
python app.py
```

Open → **http://127.0.0.1:8080**
Login: `admin` / `admin123`

---

## Project Structure

```
credit_card_fraud_detection/
├── app.py                  ← Flask app (all routes, DB, ML logic)
├── train_model.py          ← Train & save the Random Forest model
├── minify.py               ← Minifies CSS, JS, HTML (run before viva)
├── model/
│   ├── fraud_detector.pkl  ← Trained model
│   └── scaler.pkl          ← Feature scaler
├── dataset/
│   └── credit_card_data.csv
├── database/
│   └── fraud_detection.db  ← SQLite (auto-created)
├── templates/              ← Jinja2 HTML templates (minified)
├── static/
│   ├── css/style.min.css   ← Minified stylesheet
│   └── js/main.min.js      ← Minified JavaScript
└── requirements.txt
```

---

## Features

| Feature | Details |
|---|---|
| Login / Signup | Session-based auth, PBKDF2 password hashing |
| Dashboard | Live KPI cards + Chart.js fraud trends |
| Fraud Detection | Manual entry — customer, amount, merchant, time |
| Transaction History | Paginated table of all past predictions |
| Export Report | Download results as CSV |
| Admin Panel | Manage users, view stats |
| Currency | Indian Rupees (₹ INR) |

---

## Machine Learning

| Setting | Value |
|---|---|
| Algorithm | Random Forest Classifier |
| Trees | 150 estimators |
| Dataset | 15,000 synthetic transactions (3% fraud) |
| Accuracy | >99% |
| Features | Time, V1–V28 (PCA), Amount (30 total) |
| Scaler | StandardScaler |

**Fraud scoring uses a hybrid approach:**
- ML model probability (Random Forest output)
- Rule-based score: Amount + Merchant trust + Time of day
- Final = `max(ML score, rule score)` — above 50% → Fraud

---

## Fraud Scoring Rules (INR)

| Factor | Low Risk | High Risk |
|---|---|---|
| Amount | ₹0–₹20,000 | ₹1L+ |
| Merchant | Amazon/Flipkart/Bank | Unverified site (+35) |
| Time | Morning/Afternoon | Night 12am–5am (+20) |

---

## Tech Stack

- **Backend**: Python 3, Flask
- **ML**: scikit-learn, joblib, NumPy, Pandas
- **Database**: SQLite (sqlite3)
- **Frontend**: HTML5, CSS3, JavaScript (all minified)
- **Charts**: Chart.js 4
- **Icons**: Font Awesome 6
- **Security**: Werkzeug PBKDF2-SHA256 password hashing

---

## Run Commands

```bash
# Train model
python train_model.py

# Start app
python app.py

# Minify all CSS/JS/HTML (before submission/viva)
python minify.py
```
