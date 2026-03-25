-- Create the database
CREATE DATABASE IF NOT EXISTS dropout_prediction;
USE dropout_prediction;

-- Create the Student table
CREATE TABLE IF NOT EXISTS Student (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    age INT,
    class VARCHAR(50),
    school_name VARCHAR(100),
    location VARCHAR(100),
    attendance INT,
    marks INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
