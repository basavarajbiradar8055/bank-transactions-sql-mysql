-- =============================================================
-- Bank Transactions Analysis - Business Queries
-- =============================================================
USE bank_transactions;

-- ─────────────────────────────────────────────────────────────
-- Q1. Total transaction volume and count per branch (JOIN + GROUP BY)
-- ─────────────────────────────────────────────────────────────
SELECT
    b.branch_name,
    b.city,
    COUNT(t.transaction_id)      AS total_transactions,
    ROUND(SUM(t.amount), 2)      AS total_volume
FROM branches b
JOIN accounts a      ON a.branch_id = b.branch_id
JOIN transactions t  ON t.account_id = a.account_id
GROUP BY b.branch_id, b.branch_name, b.city
ORDER BY total_volume DESC;


-- ─────────────────────────────────────────────────────────────
-- Q2. Top 10 customers by total transaction volume (JOIN + Subquery)
-- ─────────────────────────────────────────────────────────────
SELECT
    c.full_name,
    c.city,
    SUM(t.amount) AS total_volume
FROM customers c
JOIN accounts a     ON a.customer_id = c.customer_id
JOIN transactions t ON t.account_id  = a.account_id
WHERE a.account_id IN (SELECT account_id FROM accounts WHERE status = 'Active')
GROUP BY c.customer_id, c.full_name, c.city
ORDER BY total_volume DESC
LIMIT 10;


-- ─────────────────────────────────────────────────────────────
-- Q3. Monthly transaction trend (CTE + GROUP BY)
-- ─────────────────────────────────────────────────────────────
WITH monthly_txn AS (
    SELECT
        DATE_FORMAT(transaction_date, '%Y-%m') AS month,
        transaction_type,
        SUM(amount) AS total_amount
    FROM transactions
    GROUP BY month, transaction_type
)
SELECT * FROM monthly_txn
ORDER BY month;


-- ─────────────────────────────────────────────────────────────
-- Q4. Running balance per account (Window Function)
-- ─────────────────────────────────────────────────────────────
SELECT
    account_id,
    transaction_date,
    transaction_type,
    amount,
    SUM(CASE WHEN transaction_type = 'Deposit' THEN amount ELSE -amount END)
        OVER (PARTITION BY account_id ORDER BY transaction_date
              ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_balance
FROM transactions
WHERE account_id = 1
ORDER BY transaction_date;


-- ─────────────────────────────────────────────────────────────
-- Q5. Customers with NO transactions in the last 6 months (Subquery)
-- ─────────────────────────────────────────────────────────────
SELECT c.customer_id, c.full_name, c.city
FROM customers c
WHERE c.customer_id NOT IN (
    SELECT a.customer_id
    FROM accounts a
    JOIN transactions t ON t.account_id = a.account_id
    WHERE t.transaction_date >= DATE_SUB('2024-12-31', INTERVAL 6 MONTH)
);


-- ─────────────────────────────────────────────────────────────
-- Q6. Rank branches by total deposits (Window Function - RANK)
-- ─────────────────────────────────────────────────────────────
SELECT
    branch_name,
    total_deposits,
    RANK() OVER (ORDER BY total_deposits DESC) AS branch_rank
FROM (
    SELECT
        b.branch_name,
        SUM(t.amount) AS total_deposits
    FROM branches b
    JOIN accounts a     ON a.branch_id  = b.branch_id
    JOIN transactions t ON t.account_id = a.account_id
    WHERE t.transaction_type = 'Deposit'
    GROUP BY b.branch_id, b.branch_name
) branch_totals;


-- ─────────────────────────────────────────────────────────────
-- Q7. Account type distribution and average balance (GROUP BY)
-- ─────────────────────────────────────────────────────────────
SELECT
    account_type,
    COUNT(*)              AS total_accounts,
    ROUND(AVG(balance),2) AS avg_balance,
    ROUND(SUM(balance),2) AS total_balance
FROM accounts
GROUP BY account_type;


-- ─────────────────────────────────────────────────────────────
-- Q8. Month-over-month transaction growth (Window Function - LAG)
-- ─────────────────────────────────────────────────────────────
WITH monthly_total AS (
    SELECT
        DATE_FORMAT(transaction_date, '%Y-%m') AS month,
        SUM(amount) AS total_amount
    FROM transactions
    GROUP BY month
)
SELECT
    month,
    total_amount,
    LAG(total_amount) OVER (ORDER BY month) AS prev_month_amount,
    ROUND(
        (total_amount - LAG(total_amount) OVER (ORDER BY month))
        / LAG(total_amount) OVER (ORDER BY month) * 100, 2
    ) AS growth_percent
FROM monthly_total
ORDER BY month;


-- ─────────────────────────────────────────────────────────────
-- Q9. High-value / suspicious transactions (above 2x average amount)
-- ─────────────────────────────────────────────────────────────
SELECT
    t.transaction_id,
    c.full_name,
    t.transaction_type,
    t.amount,
    t.transaction_date
FROM transactions t
JOIN accounts a   ON a.account_id  = t.account_id
JOIN customers c  ON c.customer_id = a.customer_id
WHERE t.amount > (SELECT AVG(amount) * 2 FROM transactions)
ORDER BY t.amount DESC
LIMIT 20;


-- ─────────────────────────────────────────────────────────────
-- Q10. Customer activity span - first vs last transaction (CTE)
-- ─────────────────────────────────────────────────────────────
WITH customer_activity AS (
    SELECT
        c.customer_id,
        c.full_name,
        MIN(t.transaction_date) AS first_transaction,
        MAX(t.transaction_date) AS last_transaction,
        COUNT(t.transaction_id) AS total_transactions
    FROM customers c
    JOIN accounts a      ON a.customer_id = c.customer_id
    JOIN transactions t  ON t.account_id  = a.account_id
    GROUP BY c.customer_id, c.full_name
)
SELECT *,
       DATEDIFF(last_transaction, first_transaction) AS active_days
FROM customer_activity
ORDER BY total_transactions DESC
LIMIT 10;
