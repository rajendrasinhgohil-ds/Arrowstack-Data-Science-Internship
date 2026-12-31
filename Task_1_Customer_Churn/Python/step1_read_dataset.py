
import pandas as pd

# Load Customer Churn Dataset
df = pd.read_csv("D:/Arrowstack_Internship/Task_1_Customer_Churn/Dataset/Telco-Customer-Churn.csv")

# Display first 5 rows5
print("First 5 Records:")
print(df.head())

# Dataset Shape
print("\nDataset Shape:")
print(df.shape)

# Column Names
print("\nColumn Names:")
print(df.columns.tolist())

# Dataset Information
print("\nDataset Information:")
print(df.info())
