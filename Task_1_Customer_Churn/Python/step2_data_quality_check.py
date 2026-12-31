
import pandas as pd

# Read dataset
df = pd.read_csv("D:/Arrowstack_Internship/Task_1_Customer_Churn/Dataset/Telco-Customer-Churn.csv")

print("===== DATA QUALITY CHECK =====")

# 1. Dataset shape
print("\n1. Dataset Shape:")
print(df.shape)

# 2. Missing values
print("\n2. Missing Values:")
print(df.isnull().sum())

# 3. Duplicate records
print("\n3. Duplicate Records:")
print(df.duplicated().sum())

# 4. Duplicate Customer IDs
print("\n4. Duplicate Customer IDs:")
print(df["customerID"].duplicated().sum())

# 5. Data types
print("\n5. Data Types:")
print(df.dtypes)

# 6. TotalCharges blank values
print("\n6. Blank TotalCharges:")
print((df["TotalCharges"].astype(str).str.strip() == "").sum())

# 7. Churn distribution
print("\n7. Churn Distribution:")
print(df["Churn"].value_counts())

# 8. Statistical summary
print("\n8. Statistical Summary:")
print(df.describe())

print("\n===== QUALITY CHECK COMPLETED =====")
