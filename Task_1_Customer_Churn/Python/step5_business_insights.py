
import pandas as pd

print("===== BUSINESS INSIGHTS STARTED =====")

# Load cleaned dataset
df = pd.read_csv(
    "D:/Arrowstack_Internship/Task_1_Customer_Churn/Dataset/cleaned_customer_churn.csv"
)

# 1. Overall Churn Rate
churn_rate = (df["Churn"] == "Yes").mean() * 100
print("\n1. Overall Churn Rate:")
print(round(churn_rate, 2), "%")

# 2. Churn by Contract
print("\n2. Churn Rate by Contract:")
contract_churn = df.groupby("Contract")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)
print(contract_churn.round(2))

# 3. Churn by Internet Service
print("\n3. Churn Rate by Internet Service:")
internet_churn = df.groupby("InternetService")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)
print(internet_churn.round(2))

# 4. Churn by Payment Method
print("\n4. Churn Rate by Payment Method:")
payment_churn = df.groupby("PaymentMethod")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)
print(payment_churn.round(2))

# 5. Churn by Senior Citizen
print("\n5. Churn Rate by Senior Citizen:")
senior_churn = df.groupby("SeniorCitizen")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)
print(senior_churn.round(2))

# 6. Average Monthly Charges
print("\n6. Average Monthly Charges:")
monthly_charges = df.groupby("Churn")["MonthlyCharges"].mean()
print(monthly_charges.round(2))

# 7. Average Tenure
print("\n7. Average Customer Tenure:")
tenure = df.groupby("Churn")["tenure"].mean()
print(tenure.round(2))

# 8. Business Recommendations
print("\n===== BUSINESS RECOMMENDATIONS =====")
print("1. Improve customer retention for high-churn contract groups.")
print("2. Provide special offers to customers with short tenure.")
print("3. Review pricing for customers with high monthly charges.")
print("4. Improve services for customers with high churn rates.")
print("5. Encourage customers to choose longer-term contracts.")

print("\n===== BUSINESS INSIGHTS COMPLETED =====")
