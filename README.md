# 📊 Project Hours Dashboard 2025

A Streamlit web application that calculates monthly project hours from an uploaded Excel file.

---

## 🚀 Features

- Upload Excel file (.xlsx)
- Automatic monthly aggregation
- Project-based hour calculation
- Downloadable Excel report
- Clean and simple dashboard interface

---

## 📂 Required Excel Format

Your Excel file must contain the following columns:

| Column Name | Description |
|------------|------------|
| Date       | Work date |
| Project    | Project name |
| Hours      | Number of hours worked |

Example:

| Date       | Project     | Hours |
|------------|------------|-------|
| 2025-01-03 | Website    | 5     |
| 2025-01-04 | Marketing  | 3     |

---

## 🛠 Run Locally

1. Install requirements:
   pip install -r requirements.txt

2. Run the app:
   streamlit run app.py

---

## 🌐 Deployment

Main file:
app.py

Branch:
main

---

## 📦 Requirements

- streamlit
- pandas
- openpyxl

---

Author: Richard Brons  
Year: 2025
