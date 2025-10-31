
-- Create the database for the Microfinance Credit Risk Assessment Platform.
-- ==============================================

CREATE DATABASE IF NOT EXISTS MicrofinanceDB;
USE MicrofinanceDB;

SET SQL_MODE = 'NO_AUTO_VALUE_ON_ZERO'; 
DROP TABLE IF EXISTS FIELD_VISITS;
DROP TABLE IF EXISTS TELECOM_DATA;
DROP TABLE IF EXISTS TRANSACTIONS;
DROP TABLE IF EXISTS LOANS;
DROP TABLE IF EXISTS BORROWERS;
DROP TABLE IF EXISTS GEOLOCATION;

-- 2. DDL (DATA DEFINITION LANGUAGE) - CREATE TABLES
-- -----------------------------------------------------------------------------------------

CREATE TABLE GEOLOCATION (
    district VARCHAR(100) NOT NULL,
    rural_urban_flag VARCHAR(50) NOT NULL,
    avg_income_district DECIMAL(10, 2) NOT NULL,
    rainfall_mm INT NOT NULL,
    PRIMARY KEY (district)
);

CREATE TABLE BORROWERS (
    borrower_id INT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    age INT,
    gender VARCHAR(10),
    income DECIMAL(10, 2),
    education VARCHAR(50),
    location VARCHAR(100)
);

CREATE TABLE LOANS (
    loan_id INT PRIMARY KEY,
    borrower_id INT NOT NULL,
    loan_amount DECIMAL(10, 2) NOT NULL,
    tenure_months INT NOT NULL,
    interest_rate DECIMAL(5, 2) NOT NULL,
    status VARCHAR(50),
    default_label BOOLEAN, -- 1 for default, 0 for paid
    FOREIGN KEY (borrower_id) REFERENCES BORROWERS(borrower_id)
);

CREATE TABLE TRANSACTIONS (
    txn_id INT PRIMARY KEY AUTO_INCREMENT, -- Using AUTO_INCREMENT since original data doesn't provide unique txn_id
    borrower_id INT NOT NULL,
    txn_date DATE NOT NULL,
    amount DECIMAL(10, 2) NOT NULL,
    txn_type VARCHAR(10) NOT NULL, -- 'credit' or 'debit'
    channel VARCHAR(50),
    FOREIGN KEY (borrower_id) REFERENCES BORROWERS(borrower_id)
);

CREATE TABLE TELECOM_DATA (
    borrower_id INT PRIMARY KEY,
    sim_count INT,
    topup_freq INT,
    data_usage_mb INT,
    device_changes INT,
    FOREIGN KEY (borrower_id) REFERENCES BORROWERS(borrower_id)
);

CREATE TABLE FIELD_VISITS (
    visit_id INT PRIMARY KEY AUTO_INCREMENT,
    borrower_id INT NOT NULL,
    visit_date DATE NOT NULL,
    business_health_score DECIMAL(3, 2),
    income_change DECIMAL(3, 2),
    FOREIGN KEY (borrower_id) REFERENCES BORROWERS(borrower_id)
);


-- -----------------------------------------------------------------------------------------
-- 3. DML (DATA MANIPULATION LANGUAGE) - INSERT 80 ROWS FOR BORROWERS
-- -----------------------------------------------------------------------------------------

