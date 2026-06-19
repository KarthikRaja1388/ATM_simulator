
-- Table 1: Holds account balances and security details
CREATE TABLE accounts (
    account_number VARCHAR(10) PRIMARY KEY,
    holder_name VARCHAR(100) NOT NULL,
    pin_hash VARCHAR(4) NOT NULL, -- Simplified 4-digit PIN string
    balance NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
    is_locked BOOLEAN NOT NULL DEFAULT FALSE
);

-- Table 2: The Audit Log tracking all network/user activities
CREATE TABLE audit_ledger (
    log_id SERIAL PRIMARY KEY,
    account_number VARCHAR(10) REFERENCES accounts(account_number),
    action_type VARCHAR(50) NOT NULL, -- 'DEPOSIT', 'WITHDRAWAL', 'LOGIN_FAIL', etc.
    amount NUMERIC(12, 2) DEFAULT 0.00,
    status VARCHAR(20) NOT NULL,      -- 'SUCCESS', 'BLOCKED', 'FAILED'
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);