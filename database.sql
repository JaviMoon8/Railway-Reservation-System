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
(16210, 'Mysuru Express', 'Bengaluru', 'Mysuru', '08:00:00', '10:30:00', 70, 70, 250.00),
(12801, 'Deccan Express', 'Bengaluru', 'Hyderabad', '18:00:00', '06:00:00', 100, 100, 700.00),
(12903, 'Western Express', 'Bengaluru', 'Mumbai', '20:00:00', '12:00:00', 100, 100, 950.00),
(12615, 'Grand Trunk Express', 'Chennai', 'New Delhi', '17:00:00', '10:00:00', 100, 100, 1100.00),
(12785, 'City Express', 'Hyderabad', 'Mumbai', '19:00:00', '09:00:00', 90, 90, 850.00),
(12301, 'Eastern Express', 'Kolkata', 'New Delhi', '16:00:00', '08:00:00', 100, 100, 900.00),
(12123, 'Sahyadri Express', 'Mumbai', 'Pune', '07:00:00', '10:00:00', 80, 80, 300.00),
(12245, 'Coastal Express', 'Bengaluru', 'Kochi', '21:00:00', '09:00:00', 90, 90, 750.00),
(16515, 'Malnad Express', 'Bengaluru', 'Mangaluru', '20:00:00', '07:00:00', 80, 80, 550.00),
(12675, 'Kongu Express', 'Chennai', 'Coimbatore', '06:00:00', '12:00:00', 80, 80, 400.00),
(12725, 'Deccan Express', 'Hyderabad', 'Vijayawada', '08:00:00', '13:00:00', 90, 90, 450.00),
(11013, 'Konkan Express', 'Mumbai', 'Madgaon', '22:00:00', '08:00:00', 90, 90, 650.00),
(12051, 'Shatabdi Express', 'New Delhi', 'Chandigarh', '07:00:00', '10:30:00', 80, 80, 600.00),
(12835, 'Odisha Express', 'Kolkata', 'Bhubaneswar', '18:00:00', '06:00:00', 100, 100, 500.00),
(12295, 'Superfast Express', 'Bengaluru', 'Pune', '19:00:00', '09:00:00', 100, 100, 800.00),
(16315, 'Kerala Express', 'Kochi', 'Thiruvananthapuram', '08:00:00', '13:00:00', 80, 80, 350.00);
