## PROJECT GUIDE

# Retail Intelligence & Sales Prediction System

# Project Introduction

- This project is based on Retail Data Analytics and Machine Learning.
- It analyzes retail sales data and identifies useful business information.
- It uses Machine Learning to predict sales amounts.
- It provides a dashboard and a web-based prediction interface.

# Project Objectives

- Analyze retail sales data.
- Clean and organize the dataset.
- Find sales trends and patterns.
- Create an interactive dashboard.
- Train a sales prediction model.
- Develop a backend API.
- Connect the frontend with the backend.
- Use Docker for application containerization.
- Manage code using Git and GitHub.

# Technologies Used

Technology           :  Purpose
Python              -> Programming
Pandas              -> Data cleaning
NumPy               -> Numerical operations
Plotly              -> Data visualization
Streamlit           -> Analytics dashboard
Scikit-learn        -> Machine Learning
Random Forest       -> Sales prediction
FastAPI             -> Backend development
HTML                -> Webpage structure
CSS                 -> Webpage design
JavaScript          -> Frontend functionality
Docker              -> Containerization
Git and GitHub      -> Version control

# Data Analytics

- Data Analytics means collecting, cleaning and analyzing data to find useful information.

Main activities:

- Load the retail dataset.
- Check missing and duplicate values.
- Clean and prepare data.
- Perform Exploratory Data Analysis (EDA).
- Create charts and graphs.
- Calculate business KPIs.
- Identify sales trends and business insights.

# Retail Analytics Dashboard

The dashboard is developed using Streamlit.

Main file: "app.py"

Dashboard features:

- Sales KPI cards.
- Revenue trend analysis.
- Product category analysis.
- Regional sales comparison.
- Store performance analysis.
- Promotion and channel analysis.
- Operational exception signals.
- Data quality information.
- Filtered data downloads.

# Machine Learning

Machine Learning allows computers to learn patterns from data and make predictions.

This project uses Random Forest Regression.

Main file: "train_model.py"

Main steps:

- Load the dataset.
- Select input features.
- Select the target variable.
- Preprocess the data.
- Split training and testing data.
- Train the Random Forest model.
- Evaluate model performance.
- Save the trained model.

Target variable: "Sales_Amount"

Saved model: "sales_model.pkl"

Evaluation metrics:

- MAE : Mean Absolute Error.
- RMSE : Root Mean Squared Error.
- R² : R-squared score.

# Backend Development

Backend is developed using FastAPI.

Main file: "api/main.py"

Main functions:

- Load the trained model.
- Receive user input.
- Validate input data.
- Generate sales predictions.
- Return results in JSON format.

Important API endpoints:

- "GET /" : Checks API status.
- "POST /predict" : Predicts sales amounts.

API documentation:

"http://127.0.0.1:8000/docs"

# Frontend Development

The frontend is developed using:

- HTML -> Creates webpage structure.
- CSS -> Designs the webpage.
- JavaScript -> Handles user interaction.

Frontend files:

- "frontend/index.html"
- "frontend/style.css"
- "frontend/script.js"

The frontend sends user information to FastAPI and displays the predicted sales amount.

# Docker

Docker is used to package the backend application and its dependencies.

Important concepts:

- Dockerfile -> Contains build instructions.
- Docker Image -> Application package.
- Docker Container -> Running application instance.

Docker helps run the backend in a consistent environment.

# Git and GitHub

- Git tracks project changes.
- GitHub stores the project repository.
- "git add" stages changes.
- "git commit" saves changes locally.
- "git push" uploads changes to GitHub.
- "git pull" downloads remote changes.

# Project Workflow

1. Load retail dataset.
2. Clean and prepare data.
3. Analyze sales information.
4. Create the Streamlit dashboard.
5. Train the machine learning model.
6. Save the trained model.
7. Develop the FastAPI backend.
8. Create the frontend.
9. Connect frontend and backend.
10. Test sales prediction.
11. Run the backend using Docker.
12. Upload project code to GitHub.

# How to Run the Project

- Install dependencies:

- pip install -r requirements.txt

- Run Streamlit dashboard:

- streamlit run app.py

- Train the model:

- python train_model.py

- Run FastAPI:

- python -m uvicorn api.main:app --reload

- Run frontend in another terminal:

- python -m http.server 5500 --directory frontend

- Open "http://127.0.0.1:5500".

- Run using Docker:

docker build -t retail-sales-api .
docker run -d -p 8000:8000 --name retail-sales-container retail-sales-api

# Project Limitations

- Uses a prepared CSV dataset.
- Prediction inputs are entered manually.
- Does not yet use live retail data.
- Does not provide automatic future sales forecasting.
- Cloud deployment and CI/CD are not yet implemented.

# Future Scope

- Real-time retail data integration.
- SQL database connection.
- Improved sales forecasting.
- Automated testing.
- GitHub Actions CI/CD.
- Cloud deployment.
- Application monitoring.

# Conclusion

- The project combines Data Analytics, Machine Learning and Web Development.
- It analyzes retail sales information.
- It provides an interactive dashboard.
- It predicts sales amounts using Random Forest Regression.
- It uses FastAPI and Docker for backend application development.
- Git and GitHub help manage the project code.

The project provides a foundation for building an advanced retail analytics and sales prediction application.