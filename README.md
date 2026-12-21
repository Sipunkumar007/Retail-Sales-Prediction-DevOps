## Retail Intelligence and Sales Prediction System

A Python-based retail project that analyses sales data and predicts sales amounts using Machine Learning. It includes an interactive dashboard, web interface, backend API and Docker support.

# Project Objectives

- Analyse retail sales data.
- Understand sales performance.
- Identify product and store trends.
- Predict sales amounts.
- Build a web-based prediction system.
- Manage and run the application using modern development tools.

# Dataset

- Format: CSV
- Records: 4,000
- Columns: 17
- Contains transaction, product, store, region, price, discount, sales and inventory information.

# Technology Stack

    Technology               :         Purpose
    Python                   -> Main programming language
    Pandas, NumPy            -> Data processing
    Matplotlib, Plotly       -> Data visualisation
    Scikit-learn             -> Machine Learning
    Streamlit                -> Analytics dashboard
    FastAPI                  -> Backend API
    HTML, CSS, JavaScript    -> Frontend
    Docker                   -> Containerisation
    Git and GitHub           -> Version control
    VS Code                  -> Development environment

# Main Features

    *Data Analytics

    - Data cleaning and preprocessing.
    - Exploratory Data Analysis (EDA).
    - Sales KPI analysis.
    - Revenue trend analysis.
    - Product, region and store comparison.
    - Promotion and sales-channel analysis.
    - Inventory and audit insights.
    - Data quality checking.
    - CSV and report downloads.

    *Machine Learning

    - Random Forest Regressor.
    - Data preprocessing pipeline.
    - Model training and evaluation.
    - Saved model: "sales_model.pkl".
    - Sales amount prediction.

    *Web Application

    - FastAPI backend.
    - "/predict" API endpoint.
    - HTML, CSS and JavaScript frontend.
    - Frontend connected with the prediction API.
    - Prediction results displayed in INR.

    *Docker and GitHub

    - Dockerfile created.
    - Docker image built.
    - API container tested.
    - Git repository created.
    - Project uploaded to GitHub.

# Project Structure

    Retail_Intelligence_Sales_Prediction_System/
    │
    ├── api/
    │   └── main.py
    │
    ├── frontend/
    │   ├── index.html
    │   ├── style.css
    │   └── script.js
    │
    ├── src/
    │   ├── analytics.py
    │   └── data_processing.py
    │
    ├── .streamlit/
    │   └── config.toml
    │
    ├── app.py
    ├── train_model.py
    ├── check_dataset.py
    ├── sales_model.pkl
    ├── Retail_Dataset_Rupees_4000_Clean.csv
    ├── Dockerfile
    ├── requirements.txt
    ├── .gitignore
    ├── PROJECT_ARCHITECTURE.md
    ├── PROJECT_GUIDE.md
    ├── PROJECT_REPORT_TEMPLATE.md
    └── PROJECT_SUMMARY.md

# Installation

    - Open the project folder in VS Code terminal.

    - Create a virtual environment:

    - python -m venv .venv

    - Activate it on Windows:

    - .venv\Scripts\activate

    - Install the required libraries:

    - pip install -r requirements.txt

# Run the Project

- Run the Analytics Dashboard

- streamlit run app.py

- Train the Machine Learning Model

- python train_model.py

- Run the FastAPI Backend

- python -m uvicorn api.main:app --reload

- Open the API documentation:

- http://127.0.0.1:8000/docs

- Run the Frontend

- Open another terminal:

- python -m http.server 5500 --directory frontend

- Open the frontend:

- http://127.0.0.1:5500

- Keep the FastAPI backend running while testing the frontend.

# Run Using Docker

- Build the Docker image:

- docker build -t retail-sales-api .

- Run the container:

- docker run -d -p 8000:8000 --name retail-sales-container retail-sales-api

- Open:

http://127.0.0.1:8000/docs

# Project Results

- Retail data successfully processed and analysed.
- Interactive Streamlit dashboard developed.
- Random Forest model trained and saved.
- FastAPI prediction endpoint tested successfully.
- Frontend connected to the backend.
- Docker container successfully tested.
- Project pushed to GitHub.

# Limitations

- Uses a prepared historical dataset.
- Does not currently use live retail data.
- Profit analysis requires product cost information.
- Prediction accuracy depends on the input data.

# Future Scope

- Real-time data integration.
- SQL database integration.
- Sales forecasting.
- Cloud deployment.
- Automated CI/CD pipeline.
- Customer segmentation.

# Conclusion

This project combines Data Analytics, Machine Learning, Backend Development, Frontend Development and Docker to create a retail sales analysis and prediction system.