-- Inserting 50 initial rows into BORROWERS
INSERT INTO BORROWERS (borrower_id, name, age, gender, income, education, location) VALUES
(1, 'Aryan Maharaj', 22, 'Female', 22592.00, 'Secondary', 'Rajahmundry'),
(2, 'Harsh Chahal', 29, 'Male', 37256.00, 'Primary', 'Patna'),
(3, 'Girik Kamdar', 23, 'Male', 63302.00, 'Primary', 'Dibrugarh'),
(4, 'Rushil Saini', 35, 'Male', 36657.00, 'Secondary', 'Sultan Pur Majra'),
(5, 'Abeer Dutta', 47, 'Male', 79426.00, 'Post-Graduate', 'Mau'),
(6, 'Nachiket Kale', 21, 'Male', 44463.00, 'Post-Graduate', 'Kota'),
(7, 'Lajita Chatterjee', 38, 'Male', 52597.00, 'Secondary', 'Hapur'),
(8, 'Caleb Sharaf', 27, 'Male', 52118.00, 'Post-Graduate', 'Burhanpur'),
(9, 'Chaaya Pathak', 43, 'Female', 20676.00, 'Graduate', 'Coimbatore'),
(10, 'Vedant Mann', 50, 'Male', 13695.00, 'Post-Graduate', 'Muzaffarpur'),
(11, 'Lajita Mall', 56, 'Female', 18328.00, 'Graduate', 'Bharatpur'),
(12, 'Kamala Pant', 25, 'Male', 33203.00, 'Secondary', 'Shimoga'),
(13, 'Onveer Walla', 26, 'Male', 45930.00, 'Primary', 'Ujjain'),
(14, 'Ladli Madan', 38, 'Female', 57823.00, 'Graduate', 'Anantapur'),
(15, 'Veer Balay', 44, 'Female', 29319.00, 'Secondary', 'Rewa'),
(16, 'Dominic Puran', 31, 'Male', 60105.00, 'Primary', 'Aligarh'),
(17, 'Ishan Patel', 24, 'Female', 41250.00, 'Graduate', 'Bhavnagar'),
(18, 'Kaira Singh', 55, 'Male', 15900.00, 'Post-Graduate', 'Bikaner'),
(19, 'Zoya Sharma', 28, 'Female', 68900.00, 'Secondary', 'Chennai'),
(20, 'Ravi Kumar', 40, 'Male', 32450.00, 'Primary', 'Jaipur'),
(21, 'Priya Das', 22, 'Female', 55100.00, 'Graduate', 'Kolkata'),
(22, 'Amit Shah', 49, 'Male', 12300.00, 'Post-Graduate', 'Pune'),
(23, 'Sana Khan', 33, 'Female', 47800.00, 'Secondary', 'Mumbai'),
(24, 'Vikas Reddy', 26, 'Male', 71200.00, 'Primary', 'Hyderabad'),
(25, 'Neha Jain', 39, 'Female', 25600.00, 'Graduate', 'Bangalore'),
(26, 'Mohan Lal', 52, 'Male', 10500.00, 'Post-Graduate', 'Lucknow'),
(27, 'Tanisha Verma', 20, 'Female', 66700.00, 'Secondary', 'Indore'),
(28, 'Kiran Yadav', 41, 'Male', 21900.00, 'Primary', 'Surat'),
(29, 'Deepika Nair', 36, 'Female', 49900.00, 'Graduate', 'Ahmedabad'),
(30, 'Arjun Menon', 29, 'Male', 38800.00, 'Post-Graduate', 'Nagpur'),
(31, 'Bhavna Joshi', 25, 'Female', 59000.00, 'Secondary', 'Mysore'),
(32, 'Eklavya Raut', 46, 'Male', 17400.00, 'Primary', 'Varanasi'),
(33, 'Gayatri Hegde', 30, 'Female', 53200.00, 'Graduate', 'Bhopal'),
(34, 'Himanshu Sood', 51, 'Male', 11900.00, 'Post-Graduate', 'Coimbatore'),
(35, 'Ishita Garg', 24, 'Female', 68500.00, 'Secondary', 'Patna'),
(36, 'Jatin Tuli', 45, 'Male', 28000.00, 'Primary', 'Kanpur'),
(37, 'Kavita Singh', 37, 'Female', 43500.00, 'Graduate', 'Visakhapatnam'),
(38, 'Lalit Saxena', 23, 'Male', 75000.00, 'Post-Graduate', 'Ranchi'),
(39, 'Mona Bedi', 48, 'Female', 16000.00, 'Secondary', 'Guwahati'),
(40, 'Nitin Pal', 32, 'Male', 58700.00, 'Primary', 'Noida'),
(41, 'Ojaswi Devi', 27, 'Female', 31900.00, 'Graduate', 'Gurgaon'),
(42, 'Pranav Sen', 53, 'Male', 10000.00, 'Post-Graduate', 'Bhubaneswar'),
(43, 'Riya Das', 34, 'Female', 46000.00, 'Secondary', 'Agra'),
(44, 'Samir Roy', 21, 'Male', 69800.00, 'Primary', 'Nashik'),
(45, 'Tina Bhatia', 42, 'Female', 23400.00, 'Graduate', 'Faridabad'),
(46, 'Uday Shinde', 30, 'Male', 51200.00, 'Post-Graduate', 'Rajkot'),
(47, 'Vani Iyer', 28, 'Female', 35500.00, 'Secondary', 'Jamshedpur'),
(48, 'Waman Patil', 50, 'Male', 15000.00, 'Primary', 'Bhiwandi'),
(49, 'Xenia Khera', 33, 'Female', 48900.00, 'Graduate', 'Dhanbad'),
(50, 'Yash Gupta', 25, 'Male', 72000.00, 'Post-Graduate', 'Allahabad');
select * from BORROWERS;

