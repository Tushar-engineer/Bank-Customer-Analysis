-- ============================================================================
-- BANK CUSTOMER ANALYSIS - SQL QUERIES & SCHEMA
-- Dataset: Bank Customer Churn Prediction.csv (10,000 rows, 12 columns)
-- ============================================================================

-- ----------------------------------------------------------------------------
-- SECTION 1: DATABASE & TABLE SCHEMA SETUP (MySQL)
-- ----------------------------------------------------------------------------
CREATE DATABASE IF NOT EXISTS bank_customer_analysis;
USE bank_customer_analysis;

CREATE TABLE IF NOT EXISTS customers (
    customer_id       BIGINT PRIMARY KEY,
    credit_score      INT NOT NULL,
    country           VARCHAR(50) NOT NULL,
    gender            VARCHAR(20) NOT NULL,
    age               INT NOT NULL,
    tenure            INT NOT NULL,
    balance           DECIMAL(15, 2) NOT NULL,
    products_number   INT NOT NULL,
    credit_card       TINYINT NOT NULL,
    active_member     TINYINT NOT NULL,
    estimated_salary  DECIMAL(15, 2) NOT NULL,
    churn             TINYINT NOT NULL
);

-- ----------------------------------------------------------------------------
-- SECTION 2: PORTFOLIO OVERVIEW & KEY PERFORMANCE INDICATORS
-- ----------------------------------------------------------------------------

-- Q1. What is the total number of customers?
SELECT COUNT(*) AS total_customers
FROM customers;

-- Q2. What is the average and total account balance of all customers?
SELECT
    ROUND(SUM(balance), 2) AS total_balance,
    ROUND(AVG(balance), 2) AS average_balance
FROM customers;

-- Q3. What is the average age and average credit score of bank customers?
SELECT
    ROUND(AVG(age), 2) AS average_age,
    ROUND(AVG(credit_score), 2) AS average_credit_score
FROM customers;

-- Q4. How many customers have zero account balance?
SELECT COUNT(*) AS zero_balance_customers
FROM customers
WHERE balance = 0;

-- Q5. What is the overall customer churn rate?
SELECT
    COUNT(*) AS total_customers,
    SUM(CASE WHEN churn = 1 THEN 1 ELSE 0 END) AS churned_customers,
    ROUND(
        SUM(CASE WHEN churn = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        2
    ) AS churn_rate_percentage
FROM customers;

-- ----------------------------------------------------------------------------
-- SECTION 3: DEMOGRAPHIC & GEOGRAPHIC DISTRIBUTION
-- ----------------------------------------------------------------------------

-- Q6. What is the country-wise distribution, average balance, and churn rate?
SELECT
    country,
    COUNT(*) AS total_customers,
    ROUND(AVG(balance), 2) AS average_balance,
    ROUND(SUM(balance), 2) AS total_balance,
    ROUND(SUM(CASE WHEN churn = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS churn_rate_percentage
FROM customers
GROUP BY country
ORDER BY total_customers DESC;

-- Q7. What is the gender-wise distribution and churn rate of customers?
SELECT
    gender,
    COUNT(*) AS total_customers,
    ROUND(AVG(balance), 2) AS average_balance,
    ROUND(SUM(CASE WHEN churn = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS churn_rate_percentage
FROM customers
GROUP BY gender
ORDER BY total_customers DESC;

-- Q8. What is the customer and churn distribution across age groups?
SELECT
    CASE
        WHEN age < 30 THEN 'Under 30'
        WHEN age BETWEEN 30 AND 44 THEN '30-44'
        WHEN age BETWEEN 45 AND 59 THEN '45-59'
        ELSE '60+'
    END AS age_group,
    COUNT(*) AS total_customers,
    ROUND(AVG(balance), 2) AS average_balance,
    ROUND(SUM(CASE WHEN churn = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS churn_rate_percentage
FROM customers
GROUP BY age_group
ORDER BY total_customers DESC;

-- ----------------------------------------------------------------------------
-- SECTION 4: ACCOUNT BALANCE & CREDIT SCORE ANALYSIS
-- ----------------------------------------------------------------------------

-- Q9. Who are the top 10 customers with the highest account balance?
SELECT customer_id, country, gender, age, balance
FROM customers
ORDER BY balance DESC
LIMIT 10;

-- Q10. Who are the active customers with an account balance above 100,000?
SELECT customer_id, country, gender, age, balance
FROM customers
WHERE active_member = 1
  AND balance > 100000
ORDER BY balance DESC;

-- Q11. What is the balance-based ranking of customers?
SELECT
    customer_id,
    country,
    balance,
    RANK() OVER (ORDER BY balance DESC) AS balance_rank
FROM customers
LIMIT 20;

-- Q12. Which customers have an account balance above the overall average balance?
SELECT customer_id, country, gender, balance
FROM customers
WHERE balance > (
    SELECT AVG(balance)
    FROM customers
)
ORDER BY balance DESC;

-- Q13. Which customers have a credit score below 600?
SELECT customer_id, country, credit_score, balance, churn
FROM customers
WHERE credit_score < 600
ORDER BY credit_score ASC;

-- ----------------------------------------------------------------------------
-- SECTION 5: PRODUCT USAGE & ENGAGEMENT SEGMENTATION
-- ----------------------------------------------------------------------------

-- Q14. How many customers are using each number of bank products and what is their churn rate?
SELECT
    products_number,
    COUNT(*) AS total_customers,
    ROUND(AVG(balance), 2) AS average_balance,
    ROUND(SUM(CASE WHEN churn = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS churn_rate_percentage
FROM customers
GROUP BY products_number
ORDER BY products_number ASC;

-- Q15. How do active vs inactive customers compare in count, balance, and churn?
SELECT
    CASE WHEN active_member = 1 THEN 'Active' ELSE 'Inactive' END AS member_status,
    COUNT(*) AS total_customers,
    ROUND(AVG(balance), 2) AS average_balance,
    ROUND(SUM(CASE WHEN churn = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS churn_rate_percentage
FROM customers
GROUP BY active_member
ORDER BY active_member DESC;
