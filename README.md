# Flipkart Discount Predictor: Smart Pricing AI

![Project Screenshot](app.png)

## Project Overview
This project was developed to help e-commerce sellers on Flipkart optimize their promotional strategies. Using a dataset of thousands of products, I built a Machine Learning engine that predicts the optimal market discount for a product based on its brand, category, and price point.

The final model achieved a Mean Absolute Error (MAE) of 7.14%, meaning its predictions are highly accurate for real-world commercial decision-making.

## Features
* Automated Data Cleaning: Handling missing values, currency symbols, and logical sanity checks.
* Business-Centric EDA: Visual analysis of how brands and categories dictate discount depth.
* XGBoost Predictive Engine: A high-performance Gradient Boosting model trained on 160+ engineered features.
* Interactive Web Interface: A user-friendly Streamlit app for real-time price forecasting.

## Tech Stack
* Data Analysis: Pandas, NumPy
* Visualization: Matplotlib, Seaborn
* Machine Learning: Scikit-Learn, XGBoost
* Deployment: Streamlit, Joblib

## Key Insights (EDA)
1. Brand Power: Specific brands have unique pricing DNAs. Brand identity is a stronger predictor of discount than the product's actual price.
2. The Rating Myth: There is zero correlation (0.00) between customer ratings and discount depth. High-rated products are discounted just as aggressively as low-rated ones.
3. Aggressive Market: The platform is dominated by discounts in the 50%-60% range, making aggressive promotional strategy mandatory for visibility.

## How to Run the App

### 1. Prerequisites
Ensure you have Python installed. Then, install the required libraries:
\`\`\`bash
pip install pandas numpy scikit-learn xgboost streamlit joblib
\`\`\`

### 2. Files needed
Make sure you have the following files in the same folder:
* app.py
* flipkart_discount_predictor.pkl
* model_columns.pkl

### 3. Launching the Interface
Run the following command in your terminal:
\`\`\`bash
streamlit run app.py
\`\`\`

## Model Performance
* R-squared (R2): 0.6615
* Mean Absolute Error (MAE): 7.14%
* Root Mean Squared Error (RMSE): 11.14%

## Project Structure
\`\`\`text
├── data/                       # Raw and cleaned datasets
├── notebooks/                  # Jupyter Notebook with full EDA & Training
├── flipkart_discount_predictor.pkl # Serialized XGBoost Model
├── model_columns.pkl           # Feature matrix columns
├── app.py                      # Streamlit Web Application
├── app.png                     # Interface screenshot
└── README.md                   # Project Documentation
\`\`\`

---
**Developed by [O Teu Nome]**
Data Scientist specialized in E-commerce Analytics.
