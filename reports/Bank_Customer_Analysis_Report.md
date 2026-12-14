# Bank Customer Analysis — Project Report

## 1. Project Overview
The **Bank Customer Analysis** project is an end-to-end retail banking analytics solution built to examine customer demographics, account balances, product adoption, engagement, and customer churn across **10,000** banking customers. It combines object-oriented Python analysis, structured SQL querying, Power BI reporting, static PNG visualizations, and an interactive **Streamlit** web dashboard.

---

## 2. Business Problem
Retail banks face ongoing customer attrition (churn), which directly erodes deposit balances and recurring product revenue. Without a clear view of which geographic markets, balance tiers, age groups, and product segments drive churn, retention teams cannot target high-risk customers effectively.

---

## 3. Business Objectives
- Quantify overall portfolio health: total deposits, average balance, credit score profile, activity rate, and churn rate.
- Identify geographic, demographic, and behavioral drivers of customer churn.
- Segment customers by account balance tier, product holdings, and active membership status.
- Deliver an interactive, privacy-safe web dashboard (excluding individual customer IDs and customer-level financial records) alongside reproducible Python and SQL workflows.

---

## 4. Dataset Description
- **Source File:** `dataset/Bank Customer Churn Prediction.csv`
- **Dimensions:** **10,000 rows** × **12 columns**
- **Data Quality:** **0 missing values** and **0 duplicate records**

| Column | Data Type | Description |
|---|---|---|
| `customer_id` | Integer | Unique customer identifier (excluded from public dashboard views) |
| `credit_score` | Integer | Customer credit score (mean: **650.53**) |
| `country` | String | Customer country (`France`: 5,014; `Germany`: 2,509; `Spain`: 2,477) |
| `gender` | String | Customer gender (`Male`: 5,457; `Female`: 4,543) |
| `age` | Integer | Customer age in years (mean: **38.92**, median: **37**) |
| `tenure` | Integer | Years with the bank (mean: **5.01**) |
| `balance` | Float | Account balance in USD (mean: **$76,485.89**, median: **$97,198.54**) |
| `products_number` | Integer | Number of bank products held (`1` to `4`) |
| `credit_card` | Integer | Credit card ownership flag (`1` = Yes: 70.55%, `0` = No: 29.45%) |
| `active_member` | Integer | Active membership flag (`1` = Active: 51.51%, `0` = Inactive: 48.49%) |
| `estimated_salary` | Float | Estimated annual salary (mean: **$100,090.24**) |
| `churn` | Integer | Churn indicator (`1` = Churned: 20.37%, `0` = Retained: 79.63%) |

---

## 5. Tools and Technologies
- **Python 3**: `pandas`, `numpy`, `matplotlib`, `seaborn`, `plotly`
- **Web Application**: `streamlit` (Navy `#092448` / Card `#12345A` / Gold `#D4AF37` theme)
- **Database & Querying**: MySQL-compatible SQL (`sql/bank_customer_analysis.sql`), verified via SQLite
- **Business Intelligence**: Power BI Desktop (`powerbi/Bank_Customer_Analysis.pbix`)
- **Version Control & Deployment**: Git, GitHub, Streamlit Community Cloud

---

## 6. Python Methodology
The Jupyter Notebook (`notebooks/Bank_Customer_Analysis.ipynb`) implements an object-oriented `BankCustomerAnalysis` class encapsulating:
- **Data Quality Checks**: `check_missing_values()`, `check_duplicates()`, `remove_duplicates()`, `handle_missing_values()`.
- **Descriptive & Financial Aggregations**: `gender_distribution()`, `age_analysis()`, `country_distribution()`, `total_balance()`, `average_balance()`, `highest_balance()`, `lowest_balance()`, `churn_distribution()`, `product_distribution()`.
- **Visualizations**: High-resolution PNG charts saved to `visualizations/`, covering age, gender, country, balance distribution, balance by country, active vs. inactive status, churn analysis, product usage, customer segmentation, age vs. balance scatter plot, and correlation heatmap.
- **Business Insights**: `generate_business_insights()` computes key portfolio KPIs and segmented churn rates.

---

## 7. SQL Analysis
`sql/bank_customer_analysis.sql` contains the `customers` table schema and **15** analytical SQL queries organized into five sections:
1. **Database & Table Schema Setup**
2. **Portfolio Overview & KPIs** (total customers, total/average balance, average age & credit score, zero-balance count, overall churn rate)
3. **Demographic & Geographic Distribution** (country, gender, and age-group breakdowns)
4. **Account Balance & Credit Score Analysis** (top balances, active high-balance customers, `RANK()` window function, above-average balance subquery, credit score `< 600`)
5. **Product Usage & Engagement Segmentation** (product count churn analysis, active vs. inactive comparison)

All 15 `SELECT` queries were verified against the 10,000-row dataset in SQLite with zero errors.

---

## 8. Power BI Dashboard Overview
The existing Power BI file (`powerbi/Bank_Customer_Analysis.pbix`) uses the PBIR report format and currently contains **two** completed report pages:
1. **`bank_customer_analysis`** (13 visual containers)
2. **`account balance analysis`** (7 visual containers)

> **Note on Sharing & Publication:** The Power BI dashboard has **not** been published to Power BI Service. Because the underlying dataset contains customer-level identifiers (`customer_id`) and financial attributes (`balance`, `estimated_salary`), **Publish to Web** must **not** be used. If online sharing is required, publish to a private Power BI Workspace and share via a Power BI App or workspace permissions with authorized users only.

---

## 9. Key Business Insights
- **Overall Churn Rate:** **20.37%** (2,037 churned vs. 7,963 retained out of 10,000 customers).
- **Portfolio Deposits:** Total balance of **$764,858,892.88**, average balance of **$76,485.89**, and maximum balance of **$250,898.09**. Notably, **3,617 customers (36.17%)** hold a **$0.00** balance.
- **Geographic Risk (Germany):** Germany exhibits a **32.44%** churn rate—roughly double that of France (**16.15%**) and Spain (**16.67%**) — despite holding the highest average balance (**$119,730.12** vs. France **$62,092.64** and Spain **$61,818.15**).
- **Engagement Impact:** Inactive members churn at **26.85%**, nearly double the **14.27%** churn rate of active members.
- **Product Holdings:** Customers with **2 products** have the lowest churn (**7.58%**). Single-product customers churn at **27.71%**, 3-product customers at **82.71%**, and all **60** customers with **4 products** churned (**100.00%**).
- **Gender:** Female customers show a higher churn rate (**25.07%**) than Male customers (**16.46%**).

---

## 10. Limitations
- **Schema Scope:** The dataset does not include `city`, `loan_status`, `account_count`, or transaction-level timestamps; therefore, city-level, loan-level, and time-series analyses are not performed.
- **Static Snapshot:** The dataset represents a single point-in-time snapshot rather than longitudinal monthly cohorts.
- **Power BI Coverage:** The existing `.pbix` file contains 2 pages (`bank_customer_analysis` and `account balance analysis`), whereas the Streamlit web application provides all 4 interactive pages (`Customer Dashboard`, `Account Balance Analysis`, `Customer Segmentation`, `Customer Demographics`).

---

## 11. Conclusion
By combining OOP-based Python analytics, verified SQL queries, and a privacy-safe interactive Streamlit dashboard, this project surfaces actionable retention priorities: focusing retention campaigns on **Germany**, re-engaging **inactive members**, encouraging **2-product adoption**, and investigating friction among **3- and 4-product holders**.
