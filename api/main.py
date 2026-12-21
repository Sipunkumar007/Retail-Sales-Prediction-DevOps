from pathlib import Path
from datetime import date

import joblib
import pandas as pd

from fastapi import FastAPI
from pydantic import BaseModel, Field


# 1. Create FastAPI application
app = FastAPI(
    title="Retail Sales Prediction API",
    description="API for predicting retail sales using Machine Learning",
    version="1.0"
)

#CORS configuration
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 2. Load trained ML model
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "sales_model.pkl"

model = joblib.load(MODEL_PATH)


# 3. Define input information
class SalesInput(BaseModel):

    Store_ID: str
    Region: str
    Product_Category: str

    Units_Sold: int = Field(gt=0)
    Unit_Price: float = Field(ge=0)
    Discount_Pct: float = Field(ge=0, le=100)

    Promotion_Type: str
    Payment_Method: str
    Sales_Channel: str
    Holiday_Flag: str

    Store_Footfall: int = Field(ge=0)
    Online_Orders: int = Field(ge=0)
    Inventory_Level: int = Field(ge=0)

    Sale_Date: date


# 4. Home page
@app.get("/")
def home():

    return {
        "message": "Welcome to Retail Sales Prediction API",
        "status": "API is running"
    }


# 5. Sales prediction endpoint
@app.post("/predict")
def predict_sales(data: SalesInput):

    input_data = pd.DataFrame([{
        "Store_ID": data.Store_ID,
        "Region": data.Region,
        "Product_Category": data.Product_Category,
        "Units_Sold": data.Units_Sold,
        "Unit_Price": data.Unit_Price,
        "Discount_Pct": data.Discount_Pct,
        "Promotion_Type": data.Promotion_Type,
        "Payment_Method": data.Payment_Method,
        "Sales_Channel": data.Sales_Channel,
        "Holiday_Flag": data.Holiday_Flag,
        "Store_Footfall": data.Store_Footfall,
        "Online_Orders": data.Online_Orders,
        "Inventory_Level": data.Inventory_Level,
        "Sale_Month": data.Sale_Date.month,
        "Sale_Day": data.Sale_Date.day,
        "Sale_Weekday": data.Sale_Date.weekday()
    }])

    prediction = model.predict(input_data)[0]

    return {
        "predicted_sales_amount": round(float(prediction), 2),
        "currency": "INR",
        "message": "Sales prediction successful"
    }