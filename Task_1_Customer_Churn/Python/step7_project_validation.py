
import os
import pandas as pd

print("===== PROJECT VALIDATION STARTED =====")

base_path = "D:/Arrowstack_Internship/Task_1_Customer_Churn"

required_files = [
    "Dataset/Telco-Customer-Churn.csv",
    "Dataset/cleaned_customer_churn.csv",
    "Python/step1_read_dataset.py",
    "Python/step2_data_quality_check.py",
    "Python/step3_data_cleaning.py",
    "Python/step4_eda_analysis.py",
    "Python/step5_business_insights.py",
    "Python/step6_final_report.py",
    "Reports/Customer_Churn_Final_Report.txt",
    "Visualizations/churn_distribution.png",
    "Visualizations/contract_vs_churn.png",
    "Visualizations/monthly_charges_vs_churn.png",
    "Visualizations/tenure_vs_churn.png",
    "Visualizations/internet_service_vs_churn.png"
]

print("\nFILE VALIDATION:")

missing_files = []

for file in required_files:
    full_path = os.path.join(base_path, file)

    if os.path.exists(full_path):
        print("[OK] ", file)
    else:
        print("[MISSING] ", file)
        missing_files.append(file)

# Dataset validation
dataset_path = base_path + "/Dataset/cleaned_customer_churn.csv"
df = pd.read_csv(dataset_path)

print("\nDATASET VALIDATION:")
print("Rows:", len(df))
print("Columns:", len(df.columns))
print("Missing Values:", df.isnull().sum().sum())
print("Duplicate Records:", df.duplicated().sum())

print("\nFINAL STATUS:")

if len(missing_files) == 0 and df.isnull().sum().sum() == 0:
    print("PROJECT VALIDATION SUCCESSFUL!")
else:
    print("PROJECT VALIDATION NEEDS ATTENTION.")
    print("Missing Files:", missing_files)

print("\n===== PROJECT VALIDATION COMPLETED =====")
