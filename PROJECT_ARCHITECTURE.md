# Project Architecture

# Retail Intelligence & Sales Prediction System
- The project follows a modular architecture that separates data processing, analytics, machine learning, user interfaces and backend services. Each layer performs a specific responsibility and works together to provide retail sales analysis and prediction.

## 1. Presentation Layer
- The presentation layer provides interfaces for users to interact with the system.

# Streamlit Dashboard

`app.py` contains the Streamlit user interface. It manages:

- Sidebar filters
- KPI cards
- Dashboard tabs
- Interactive Plotly visualisations
- Data previews and downloads
- Retail sales performance analysis

## Web Frontend
- The frontend/ directory contains the web-based prediction interface.

# index.html 
- Defines the webpage structure and prediction form.

# style.css 
- Manages the webpage design and layout.

# script.js 
- Handles user input and communicates with the   backend API.
- Displays the predicted sales amount.

## 2. Data Processing Layer

`src/data_processing.py` manages:

- CSV loading
- Required-column validation
- Currency and numeric conversion
- Date conversion
- Duplicate and invalid-row handling
- Derived business columns
- Dimension and date filtering
- Data-quality reporting

## 3. Analytics Layer

`src/analytics.py` contains reusable business calculations:

- KPI calculation
- Previous-period percentage changes
- Revenue trend aggregation
- Category performance summary
- Store scorecard
- Promotion performance summary
- Operational exception signals
- Executive insights

## Machine Learning Layer
- train_model.py handles the machine learning model development and training process.Its responsibilities include:

- Loading the prepared retail dataset
- Selecting input features and target variables
- Preprocessing numerical and categorical features
- Splitting data into training and testing sets
- Training a Random Forest Regression model
- Evaluating model performance
- Saving the trained model

# The trained model is stored as:
- sales_model.pkl

## Backend API Layer
- api/main.py contains the FastAPI backend.Its responsibilities include:
- Loading the trained machine learning model
- Accepting prediction requests
- Validating incoming data
- Preparing input features for prediction
- Generating predicted sales amounts
- Returning prediction results in JSON format

## 4. Configuration Layer

`.streamlit/config.toml` stores dashboard theme and application-level settings.
- .requirements.txt contains the Python dependencies required to run the project.
- .gitignore specifies files and folders that should not be tracked by Git.

## Containerization Layer
- The Dockerfile defines how the FastAPI application is packaged into a Docker image.

- Docker helps provide a consistent environment with the required Python dependencies and application files.

- The container exposes port 8000 for the backend API.

## Version Control and DevOps Layer
 - Git and GitHub are used to manage the project's source code and version history.
- Git tracks code changes.
- GitHub stores the project repository.
- Git commits record project changes.
- Git push uploads local changes to GitHub.
- GitHub Actions can be added to automate testing and build checks through a CI/CD workflow.

## Why This Structure Is Better
- Theproject separates different responsibilities into individual layers instead of keeping all the code in one script.
- This modular structure makes the application:
    - Easier to understand
    - Easier to maintain
    - Easier to test
    - More organized
    - Easier to extend with additional features
- It also connects data analytics, machine learning, backend development, frontend development and containerization in one project.

## Possible Production Extension

- The current system can be extended with additional capabilities such as:
    - SQL database integration
    - Live retail transaction data
    - Automated data updates
    - User authentication
    - Role-based access
    - Automated testing
    - CI/CD pipeline implementation
    - Cloud deployment
    - Application monitoring