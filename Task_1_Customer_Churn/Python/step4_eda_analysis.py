
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("===== EDA ANALYSIS STARTED =====")

# Load cleaned dataset
df = pd.read_csv(
    "D:/Arrowstack_Internship/Task_1_Customer_Churn/Dataset/cleaned_customer_churn.csv"
)

# Create visualization folder
output_folder = "D:/Arrowstack_Internship/Task_1_Customer_Churn/Visualizations"
os.makedirs(output_folder, exist_ok=True)

# 1. Dataset overview
print("\nDataset Shape:")
print(df.shape)

print("\nChurn Distribution:")
print(df["Churn"].value_counts())

print("\nChurn Percentage:")
print(df["Churn"].value_counts(normalize=True) * 100)

# 2. Churn Distribution Chart
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x="Churn")
plt.title("Customer Churn Distribution")
plt.xlabel("Churn")
plt.ylabel("Number of Customers")
plt.savefig(output_folder + "/churn_distribution.png")
plt.show()

# 3. Contract vs Churn
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Contract", hue="Churn")
plt.title("Contract Type vs Customer Churn")
plt.savefig(output_folder + "/contract_vs_churn.png")
plt.show()

# 4. Monthly Charges vs Churn
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="Churn", y="MonthlyCharges")
plt.title("Monthly Charges vs Customer Churn")
plt.savefig(output_folder + "/monthly_charges_vs_churn.png")
plt.show()

# 5. Tenure vs Churn
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="Churn", y="tenure")
plt.title("Customer Tenure vs Churn")
plt.savefig(output_folder + "/tenure_vs_churn.png")
plt.show()

# 6. Internet Service vs Churn
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="InternetService", hue="Churn")
plt.title("Internet Service vs Customer Churn")
plt.savefig(output_folder + "/internet_service_vs_churn.png")
plt.show()

print("\n===== EDA ANALYSIS COMPLETED =====")
print("All charts saved in Visualizations folder.")
