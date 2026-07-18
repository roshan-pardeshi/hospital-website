-- Create Database
CREATE DATABASE hospital_db;
USE hospital_db;

-- =========================
-- ADMIN TABLE
-- =========================
CREATE TABLE admin (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50),
    password VARCHAR(100)
);

-- Default admin
INSERT INTO admin (username, password)
VALUES ('admin', 'admin123');


-- =========================
-- DOCTOR TABLE
-- =========================
CREATE TABLE doctor (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    specialization VARCHAR(100),
    timing VARCHAR(50),
    status VARCHAR(20)  -- Available / Not Available / On Leave
);

INSERT INTO doctor (name, specialization, timing, status) VALUES
('Dr. Tai', 'Physician', '10 AM - 2 PM', 'Available'),
('Dr. Rahul', 'Orthopedic', '3 PM - 6 PM', 'Not Available'),
('Dr. Sneha', 'Gynecologist', '11 AM - 4 PM', 'On Leave');


-- =========================
-- PATIENT TABLE
-- =========================
CREATE TABLE patient (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    mobile VARCHAR(15),
    email VARCHAR(100)
);


-- =========================
-- APPOINTMENT TABLE
-- =========================
CREATE TABLE appointment (
    id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT,
    doctor_id INT,
    appointment_date DATE,
    problem TEXT,
    status VARCHAR(20) DEFAULT 'Pending',
    FOREIGN KEY (patient_id) REFERENCES patient(id),
    FOREIGN KEY (doctor_id) REFERENCES doctor(id)
);



-- =========================
-- GOVERNMENT SCHEME TABLE
-- =========================
CREATE TABLE scheme (
    id INT AUTO_INCREMENT PRIMARY KEY,
    scheme_name VARCHAR(150),
    eligibility TEXT,
    benefits TEXT,
    documents TEXT
);

INSERT INTO scheme (scheme_name, eligibility, benefits, documents) VALUES
('Ayushman Bharat (PM-JAY)', 'Low income families', 'Free treatment up to 5 Lakh', 'Aadhaar, Ration Card'),
('Senior Citizen Health Scheme', 'Age above 60', 'Discounted OPD & medicines', 'Age Proof'),
('Women Health Scheme', 'Women patients', 'Free checkups', 'Aadhaar Card');
