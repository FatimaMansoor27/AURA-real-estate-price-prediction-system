# 🏛️ AURA — AI House Price Prediction System

An interactive, high-precision Machine Learning web application designed to predict real estate prices based on property features and location demographics. Built with **Flask**, **Scikit-Learn**, and styled with a sleek **Dark Mode Luxury (Glassmorphism)** theme using **Tailwind CSS**.

---

## ✨ Features

* **AI-Powered Valuation:** Trained on real-world housing datasets using Linear Regression.
* **Modern Luxury UI:** Dark charcoal theme featuring glassmorphism elements, gold accents, and responsive design.
* **Instant Dynamic Calculation:** Real-time input handling with cleanly formatted currency estimations.
* **Lightweight & Fast:** Built with Flask for minimal overhead and high execution speeds.

---

## 🛠️ Tech Stack

* **Backend & ML Engine:** Python 3.x, Flask, Scikit-Learn, NumPy, Pandas
* **Frontend:** HTML5, Tailwind CSS (CDN), Custom CSS (Glassmorphism & Gradients)
* **Dataset:** Kaggle USA Housing Dataset

---

## 📁 Project Directory Structure

```text
house_price_predictor/
│
├── USA_Housing.csv       # Kaggle Housing Dataset
├── requirements.txt      # Project Dependencies
├── train_model.py        # Data Cleaning & ML Model Training Script
├── app.py                # Flask Server & API Endpoint
├── house_model.pkl       # Saved Trained ML Model Binary (Auto-generated)
├── README.md             # Project Documentation
└── templates/
    └── index.html        # Glassmorphic Luxury Frontend Interface