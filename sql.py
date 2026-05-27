CREATE DATABASE AirlineManagement;
USE AirlineManagement;

-- Table to store users (both admin and passengers)
CREATE TABLE Users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('admin', 'passenger') NOT NULL
);

-- Table to store flights
CREATE TABLE Flights (
    flight_id INT AUTO_INCREMENT PRIMARY KEY,
    flight_no VARCHAR(6) UNIQUE NOT NULL,
    origin_place VARCHAR(100) NOT NULL,
    destiny_place VARCHAR(100) NOT NULL,
    no_seat INT NOT NULL
);

-- Table to store passengers
CREATE TABLE Passengers (
    passenger_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    age INT NOT NULL,
    passport_number VARCHAR(20) UNIQUE NOT NULL
);

-- Table to store booked tickets
CREATE TABLE BookedTickets (
    ticket_id INT AUTO_INCREMENT PRIMARY KEY,
    ticket_no INT UNIQUE NOT NULL,
    passenger_id INT,
    flight_id INT,
    FOREIGN KEY (passenger_id) REFERENCES Passengers(passenger_id),
    FOREIGN KEY (flight_id) REFERENCES Flights(flight_id)
);

-- Table to store cancellations
CREATE TABLE Cancellations (
    cancellation_id INT AUTO_INCREMENT PRIMARY KEY,
    ticket_id INT,
    cancellation_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (ticket_id) REFERENCES BookedTickets(ticket_id)
);