-- Inserting 30 new rows for BORROWERS (Total 80 rows)
INSERT INTO BORROWERS (borrower_id, name, age, gender, income, education, location) VALUES
(51, 'Jafar Ali', 35, 'Male', 45000.00, 'Post-Graduate', 'Rajahmundry'),
(52, 'Neha Verma', 28, 'Female', 61200.00, 'Primary', 'Patna'),
(53, 'Omar Syed', 42, 'Male', 19800.00, 'Secondary', 'Dibrugarh'),
(54, 'Lokesh Taneja', 31, 'Male', 78500.00, 'Graduate', 'Sultan Pur Majra'),
(55, 'Minu Roy', 55, 'Female', 12500.00, 'Primary', 'Mau'),
(56, 'Rohan Kher', 23, 'Male', 50100.00, 'Secondary', 'Kota'),
(57, 'Sunita Bala', 40, 'Female', 27500.00, 'Post-Graduate', 'Hapur'),
(58, 'Tarun Das', 29, 'Male', 66000.00, 'Graduate', 'Burhanpur'),
(59, 'Uma Pillai', 45, 'Female', 15500.00, 'Primary', 'Coimbatore'),
(60, 'Varun Sood', 36, 'Male', 82100.00, 'Secondary', 'Muzaffarpur'),
(61, 'Yashika Singh', 22, 'Female', 39000.00, 'Post-Graduate', 'Bharatpur'),
(62, 'Zaid Malik', 49, 'Male', 11000.00, 'Primary', 'Shimoga'),
(63, 'Anita Desai', 30, 'Female', 54500.00, 'Graduate', 'Ujjain'),
(64, 'Bimal Pal', 37, 'Male', 20500.00, 'Secondary', 'Anantapur'),
(65, 'Chitra Rao', 58, 'Female', 9500.00, 'Post-Graduate', 'Rewa'),
(66, 'Deepak Sharma', 26, 'Male', 70000.00, 'Primary', 'Aligarh'),
(67, 'Esha Dubey', 41, 'Female', 33000.00, 'Secondary', 'Bhavnagar'),
(68, 'Farhan Qureshi', 34, 'Male', 56500.00, 'Graduate', 'Bikaner'),
(69, 'Geetika Iyer', 27, 'Female', 14500.00, 'Post-Graduate', 'Chennai'),
(70, 'Hitesh Jain', 52, 'Male', 8000.00, 'Primary', 'Jaipur'),
(71, 'Ishan Puri', 24, 'Male', 44000.00, 'Secondary', 'Kolkata'),
(72, 'Jaya Menon', 39, 'Female', 26000.00, 'Graduate', 'Pune'),
(73, 'Kartik Nair', 46, 'Male', 65000.00, 'Post-Graduate', 'Mumbai'),
(74, 'Leena Patel', 32, 'Female', 18500.00, 'Primary', 'Hyderabad'),
(75, 'Manish Gupta', 54, 'Male', 49000.00, 'Secondary', 'Bangalore'),
(76, 'Nandini Das', 20, 'Female', 72500.00, 'Graduate', 'Lucknow'),
(77, 'Pawan Soni', 38, 'Male', 11500.00, 'Post-Graduate', 'Indore'),
(78, 'Reema Shah', 43, 'Female', 60000.00, 'Primary', 'Surat'),
(79, 'Sagar Verma', 25, 'Male', 25000.00, 'Secondary', 'Ahmedabad'),
(80, 'Trupti Kulkarni', 50, 'Female', 40000.00, 'Graduate', 'Nagpur');


