# Customer Churn Investigation

## Arrowstack Data Science Internship – Task 1

### Project Overview
This project focuses on analyzing customer churn in a telecommunications company. The main objective is to identify customer behavior, understand the reasons associated with customer churn, and generate useful business insights to improve customer retention.

Python and data analysis techniques were used to clean, explore, and analyze the customer dataset.

### Project Objectives
- Analyze customer churn patterns.
- Identify important factors affecting customer churn.
- Perform data cleaning and preprocessing.
- Explore customer demographics and service usage.
- Analyze contract types and payment methods.
- Generate business insights and recommendations.

### Dataset Information
- **Dataset:** Telco-Customer-Churn.csv
- **Total Records:** 7,043
- **Total Columns:** 21
- **Cleaned Dataset:** cleaned_customer_churn.csv
- **Missing Values After Cleaning:** 0
- **Duplicate Records After Cleaning:** 0

### Technologies & Libraries Used
- Python 3
- Pandas
- NumPy
- Matplotlib
- Seaborn
- VS Code

### Project Structure

```text
Task_1_Customer_Churn/
│
├── Dataset/
│   ├── Telco-Customer-Churn.csv
│   └── cleaned_customer_churn.csv
│
├── Python/
│   ├── step1_read_dataset.py
│   ├── step2_data_quality_check.py
│   ├── step3_data_cleaning.py
│   ├── step4_eda_analysis.py
│   ├── step5_business_insights.py
│   ├── step6_final_report.py
│   └── step7_project_validation.py
│
├── Visualizations/
│   ├── churn_distribution.png
│   ├── contract_vs_churn.png
│   ├── monthly_charges_vs_churn.png
│   ├── tenure_vs_churn.png
│   └── internet_service_vs_churn.png
│
├── Reports/
│   └── Customer_Churn_Final_Report.txt
│
└── README.md
```

### Project Workflow

**1. Dataset Reading**
- Loaded the customer churn dataset.
- Checked dataset dimensions, columns and data types.

**2. Data Quality Checking**
- Identified missing values.
- Checked duplicate records.
- Examined dataset quality.

**3. Data Cleaning**
- Handled missing values.
- Removed duplicate records.
- Prepared a cleaned dataset for analysis.

**4. Exploratory Data Analysis (EDA)**
- Analyzed overall customer churn distribution.
- Compared churn across contract types.
- Analyzed monthly charges and customer tenure.
- Studied internet service and payment methods.

**5. Business Insights**
- Identified customer groups with higher churn.
- Analyzed important churn patterns.
- Generated customer retention recommendations.

**6. Final Report**
- Prepared a final business insights report.
- Saved project findings and recommendations.

**7. Project Validation**
- Verified project scripts, dataset, report and visualization files.

### Key Results

| Metric | Result |
|---|---:|
| Total Customers | 7,043 |
| Overall Churn Rate | 26.54% |
| Customers Not Churned | 73.46% |
| Missing Values After Cleaning | 0 |
| Duplicate Records After Cleaning | 0 |

### Key Business Insights

1. Month-to-month contract customers had the highest churn rate of 42.71%.
2. Two-year contract customers had a much lower churn rate of 2.83%.
3. Fiber optic internet customers had a churn rate of 41.89%.
4. Electronic check payment customers had a churn rate of 45.29%.
5. Senior citizens had a higher churn rate of 41.68%.
6. Customers who churned had higher average monthly charges of 74.44.
7. Customers who churned had lower average tenure of 17.98 months.

### Business Recommendations

- Provide attractive offers to month-to-month contract customers.
- Improve services for fiber optic internet customers.
- Encourage automatic payment methods.
- Develop special customer retention programs.
- Focus on new customers with shorter tenure.
- Monitor customer satisfaction and monthly charges.

### Conclusion

The Customer Churn Investigation project successfully analyzed customer churn patterns using Python. Data cleaning and exploratory data analysis helped identify important factors associated with customer churn.

The findings can help businesses improve customer retention, reduce churn rates, and make better business decisions.

### Author
**Rajendra Sinh Gohil**

Data Science Student | Aspiring Data Scientist

**Project:** Arrowstack Data Science Internship – Task 1

**Tools:** Python | Pandas | NumPy | Matplotlib | Seaborn
