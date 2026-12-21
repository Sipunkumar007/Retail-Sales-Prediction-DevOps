import pandas as pd

df = pd.read_csv("Retail_Dataset_Rupees_4000_Clean.csv")

print("Dataset Shape:", df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head())

print("\nDate Range:")
print(df["Sale_Date"].min())
print(df["Sale_Date"].max())