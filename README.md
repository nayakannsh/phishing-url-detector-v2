# 🔐 Phishing URL Detection System

A machine learning–based system that detects phishing URLs using structural URL features.

## 📌 Overview
Phishing attacks use deceptive URLs to steal sensitive information.  
This project detects phishing URLs by analyzing URL characteristics and applying a Random Forest classifier.

## 🚀 Features
- URL length analysis
- HTTPS detection
- Special character frequency
- Subdomain (dot) count
- IP address detection in URLs

## 🧠 Machine Learning Model
- Algorithm: Random Forest Classifier
- Library: Scikit-learn

## 🛠 Tech Stack
- Python
- Pandas
- Scikit-learn

## 📂 Project Structure

## ▶️ How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
python train_model.py
python predict_url.py
