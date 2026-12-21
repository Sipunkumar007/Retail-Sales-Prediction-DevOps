from pathlib import Path

import pandas as pd
import joblib

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

from src.data_processing import load_and_prepare_data


# 1. Load dataset
BASE_DIR = Path(__file__).parent

DATA_FILE = BASE_DIR / "Retail_Dataset_Rupees_4000_Clean.csv"

df, quality_report = load_and_prepare_data(DATA_FILE)

print("Dataset loaded successfully")
print("Rows:", len(df))


# 2. Create date features
df["Sale_Month"] = df["Sale_Date"].dt.month
df["Sale_Day"] = df["Sale_Date"].dt.day
df["Sale_Weekday"] = df["Sale_Date"].dt.dayofweek


# 3. Select input features
features = [
    "Store_ID",
    "Region",
    "Product_Category",
    "Units_Sold",
    "Unit_Price",
    "Discount_Pct",
    "Promotion_Type",
    "Payment_Method",
    "Sales_Channel",
    "Holiday_Flag",
    "Store_Footfall",
    "Online_Orders",
    "Inventory_Level",
    "Sale_Month",
    "Sale_Day",
    "Sale_Weekday"
]

target = "Sales_Amount"

X = df[features]
y = df[target]


# 4. Separate categorical and numerical columns
categorical_features = [
    "Store_ID",
    "Region",
    "Product_Category",
    "Promotion_Type",
    "Payment_Method",
    "Sales_Channel",
    "Holiday_Flag"
]

numerical_features = [
    column for column in features
    if column not in categorical_features
]


# 5. Prepare numerical data
numerical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median"))
])


# 6. Prepare categorical data
categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])


# 7. Combine preprocessing
preprocessor = ColumnTransformer([
    ("numerical", numerical_pipeline, numerical_features),
    ("categorical", categorical_pipeline, categorical_features)
])


# 8. Build ML model
model = Pipeline([
    ("preprocessor", preprocessor),
    ("regressor", RandomForestRegressor(
        n_estimators=200,
        random_state=42,
        min_samples_leaf=2,
        n_jobs=-1
    ))
])


# 9. Chronological train-test split
df = df.sort_values("Sale_Date").reset_index(drop=True)

split_index = int(len(df) * 0.80)

X_train = X.iloc[:split_index]
X_test = X.iloc[split_index:]

y_train = y.iloc[:split_index]
y_test = y.iloc[split_index:]


# 10. Train model
print("\nTraining model...")

model.fit(X_train, y_train)


# 11. Make predictions
predictions = model.predict(X_test)


# 12. Evaluate model
mae = mean_absolute_error(y_test, predictions)

rmse = mean_squared_error(
    y_test, predictions
) ** 0.5

r2 = r2_score(y_test, predictions)


print("\nMODEL PERFORMANCE")
print("-------------------------")
print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))
print("R2 Score:", round(r2, 4))


# 13. Save trained model
MODEL_FILE = BASE_DIR / "sales_model.pkl"

joblib.dump(model, MODEL_FILE)

print("\nModel saved successfully!")
print("Location:", MODEL_FILE)