-- Inserting sample data for other tables (10 rows for GEOLOCATION, 35 for LOANS, etc.)

-- GEOLOCATION (Total 10 rows)
INSERT INTO GEOLOCATION (district, rural_urban_flag, avg_income_district, rainfall_mm) VALUES
('Rajahmundry', 'Urban', 17885.00, 668),
('Patna', 'Rural', 58975.00, 787),
('Dibrugarh', 'Urban', 51038.00, 1302),
('Sultan Pur Majra', 'Rural', 38247.00, 1677),
('Mau', 'Urban', 48234.00, 1218),
('Kota', 'Urban', 55100.00, 850),
('Hapur', 'Rural', 32500.00, 980),
('Burhanpur', 'Urban', 48003.00, 1059),
('Muzaffarpur', 'Rural', 21000.00, 1150),
('Rewa', 'Rural', 55867.00, 1818);
select * from GEOLOCATION;

-- LOANS (Total 35 rows)
INSERT INTO LOANS (loan_id, borrower_id, loan_amount, tenure_months, interest_rate, status, default_label) VALUES
(101, 1, 60598.28, 24, 11.05, 'Active', TRUE),
(102, 2, 82494.71, 24, 10.62, 'Active', FALSE),
(103, 3, 75268.93, 18, 12.16, 'Active', FALSE),
(104, 4, 172705.26, 12, 17.25, 'Closed', TRUE),
(105, 5, 277764.26, 6, 8.47, 'Active', FALSE),
-- New 30 loans for borrowers 51-80
(106, 51, 150000.00, 36, 13.00, 'Active', FALSE),
(107, 52, 90000.00, 12, 10.50, 'Active', TRUE),
(108, 53, 21000.00, 24, 15.75, 'Closed', FALSE),
(109, 54, 320000.00, 6, 9.10, 'Closed', FALSE),
(110, 55, 50000.00, 18, 18.00, 'Active', TRUE),
(111, 56, 180000.00, 36, 11.20, 'Active', FALSE),
(112, 57, 75000.00, 24, 14.00, 'Active', FALSE),
(113, 58, 250000.00, 12, 9.50, 'Closed', TRUE),
(114, 59, 40000.00, 18, 16.50, 'Active', FALSE),
(115, 60, 350000.00, 6, 8.00, 'Closed', FALSE),
(116, 61, 110000.00, 24, 12.50, 'Active', TRUE),
(117, 62, 20000.00, 36, 17.00, 'Active', FALSE),
(118, 63, 140000.00, 12, 11.50, 'Closed', FALSE),
(119, 64, 60000.00, 18, 15.00, 'Active', TRUE),
(120, 65, 30000.00, 24, 19.00, 'Active', TRUE),
(121, 66, 280000.00, 6, 10.00, 'Closed', FALSE),
(122, 67, 95000.00, 36, 14.50, 'Active', FALSE),
(123, 68, 160000.00, 12, 10.80, 'Active', FALSE),
(124, 69, 45000.00, 24, 17.50, 'Closed', TRUE),
(125, 70, 15000.00, 36, 18.50, 'Active', TRUE),
(126, 71, 130000.00, 18, 12.00, 'Active', FALSE),
(127, 72, 70000.00, 12, 14.25, 'Closed', FALSE),
(128, 73, 220000.00, 6, 9.80, 'Active', FALSE),
(129, 74, 38000.00, 24, 16.00, 'Active', TRUE),
(130, 75, 190000.00, 18, 11.80, 'Closed', FALSE),
(131, 76, 100000.00, 36, 13.50, 'Active', TRUE),
(132, 77, 30000.00, 12, 17.75, 'Active', FALSE),
(133, 78, 170000.00, 24, 10.25, 'Closed', FALSE),
(134, 79, 55000.00, 18, 15.50, 'Active', TRUE),
(135, 80, 120000.00, 6, 11.00, 'Closed', FALSE);
select * from LOANS;

