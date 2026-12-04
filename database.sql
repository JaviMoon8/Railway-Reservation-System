
CREATE DATABASE IF NOT EXISTS RAILWAY_RESERVATION;

USE RAILWAY_RESERVATION;

-- TRAINS TABLE
CREATE TABLE IF NOT EXISTS TRAINS (
    Train_No INT PRIMARY KEY,
    Train_Name VARCHAR(50),
    Source VARCHAR(30),
    Destination VARCHAR(30),
    Departure TIME,
    Arrival TIME,
    Total_Seats INT,
    Available_Seats INT,
    Fare DECIMAL(10,2)
);

-- PASSENGERS TABLE
CREATE TABLE IF NOT EXISTS PASSENGERS (
    Passenger_ID INT PRIMARY KEY AUTO_INCREMENT,
    Passenger_Name VARCHAR(50),
    Age INT,
    Gender VARCHAR(10),
    Phone VARCHAR(15)
);

-- BOOKINGS TABLE
CREATE TABLE IF NOT EXISTS BOOKINGS (
    PNR VARCHAR(15) PRIMARY KEY,
    Passenger_ID INT,
    Train_No INT,
    Journey_Date DATE,
    No_of_Seats INT,
    Total_Fare DECIMAL(10,2),
    Booking_Status VARCHAR(20),
    FOREIGN KEY (Passenger_ID)
        REFERENCES PASSENGERS(Passenger_ID),
    FOREIGN KEY (Train_No)
        REFERENCES TRAINS(Train_No)
);

-- SAMPLE TRAIN RECORDS
INSERT IGNORE INTO TRAINS VALUES
(12627, 'Karnataka Express', 'Bengaluru', 'New Delhi', '19:20:00', '10:30:00', 100, 100, 850.00),
(12007, 'Shatabdi Express', 'Bengaluru', 'Chennai', '06:00:00', '11:00:00', 80, 80, 650.00),
(12649, 'Sampark Kranti', 'Bengaluru', 'New Delhi', '20:00:00', '12:00:00', 100, 100, 900.00),
(16526, 'Kanyakumari Express', 'Bengaluru', 'Kanyakumari', '20:00:00', '10:00:00', 90, 90, 750.00),
(16210, 'Mysuru Express', 'Bengaluru', 'Mysuru', '08:00:00', '10:30:00', 70, 70, 250.00);
