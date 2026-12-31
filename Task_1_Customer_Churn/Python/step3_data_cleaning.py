
import pandas as pd

# Read original dataset
df = pd.read_csv("D:/Arrowstack_Internship/Task_1_Customer_Churn/Dataset/Telco-Customer-Churn.csv")

print("===== DATA CLEANING STARTED =====")

# 1. Remove duplicate records
df = df.drop_duplicates()

# 2. Clean TotalCharges column
df["TotalCharges"] = df["TotalCharges"].astype(str).str.strip()

# 3. Convert TotalCharges to numeric
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"], errors="coerce"
)

# 4. Handle blank TotalCharges
# Customers with tenure 0 have no accumulated charges
df["TotalCharges"] = df["TotalCharges"].fillna(0)

# 5. Check missing values
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# 6. Check data types
print("\nData Types After Cleaning:")
print(df.dtypes)

# 7. Save cleaned dataset
df.to_csv(
    "D:/Arrowstack_Internship/Task_1_Customer_Churn/Dataset/cleaned_customer_churn.csv",
    index=False
)

print("\nCleaned Dataset Shape:")
print(df.shape)

print("\n===== DATA CLEANING COMPLETED =====")
print("Cleaned dataset saved successfully!")