-- TRANSACTIONS (Total 35 rows)
INSERT INTO TRANSACTIONS (borrower_id, txn_date, amount, txn_type, channel) VALUES
(1, '2024-11-22', 4041.08, 'credit', 'UPI'),
(2, '2023-11-13', 2943.86, 'credit', 'UPI'),
(1, '2025-09-20', 6004.00, 'debit', 'UPI'),
(3, '2025-01-04', 1586.27, 'debit', 'Bank Transfer'),
(4, '2024-02-08', 4464.32, 'debit', 'Wallet'),
-- New 30 transactions for borrowers 51-65 (2 transactions each, plus extra 4 to reach 30)
(51, '2025-01-10', 5200.50, 'credit', 'UPI'),
(51, '2025-01-15', 1200.00, 'debit', 'Bank Transfer'),
(52, '2024-11-20', 3100.80, 'credit', 'Cash'),
(52, '2024-12-01', 450.25, 'debit', 'Wallet'),
(53, '2025-05-15', 8000.00, 'credit', 'UPI'),
(53, '2025-05-20', 2500.00, 'debit', 'UPI'),
(54, '2024-12-25', 15000.00, 'credit', 'Bank Transfer'),
(54, '2025-01-05', 7500.00, 'debit', 'Cash'),
(55, '2025-08-10', 150.99, 'credit', 'Wallet'),
(55, '2025-08-15', 50.00, 'debit', 'UPI'),
(56, '2025-02-25', 6000.00, 'credit', 'UPI'),
(56, '2025-03-01', 3000.00, 'debit', 'Bank Transfer'),
(57, '2024-10-10', 2000.00, 'credit', 'UPI'),
(57, '2024-10-15', 1000.00, 'debit', 'Wallet'),
(58, '2025-06-20', 12000.00, 'credit', 'Bank Transfer'),
(58, '2025-06-25', 6000.00, 'debit', 'UPI'),
(59, '2024-12-05', 500.00, 'credit', 'Cash'),
(59, '2024-12-10', 150.00, 'debit', 'Wallet'),
(60, '2025-03-18', 9000.00, 'credit', 'UPI'),
(60, '2025-03-23', 4500.00, 'debit', 'UPI'),
(61, '2024-12-13', 1800.00, 'credit', 'Bank Transfer'),
(61, '2024-12-18', 900.00, 'debit', 'Cash'),
(62, '2025-08-01', 200.00, 'credit', 'Wallet'),
(62, '2025-08-06', 100.00, 'debit', 'UPI'),
(63, '2025-01-24', 4500.00, 'credit', 'UPI'),
(63, '2025-01-29', 2250.00, 'debit', 'Bank Transfer'),
(64, '2024-11-19', 1500.00, 'credit', 'Cash'),
(64, '2024-11-24', 750.00, 'debit', 'Wallet'),
(65, '2025-05-02', 18000.00, 'credit', 'UPI'),
(65, '2025-05-07', 9000.00, 'debit', 'Bank Transfer');
select * from TRANSACTIONS;

-- TELECOM_DATA (Total 35 rows)
INSERT INTO TELECOM_DATA (borrower_id, sim_count, topup_freq, data_usage_mb, device_changes) VALUES
(1, 1, 14, 1099, 5),
(2, 3, 12, 2036, 3),
(3, 1, 24, 466, 2),
(4, 3, 7, 361, 0),
(5, 1, 20, 3852, 1),
-- New 30 telecom records for borrowers 51-80
(51, 2, 25, 1500, 2),
(52, 1, 30, 3500, 1),
(53, 3, 15, 800, 3),
(54, 1, 40, 4100, 0),
(55, 2, 10, 500, 4),
(56, 1, 35, 2800, 1),
(57, 3, 20, 1200, 3),
(58, 2, 45, 4900, 0),
(59, 1, 18, 900, 5),
(60, 3, 28, 3200, 2),
(61, 2, 12, 1800, 1),
(62, 1, 33, 400, 4),
(63, 3, 22, 2500, 0),
(64, 2, 17, 1100, 3),
(65, 1, 42, 5000, 1),
(66, 3, 11, 950, 4),
(67, 2, 29, 3800, 0),
(68, 1, 21, 150, 5),
(69, 3, 37, 4200, 2),
(70, 2, 16, 600, 1),
(71, 1, 26, 2900, 3),
(72, 3, 19, 1000, 0),
(73, 2, 34, 4500, 4),
(74, 1, 13, 700, 1),
(75, 3, 41, 3000, 2),
(76, 2, 23, 1400, 0),
(77, 1, 32, 4800, 3),
(78, 3, 17, 900, 1),
(79, 2, 28, 3600, 4),
(80, 1, 39, 1100, 2);
select * from TELECOM_DATA;

