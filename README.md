# Movie Ticket Booking System

## Project Description
A menu-driven Movie Ticket Booking System developed using Python and MongoDB. It helps users manage movie details and customer ticket bookings.

## Technologies Used
- Python
- MongoDB
- PyMongo

## Features

### Movie Management
- Add Movie
- View Movies
- Search Movie
- Update Movie
- Delete Movie

### Ticket Booking Management
- Create Booking
- View Bookings
- Search Booking
- Update Booking
- Cancel Booking

## Validations
- Prevent duplicate Movie IDs and Booking IDs.
- Validate customer phone numbers.
- Ensure the selected Movie ID exists.
- Ensure the number of tickets is greater than zero.
- Prevent empty input fields.

## Ticket Calculation
Ticket Price = Rs. 200

Total Amount = Number of Tickets × Ticket Price

## How to Run
1. Install dependencies using `pip install -r requirements.txt`.
2. Make sure MongoDB is running.
3. Run the application using `python main.py`.

## Database
Database Name: MovieTicketDB

Collections:
- movies
- bookings