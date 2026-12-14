# 🏦 Bank Customer Analysis

An end-to-end retail banking analytics project combining **Object-Oriented Python Analysis**, **SQL Queries**, **Power BI Reporting**, **Static Visualizations**, and an interactive **Streamlit Web Application** across **10,000** bank customers.

---

## Live Deployment
- **Streamlit Community Cloud:** `[Deployment URL Placeholder — Pending Deployment]`

---

## Features
- **Interactive Streamlit Dashboard (`app.py`)** with a deep navy (`#092448`), card navy (`#12345A`), and gold (`#D4AF37`) banking theme:
  1. **Customer Dashboard** — Executive KPIs, country-wise churn, retention split, product churn, and active vs. inactive member analysis.
  2. **Account Balance Analysis** — Deposit distribution, country balance spread, balance-tier breakdown, and zero-balance insights.
  3. **Customer Segmentation** — Engagement vs. churn, product holdings breakdown, and risk & engagement summary.
  4. **Customer Demographics** — Age distribution, gender split & churn, tenure, estimated salary, and age-group churn trends.
- **Privacy-Safe Design:** No individual `customer_id` records or customer-level financial rows are exposed in the web application; all tables and CSV downloads are strictly aggregated.
- **OOP Python Analysis (`notebooks/Bank_Customer_Analysis.ipynb`):** Reusable `BankCustomerAnalysis` class for data cleaning, aggregations, business insights, and chart generation.
- **Structured SQL Queries (`sql/bank_customer_analysis.sql`):** Schema definition and 15 analytical SQL queries covering KPIs, demographics, balances, rankings, and churn segmentation.
- **Project Documentation (`reports/`):** Full Markdown and PDF project reports.

---

## Technology Stack
- **Language:** Python 3
- **Data Analysis:** Pandas, NumPy
- **Visualization:** Plotly, Matplotlib, Seaborn
- **Web Framework:** Streamlit
- **Database / SQL:** MySQL-compatible SQL (verified in SQLite)
- **BI Tool:** Power BI Desktop (`.pbix`)

---

## Folder Structure
```text
Bank_Customer_Analysis/
├── .streamlit/
│   └── config.toml                          # Streamlit navy & gold theme configuration
├── dataset/
│   └── Bank Customer Churn Prediction.csv   # 10,000 rows × 12 columns dataset
├── notebooks/
│   └── Bank_Customer_Analysis.ipynb         # OOP Python analysis & chart generation
├── powerbi/
│   └── Bank_Customer_Analysis.pbix          # Power BI Desktop report
├── reports/
│   ├── Bank_Customer_Analysis_Report.md     # Project documentation (Markdown)
│   └── Bank_Customer_Analysis_Report.pdf    # Project documentation (PDF)
├── sql/
│   └── bank_customer_analysis.sql           # Database schema & 15 analytical queries
├── visualizations/                          # High-resolution PNG charts
├── app.py                                   # Streamlit web application
├── requirements.txt                         # Python dependencies
├── .gitignore
└── README.md
```

---

## Installation & Running Locally

1. **Clone the repository:**
   ```bash
   git clone <your-github-repo-url>
   cd Bank_Customer_Analysis
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Streamlit dashboard:**
   ```bash
   streamlit run app.py
   ```

---

## Key Visualizations
Generated from `notebooks/Bank_Customer_Analysis.ipynb` into `visualizations/`:
- `01_age_distribution.png` — Customer Age Distribution
- `02_gender_distribution.png` — Gender-wise Customer Distribution
- `03_balance_distribution.png` — Account Balance Distribution
- `04_country_distribution.png` — Country-wise Customer Distribution
- `05_active_vs_inactive.png` — Active vs. Inactive Customers
- `06_customer_churn_analysis.png` — Overall & Country-wise Churn Analysis
- `07_balance_by_country_boxplot.png` — Account Balance by Country
- `08_age_vs_balance_churn.png` — Age vs. Account Balance by Churn
- `09_correlation_heatmap.png` — Numerical Feature Correlation Heatmap
- `10_product_usage_analysis.png` — Product Usage & Churn Analysis
- `11_customer_segmentation.png` — Balance Tier Segmentation & Churn

---

## Project Limitations
- The dataset contains **12 columns** (`customer_id`, `credit_score`, `country`, `gender`, `age`, `tenure`, `balance`, `products_number`, `credit_card`, `active_member`, `estimated_salary`, `churn`) and does **not** include city, loan status, explicit account count, or time-series transaction dates.
- The existing Power BI file (`powerbi/Bank_Customer_Analysis.pbix`) contains two report pages (`bank_customer_analysis` and `account balance analysis`) and has not been published online.
- Never use Power BI **Publish to Web** for customer-related data; use private workspace sharing if publishing to Power BI Service.