-- FIELD_VISITS (Total 35 rows)
INSERT INTO FIELD_VISITS (borrower_id, visit_date, business_health_score, income_change) VALUES
(1, '2024-10-30', 0.80, 0.17),
(2, '2024-12-17', 0.12, -0.43),
(3, '2025-03-23', 0.81, -0.44),
(4, '2025-07-31', 0.94, 0.15),
(5, '2025-05-25', 0.19, -0.40),
-- New 30 field visit records for borrowers 51-80
(51, '2025-01-01', 0.70, 0.05),
(52, '2024-11-15', 0.35, -0.10),
(53, '2025-05-10', 0.88, 0.12),
(54, '2024-12-20', 0.50, 0.00),
(55, '2025-08-05', 0.10, -0.25),
(56, '2025-02-18', 0.95, 0.30),
(57, '2024-10-01', 0.25, -0.15),
(58, '2025-06-11', 0.65, 0.08),
(59, '2024-11-25', 0.40, -0.05),
(60, '2025-03-08', 0.78, 0.18),
(61, '2024-12-03', 0.32, 0.02),
(62, '2025-07-29', 0.91, 0.25),
(63, '2025-01-14', 0.15, -0.35),
(64, '2024-11-09', 0.55, 0.00),
(65, '2025-04-22', 0.85, 0.10),
(66, '2025-01-28', 0.45, -0.12),
(67, '2025-06-05', 0.72, 0.15),
(68, '2024-12-10', 0.28, -0.08),
(69, '2025-05-19', 0.60, 0.20),
(70, '2025-03-12', 0.98, 0.40),
(71, '2024-11-02', 0.30, -0.20),
(72, '2025-07-16', 0.82, 0.03),
(73, '2025-02-28', 0.11, -0.11),
(74, '2024-12-07', 0.58, 0.00),
(75, '2025-05-01', 0.76, 0.16),
(76, '2025-03-19', 0.20, -0.18),
(77, '2024-11-29', 0.89, 0.22),
(78, '2025-06-25', 0.44, 0.01),
(79, '2025-01-08', 0.73, 0.14),
(80, '2025-04-10', 0.36, -0.09);

-- -----------------------------------------------------------------------------------------
-- 4. ANALYTICAL QUERY: RISK PROFILE AGGREGATION
-- -----------------------------------------------------------------------------------------

-- Objective: Calculate the average loan size, total transaction value (last 1 year),
-- and average health score for each borrower, joining all relevant tables.
-- This simulates a key step in credit risk feature engineering.

SELECT
    B.borrower_id,
    B.name,
    B.education,
    L.loan_amount,
    L.default_label,
    G.rural_urban_flag,
    TD.topup_freq,
    AVG(CASE WHEN T.txn_type = 'credit' THEN T.amount ELSE 0 END) AS avg_credit_txn_amount,
    MAX(FV.business_health_score) AS latest_health_score,
    (SELECT COUNT(*) FROM TRANSACTIONS WHERE borrower_id = B.borrower_id) AS total_txn_count_all_time
FROM
    BORROWERS B
JOIN
    LOANS L ON B.borrower_id = L.borrower_id
LEFT JOIN
    TELECOM_DATA TD ON B.borrower_id = TD.borrower_id
LEFT JOIN
    GEOLOCATION G ON B.location = G.district -- Assuming location in BORROWERS maps to district in GEOLOCATION
LEFT JOIN
    TRANSACTIONS T ON B.borrower_id = T.borrower_id
LEFT JOIN
    FIELD_VISITS FV ON B.borrower_id = FV.borrower_id
