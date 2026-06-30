# 🏦 Bank Transactions Analysis (MySQL)

> **Database design, complex SQL queries, and analysis on a simulated bank transaction system**
> **MySQL | Joins | CTEs | Window Functions | Subqueries | Python | Matplotlib**

---

## 🔍 Problem Statement

Banks generate massive volumes of transaction data daily. Without proper analysis, it's difficult to identify top customers, detect suspicious transactions, track branch performance, and understand monthly cash flow trends.

This project designs a **relational database** for a bank's branches, customers, accounts, and transactions, then writes **advanced SQL queries** to extract real business insights.

---

## 🎯 Objectives

| # | Question |
|---|---|
| Q1 | Which branch handles the highest transaction volume? |
| Q2 | Who are the top 10 customers by transaction volume? |
| Q3 | How do transactions trend month over month? |
| Q4 | What is the running balance of an account over time? |
| Q5 | Which customers have been inactive for 6+ months? |
| Q6 | How do branches rank by total deposits? |
| Q7 | What is the account type distribution (Savings vs Current)? |
| Q8 | What is the month-over-month growth rate? |
| Q9 | Which transactions look suspicious (unusually high value)? |
| Q10 | Which customers are most active over time? |

---

## 📁 Project Structure
```
bank_transactions_sql/
├── SQL/
│   ├── 01_schema.sql      ← Database & table creation
│   ├── 02_data.sql        ← Generated sample data (6000+ rows)
│   └── 03_queries.sql     ← 10 business analysis queries
├── Python/
│   ├── generate_data.py   ← Creates realistic sample data
│   └── run_analysis.py    ← Runs queries + builds charts
├── Images/                ← Chart outputs
└── README.md
```

---

## 🗂️ Database Schema

| Table | Description | Rows |
|---|---|---|
| `branches` | Bank branch details | 8 |
| `customers` | Customer information | 300 |
| `accounts` | Customer accounts (Savings/Current) | 350 |
| `transactions` | Deposit/Withdrawal/Transfer records | 6,000 |

**Relationships:**
```
customers (1) ──< (many) accounts (1) ──< (many) transactions
branches  (1) ──< (many) accounts
```

---

## 🛠️ Tools & Technologies
- **MySQL (MariaDB via XAMPP)** — Database engine
- **SQL** — Joins, Subqueries, CTEs, Window Functions, Indexing
- **Python** — Data generation & query execution
- **Pandas** — Result handling
- **Matplotlib / Seaborn** — Visualizations

---

## 💻 SQL Techniques Used

| Technique | Used In |
|---|---|
| Multi-table JOINs | Q1, Q2, Q9 |
| Subqueries | Q2, Q5, Q9 |
| CTEs (WITH clause) | Q3, Q8, Q10 |
| Window Functions (`SUM() OVER`, `RANK()`, `LAG()`) | Q4, Q6, Q8 |
| Aggregations (`GROUP BY`, `COUNT`, `SUM`, `AVG`) | Q1, Q3, Q7 |
| Indexing | `idx_txn_account`, `idx_txn_date` |

---

## 📊 Visualizations

### 1. Branch-wise Transaction Volume
![Branch Volume](Images/01_branch_volume.png)

### 2. Top 10 Customers
![Top Customers](Images/02_top_customers.png)

### 3. Monthly Transaction Trend
![Monthly Trend](Images/03_monthly_trend.png)

### 4. Account Type Distribution
![Account Types](Images/04_account_types.png)

### 5. Transaction Type Correlation
![Heatmap](Images/05_heatmap.png)

---

## 💡 Key Insights

1. **Navrangpura Branch (Ahmedabad)** leads with ₹25.6M in total transaction volume
2. **Andheri Branch (Mumbai)** has the lowest volume — may need more customer acquisition
3. **Top customer** transacted over ₹3.1M — useful for relationship manager prioritization
4. **Savings accounts (189)** outnumber Current accounts (161), but average balances are similar (~₹2.5L)
5. **4 high-value transactions** flagged as 2x above average — candidates for fraud review
6. Deposits consistently exceed withdrawals and transfers across most months

---

## ✅ Conclusion

This project demonstrates how raw transactional data can be transformed into actionable business intelligence using pure SQL — branch performance ranking, customer segmentation, trend analysis, and anomaly detection — all without needing external BI tools.

---

## 📌 Recommendations

1. Investigate low-performing branches (e.g., Andheri) for growth opportunities
2. Set up automated alerts for transactions 2x above average (fraud detection)
3. Run re-engagement campaigns for customers inactive 6+ months
4. Reward top 10 customers with loyalty programs

---

## 🔮 Future Improvements

- Connect to a live MySQL Workbench dashboard
- Add stored procedures & triggers for automated fraud flags
- Build a Power BI dashboard on top of this schema
- Add loan and credit card transaction tables

---

**Author:** Basavaraj Biradar
**LinkedIn:** [linkedin.com/in/basavaraj-biradar-35781522b](https://linkedin.com/in/basavaraj-biradar-35781522b)
