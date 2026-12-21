## Retail Intelligence and Sales Prediction System

# Introduction

This project is developed to analyse retail sales data and predict sales amounts using Python, Machine Learning and web technologies.

# Problem Statement

Retail businesses need a simple system to analyse sales, understand business performance and estimate sales amounts.

# Project Objectives

- Analyse retail sales data.
- Clean and prepare the dataset.
- Create a sales analytics dashboard.
- Develop a Machine Learning model.
- Build a web-based prediction system.
- Run the API using Docker.
- Manage the project using Git and GitHub.

# Dataset Description

- Dataset format: CSV.
- Total records: 4,000.
- Total columns: 17.
- Contains sales dates, stores, regions, products, prices, discounts, sales amounts, promotions and inventory details.

# Technologies Used

- Python
- Pandas and NumPy
- Matplotlib and Plotly
- Scikit-learn
- Streamlit
- FastAPI
- HTML, CSS and JavaScript
- Docker
- Git and GitHub
- VS Code

# Project Development

  1. # Project Setup

    - Created the project folder and file structure.
    - Set up the Python environment in VS Code.
    - Installed the required Python libraries.

  2. # Data Processing

    - Loaded the CSV dataset.
    - Checked missing and duplicate values.
    - Converted date and numeric columns.
    - Removed invalid records.
    - Created additional analytical columns.

  3. # Exploratory Data Analysis (EDA)

    - Studied the dataset.
    - Checked data distributions.
    - Analysed sales trends.
    - Compared product categories and regions.
    - Used charts to understand the data.

  4. # Sales Analytics Dashboard

  Developed an interactive dashboard using Streamlit.

  Main features:

    - Sales KPI cards.
    - Revenue trends.
    - Product and regional analysis.
    - Store performance.
    - Promotion and sales-channel analysis.
    - Business insights.
    - Data quality information.
    - Filters and data download options.

  5. # Machine Learning Model

    - Selected Sales Amount as the prediction target.
    - Prepared input features.
    - Used data preprocessing pipelines.
    - Applied the Random Forest Regressor.
    - Trained and evaluated the model.
    - Saved the trained model as "sales_model.pkl".

  6. # Backend Development

    - Created a backend using FastAPI.
    - Loaded the trained ML model.
    - Created the "/predict" endpoint.
    - Added input validation.
    - Tested the API using Swagger UI.
    - Confirmed successful prediction responses.

  7. # Frontend Development

   - Created the webpage using HTML.
   - Designed the interface using CSS.
   - Added JavaScript for form handling.
   - Connected the frontend with the FastAPI backend.
   - Displayed predicted sales amounts on the webpage.

  8. # Docker

   - Installed and configured Docker Desktop.
   - Set up WSL2 and Ubuntu.
   - Created a Dockerfile.
   - Built the Docker image.
   - Created and ran the API container.
   - Tested the API through Docker.

  9. # Git and GitHub

   - Installed and configured Git.
   - Created a GitHub repository.
   - Added a ".gitignore" file.
   - Initialised the local repository.
   - Added and committed project files.
   - Connected the local project to GitHub.
   - Pushed the project to GitHub.

# Project Features

- Interactive retail analytics dashboard.
- Data cleaning and analysis.
- Machine Learning-based sales prediction.
- FastAPI backend.
- HTML, CSS and JavaScript frontend.
- Docker containerisation.
- GitHub version control.

# Project Results

- Successfully analysed the retail dataset.
- Created an interactive dashboard.
- Trained and saved a prediction model.
- Successfully tested the prediction API.
- Connected the frontend with the backend.
- Ran the API using Docker.
- Uploaded the project to GitHub.

# Limitations

- Uses a prepared historical dataset.
- Does not currently use live retail data.
- Predictions depend on the provided input data.
- Profit analysis requires product cost information.

# Future Scope

- Real-time sales data integration.
- Sales forecasting.
- SQL database integration.
- Cloud deployment.
- Automated CI/CD pipeline.
- Customer analysis.

# Conclusion

This project combines data analytics, Machine Learning, web development and Docker to build a retail sales analysis and prediction system. It provides practical experience in developing and managing a complete software project.