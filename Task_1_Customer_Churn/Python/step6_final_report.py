
import pandas as pd
import os

print("===== FINAL REPORT GENERATION STARTED =====")

# Load cleaned dataset
df = pd.read_csv(
    "D:/Arrowstack_Internship/Task_1_Customer_Churn/Dataset/cleaned_customer_churn.csv"
)

# Report folder
report_folder = "D:/Arrowstack_Internship/Task_1_Customer_Churn/Reports"
os.makedirs(report_folder, exist_ok=True)

# Calculate insights
total_customers = len(df)
churned_customers = (df["Churn"] == "Yes").sum()
churn_rate = (churned_customers / total_customers) * 100

contract_churn = df.groupby("Contract")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)

internet_churn = df.groupby("InternetService")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)

payment_churn = df.groupby("PaymentMethod")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)

avg_monthly = df.groupby("Churn")["MonthlyCharges"].mean()
avg_tenure = df.groupby("Churn")["tenure"].mean()

# Build report
report = f"""
CUSTOMER CHURN INVESTIGATION
============================

1. PROJECT INTRODUCTION
This project investigates customer churn in a telecommunications company.
The main objective is to understand customer behavior and identify factors
associated with customer churn.

2. DATASET INFORMATION
Total Customers: {total_customers}
Total Columns: {df.shape[1]}
Churned Customers: {churned_customers}
Overall Churn Rate: {churn_rate:.2f}%

3. DATA CLEANING
- Checked missing values.
- Checked duplicate records.
- Removed duplicate records where present.
- Converted TotalCharges into numeric format.
- Replaced missing TotalCharges values with 0.

4. EXPLORATORY DATA ANALYSIS

Contract-wise Churn Rate:
{contract_churn.round(2).to_string()}

Internet Service-wise Churn Rate:
{internet_churn.round(2).to_string()}

Payment Method-wise Churn Rate:
{payment_churn.round(2).to_string()}

5. KEY BUSINESS INSIGHTS

- Customers with month-to-month contracts have the highest
  contract-wise churn rate.
- Fiber optic customers have a higher churn rate than other
  internet service groups.
- Electronic check users have the highest payment-wise churn rate.
- Senior citizens have a higher churn rate than non-senior citizens.
- Average monthly charges of churned customers:
  {avg_monthly.get("Yes", 0):.2f}
- Average tenure of churned customers:
  {avg_tenure.get("Yes", 0):.2f} months.

6. BUSINESS RECOMMENDATIONS

- Offer retention plans to month-to-month contract customers.
- Improve customer experience for fiber optic users.
- Investigate payment-related customer difficulties.
- Provide suitable offers to senior citizen customers.
- Contact new customers regularly to improve retention.

7. CONCLUSION

The analysis shows an overall customer churn rate of
{churn_rate:.2f}%.

Contract type, internet service, payment method, customer tenure,
and monthly charges are useful factors for understanding churn.

The company can use these findings to improve customer satisfaction
and develop better customer retention strategies.

============================
END OF REPORT
============================
"""

# Save report
report_path = report_folder + "/Customer_Churn_Final_Report.txt"

with open(report_path, "w", encoding="utf-8") as file:
    file.write(report)

print("\nFinal Report Generated Successfully!")
print("Saved at:", report_path)

print("\n===== FINAL REPORT GENERATION COMPLETED =====")