GROUP BY
    B.borrower_id, B.name, B.education, L.loan_amount, L.default_label, G.rural_urban_flag, TD.topup_freq
ORDER BY
    L.default_label DESC, L.loan_amount DESC
LIMIT 15; -- Increased limit for more results

-- 1. Main Query to join all tables and calculate features
SELECT
    B.borrower_id,
    B.name,
    L.loan_id,
    L.loan_amount,
    
    -- FEATURE 1: Debt-to-Income Ratio (DTI)
    ROUND(L.loan_amount / B.income, 2) AS DTI,
    
    -- FEATURE 2: Telecom Stability Index (Avoiding division by zero via +1)
    TD.sim_count,
    TD.topup_freq,
    TD.device_changes,
    -- Calculation: (sim_count * topup_freq) / (device_changes + 1)
    ROUND((TD.sim_count * TD.topup_freq) / (TD.device_changes + 1), 2) AS Telecom_Stability_Index,
    
    -- FEATURE 3: Transaction Velocity (Total count of transactions)
    COUNT(T.txn_id) AS Total_Txn_Count,

    -- FEATURE 4: Latest Business Health Score (Retrieved using a correlated subquery)
    -- This method safely selects the score corresponding to the most recent visit_date.
    (
        SELECT FV.business_health_score
        FROM FIELD_VISITS FV
        WHERE FV.borrower_id = B.borrower_id
        ORDER BY FV.visit_date DESC
        LIMIT 1
    ) AS Latest_Health_Score

FROM
    BORROWERS B
JOIN
    LOANS L ON B.borrower_id = L.borrower_id
LEFT JOIN
    TELECOM_DATA TD ON B.borrower_id = TD.borrower_id
LEFT JOIN
    TRANSACTIONS T ON B.borrower_id = T.borrower_id

WHERE
    L.status = 'Active' -- Filter for currently active loans

GROUP BY
    B.borrower_id, B.name, L.loan_id, L.loan_amount, B.income, 
    TD.sim_count, TD.topup_freq, TD.device_changes
    -- All non-aggregated columns are included in the GROUP BY clause.

ORDER BY
    L.loan_amount DESC;
    
-- 1. CTE/Derived Table to find the LATEST Score and Date
WITH LatestVisit AS (
    SELECT
        FV1.borrower_id,
        FV1.business_health_score AS Latest_Score,
        FV1.visit_date AS Latest_Date
    FROM FIELD_VISITS FV1
    -- Self-join logic to find the maximum (latest) date for each borrower
    WHERE FV1.visit_date = (
        SELECT MAX(FV2.visit_date)
        FROM FIELD_VISITS FV2
        WHERE FV2.borrower_id = FV1.borrower_id
    )
),

-- 2. CTE/Derived Table to find the EARLIEST Score and Date
EarliestVisit AS (
    SELECT
        FV1.borrower_id,
        FV1.business_health_score AS Earliest_Score,
        FV1.visit_date AS Earliest_Date
    FROM FIELD_VISITS FV1
    -- Self-join logic to find the minimum (earliest) date for each borrower
    WHERE FV1.visit_date = (
        SELECT MIN(FV2.visit_date)
        FROM FIELD_VISITS FV2
        WHERE FV2.borrower_id = FV1.borrower_id
    )
)

-- 3. Main Query to join the latest and earliest scores, and calculate improvement
SELECT
    B.borrower_id,
    B.name,
    LV.Latest_Score,
    EV.Earliest_Score,
    -- Calculate the improvement: Latest - Earliest
    ROUND(LV.Latest_Score - EV.Earliest_Score, 2) AS Score_Improvement

FROM
    BORROWERS B
JOIN
    LatestVisit LV ON B.borrower_id = LV.borrower_id
JOIN
    EarliestVisit EV ON B.borrower_id = EV.borrower_id

WHERE
    -- CRITERIA 1: Must have at least two records (Latest Date != Earliest Date)
    -- This handles the "at least two records" requirement implicitly
    LV.Latest_Date != EV.Earliest_Date
    
    -- CRITERIA 2: Must show a positive score improvement
    AND (LV.Latest_Score - EV.Earliest_Score) > 0

ORDER BY
    Score_Improvement DESC
LIMIT 10;


