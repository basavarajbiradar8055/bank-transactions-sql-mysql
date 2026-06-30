import mysql.connector
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings("ignore")

conn = mysql.connector.connect(host="localhost", user="root", database="bank_transactions")

print("=" * 60)
print("  BANK TRANSACTIONS ANALYSIS (MySQL + Python)")
print("=" * 60)

# ── Q1: Branch-wise transaction volume ───────────────────────────────────────
q1 = """
SELECT b.branch_name, b.city,
       COUNT(t.transaction_id) AS total_transactions,
       ROUND(SUM(t.amount), 2) AS total_volume
FROM branches b
JOIN accounts a ON a.branch_id = b.branch_id
JOIN transactions t ON t.account_id = a.account_id
GROUP BY b.branch_id, b.branch_name, b.city
ORDER BY total_volume DESC;
"""
df1 = pd.read_sql(q1, conn)
print("\nQ1: Branch-wise Transaction Volume")
print(df1.to_string(index=False))

plt.figure(figsize=(11, 5))
plt.bar(df1["branch_name"], df1["total_volume"] / 1e6, color="steelblue")
plt.title("Total Transaction Volume by Branch (in Millions Rs)")
plt.xlabel("Branch")
plt.ylabel("Volume (Millions Rs)")
plt.xticks(rotation=20)
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("../Images/01_branch_volume.png", dpi=150)
plt.close()
print("Saved: 01_branch_volume.png")

# ── Q2: Top 10 customers ─────────────────────────────────────────────────────
q2 = """
SELECT c.full_name, c.city, SUM(t.amount) AS total_volume
FROM customers c
JOIN accounts a ON a.customer_id = c.customer_id
JOIN transactions t ON t.account_id = a.account_id
GROUP BY c.customer_id, c.full_name, c.city
ORDER BY total_volume DESC
LIMIT 10;
"""
df2 = pd.read_sql(q2, conn)
print("\nQ2: Top 10 Customers by Transaction Volume")
print(df2.to_string(index=False))

plt.figure(figsize=(10, 5))
plt.barh(df2["full_name"][::-1], df2["total_volume"][::-1] / 1e6, color="green")
plt.title("Top 10 Customers by Transaction Volume (Millions Rs)")
plt.xlabel("Volume (Millions Rs)")
plt.tight_layout()
plt.savefig("../Images/02_top_customers.png", dpi=150)
plt.close()
print("Saved: 02_top_customers.png")

# ── Q3: Monthly transaction trend ────────────────────────────────────────────
q3 = """
SELECT DATE_FORMAT(transaction_date, '%Y-%m') AS month,
       transaction_type, SUM(amount) AS total_amount
FROM transactions
GROUP BY month, transaction_type
ORDER BY month;
"""
df3 = pd.read_sql(q3, conn)
pivot3 = df3.pivot(index="month", columns="transaction_type", values="total_amount")

plt.figure(figsize=(13, 5))
for col in pivot3.columns:
    plt.plot(pivot3.index, pivot3[col] / 1e6, marker="o", linewidth=1.5, label=col)
plt.title("Monthly Transaction Trend by Type")
plt.xlabel("Month")
plt.ylabel("Amount (Millions Rs)")
plt.xticks(rotation=45)
plt.legend()
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("../Images/03_monthly_trend.png", dpi=150)
plt.close()
print("\nSaved: 03_monthly_trend.png")

# ── Q6: Branch ranking by deposits ───────────────────────────────────────────
q6 = """
SELECT branch_name, total_deposits,
       RANK() OVER (ORDER BY total_deposits DESC) AS branch_rank
FROM (
    SELECT b.branch_name, SUM(t.amount) AS total_deposits
    FROM branches b
    JOIN accounts a ON a.branch_id = b.branch_id
    JOIN transactions t ON t.account_id = a.account_id
    WHERE t.transaction_type = 'Deposit'
    GROUP BY b.branch_id, b.branch_name
) branch_totals;
"""
df6 = pd.read_sql(q6, conn)
print("\nQ6: Branch Ranking by Deposits")
print(df6.to_string(index=False))

# ── Q7: Account type distribution ────────────────────────────────────────────
q7 = """
SELECT account_type, COUNT(*) AS total_accounts,
       ROUND(AVG(balance),2) AS avg_balance
FROM accounts
GROUP BY account_type;
"""
df7 = pd.read_sql(q7, conn)
print("\nQ7: Account Type Distribution")
print(df7.to_string(index=False))

plt.figure(figsize=(7, 7))
plt.pie(df7["total_accounts"], labels=df7["account_type"], autopct="%1.1f%%",
        colors=["#3498db", "#e67e22"], startangle=140)
plt.title("Account Type Distribution")
plt.tight_layout()
plt.savefig("../Images/04_account_types.png", dpi=150)
plt.close()
print("Saved: 04_account_types.png")

# ── Q9: High-value transactions ──────────────────────────────────────────────
q9 = """
SELECT t.transaction_id, c.full_name, t.transaction_type, t.amount, t.transaction_date
FROM transactions t
JOIN accounts a ON a.account_id = t.account_id
JOIN customers c ON c.customer_id = a.customer_id
WHERE t.amount > (SELECT AVG(amount) * 2 FROM transactions)
ORDER BY t.amount DESC
LIMIT 20;
"""
df9 = pd.read_sql(q9, conn)
print(f"\nQ9: High-Value Transactions (>2x avg) - {len(df9)} found")
print(df9.head(10).to_string(index=False))

# ── Correlation-style heatmap: monthly type totals ───────────────────────────
plt.figure(figsize=(8, 5))
sns.heatmap(pivot3.corr(), annot=True, fmt=".2f", cmap="coolwarm")
plt.title("Correlation Between Transaction Types")
plt.tight_layout()
plt.savefig("../Images/05_heatmap.png", dpi=150)
plt.close()
print("\nSaved: 05_heatmap.png")

print("\n" + "=" * 60)
print("  ALL QUERIES EXECUTED & CHARTS SAVED")
print("=" * 60)

conn.close()
