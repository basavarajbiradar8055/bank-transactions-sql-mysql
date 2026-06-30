-- =============================================================
-- Bank Transactions Analysis - Database Schema
-- =============================================================

DROP DATABASE IF EXISTS bank_transactions;
CREATE DATABASE bank_transactions;
USE bank_transactions;

-- ── Branches ─────────────────────────────────────────────────
CREATE TABLE branches (
    branch_id   INT PRIMARY KEY AUTO_INCREMENT,
    branch_name VARCHAR(50) NOT NULL,
    city        VARCHAR(50) NOT NULL,
    state       VARCHAR(50) NOT NULL
);

-- ── Customers ────────────────────────────────────────────────
CREATE TABLE customers (
    customer_id INT PRIMARY KEY AUTO_INCREMENT,
    full_name   VARCHAR(100) NOT NULL,
    gender      VARCHAR(10),
    dob         DATE,
    city        VARCHAR(50),
    state       VARCHAR(50),
    join_date   DATE NOT NULL
);

-- ── Accounts ─────────────────────────────────────────────────
CREATE TABLE accounts (
    account_id      INT PRIMARY KEY AUTO_INCREMENT,
    customer_id     INT NOT NULL,
    branch_id       INT NOT NULL,
    account_type    VARCHAR(20) NOT NULL,   -- Savings / Current
    balance         DECIMAL(12,2) NOT NULL,
    open_date       DATE NOT NULL,
    status          VARCHAR(10) DEFAULT 'Active',
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY (branch_id)   REFERENCES branches(branch_id)
);

-- ── Transactions ─────────────────────────────────────────────
CREATE TABLE transactions (
    transaction_id   INT PRIMARY KEY AUTO_INCREMENT,
    account_id       INT NOT NULL,
    transaction_date DATE NOT NULL,
    transaction_type VARCHAR(20) NOT NULL,  -- Deposit / Withdrawal / Transfer
    amount           DECIMAL(12,2) NOT NULL,
    balance_after     DECIMAL(12,2) NOT NULL,
    FOREIGN KEY (account_id) REFERENCES accounts(account_id)
);

-- ── Indexes for faster queries ───────────────────────────────
CREATE INDEX idx_txn_account ON transactions(account_id);
CREATE INDEX idx_txn_date    ON transactions(transaction_date);
CREATE INDEX idx_acc_customer ON accounts(customer_id);
CREATE INDEX idx_acc_branch   ON accounts(branch_id);
