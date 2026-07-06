CREATE DATABASE IF NOT EXISTS micro_mobility;
USE micro_mobility;

-- Users: Tracks our customer base
CREATE TABLE Users(
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    email VARCHAR(100) UNIQUE,
    registration_date DATE,
    account_status VARCHAR(50) DEFAULT 'Active'
);
-- Vehicles: Tracks the physical fleet of scooters and e-bikes
CREATE TABLE Vehicles(
    vehicle_id INT AUTO_INCREMENT PRIMARY KEY,
    vehicle_type VARCHAR(50),
    model VARCHAR(50),
    current_status VARCHAR(50) DEFAULT 'Available',
    purchase_date DATE
);
-- Rides: The transactional table tracking every trip (links Users and Vehicles)
CREATE TABLE Rides(
    ride_id INT AUTO_INCREMENT PRIMARY KEY ,
    user_id INT,
    vehicle_id INT,
    start_time DATETIME,
    end_time DATETIME,
    start_lat DECIMAL(10,8),
    start_lon DECIMAL(11,8),
    end_lat DECIMAL(10,8),
    end_lon DECIMAL(11,8),
    ride_cost DECIMAL(6,2),
    FOREIGN KEY (user_id) REFERENCES Users(User_id),
    FOREIGN KEY (vehicle_id) REFERENCES Vehicles(vehicle_id)
);
-- Maintenance_Logs: Tracks repairs and downtime for the fleet
CREATE TABLE maintenance_logs(
    log_id INT AUTO_INCREMENT PRIMARY KEY ,
    vehicle_id INT,
    issue_description VARCHAR(255),
    reported_time DATETIME,
    resolved_time DATETIME,
    repair_cost DECIMAL(6,2),
    FOREIGN KEY (vehicle_id) REFERENCES Vehicles(vehicle_id)
);
-- ==========================================================
-- EXPLORATORY DATA ANALYSIS (Pre-Python ETL Checks)
-- ==========================================================

-- Identify missing user contact information for data cleaning
SELECT * FROM Users
WHERE email IS NULL;

-- Flag negative revenue entries for removal in Python pipeline
SELECT * FROM Rides
WHERE ride_cost < 0;

-- Identify incomplete ride records (missing end times)
SELECT * FROM Rides
WHERE end_time IS NULL;