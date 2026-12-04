
from database import bookings_collection, movies_collection

TICKET_PRICE = 200


# Function to get non-empty input
def get_valid_input(message):

    while True:
        value = input(message).strip()

        if value == "":
            print("This field cannot be empty!")
        else:
            return value


# Function to get a unique Booking ID
def get_valid_booking_id():

    while True:
        booking_id = get_valid_input("Enter Booking ID: ")

        if bookings_collection.find_one({"booking_id": booking_id}):
            print("Booking ID already exists! Enter another ID.")
        else:
            return booking_id


# Function to validate phone number
def get_valid_phone(message):

    while True:
        phone = input(message).strip()

        if not phone.isdigit() or len(phone) != 10:
            print("Phone number must contain exactly 10 digits!")
        else:
            return phone


# Function to validate number of tickets
def get_valid_tickets(message):

    while True:
        try:
            tickets = int(input(message))

            if tickets <= 0:
                print("Number of tickets must be greater than zero!")
            else:
                return tickets

        except ValueError:
            print("Please enter a valid number!")


# Function to get an existing Movie ID
def get_valid_movie(message):

    while True:
        movie_id = get_valid_input(message)

        movie = movies_collection.find_one({"movie_id": movie_id})

        if movie:
            return movie
        else:
            print("Movie not found! Please enter a valid Movie ID.")


# Function to create a booking
def create_booking():

    print("\n--- CREATE BOOKING ---")

    booking_id = get_valid_booking_id()

    customer_name = get_valid_input("Enter Customer Name: ")

    phone = get_valid_phone("Enter Customer Phone Number: ")

    movie = get_valid_movie("Enter Movie ID: ")

    movie_id = movie["movie_id"]
    movie_name = movie["movie_name"]

    show_date = get_valid_input("Enter Show Date (DD-MM-YYYY): ")
    show_time = get_valid_input("Enter Show Time: ")

    tickets = get_valid_tickets("Enter Number of Tickets: ")

    total_amount = tickets * TICKET_PRICE

    booking = {
        "booking_id": booking_id,
        "customer_name": customer_name,
        "phone": phone,
        "movie_id": movie_id,
        "movie_name": movie_name,
        "show_date": show_date,
        "show_time": show_time,
        "tickets": tickets,
        "total_amount": total_amount
    }

    bookings_collection.insert_one(booking)

    print("\nBooking created successfully!")
    print("Movie:", movie_name)
    print("Number of Tickets:", tickets)
    print("Ticket Price: Rs.", TICKET_PRICE)
    print("Total Amount: Rs.", total_amount)


# Function to view all bookings
def view_bookings():

    print("\n--- ALL BOOKINGS ---")

    bookings = bookings_collection.find()

    if bookings_collection.count_documents({}) == 0:
        print("No bookings found!")
        return

    for booking in bookings:

        print("\nBooking ID:", booking["booking_id"])
        print("Customer Name:", booking["customer_name"])
        print("Phone Number:", booking["phone"])
        print("Movie ID:", booking["movie_id"])
        print("Movie Name:", booking["movie_name"])
        print("Show Date:", booking["show_date"])
        print("Show Time:", booking["show_time"])
        print("Number of Tickets:", booking["tickets"])
        print("Total Amount: Rs.", booking["total_amount"])


# Function to search a booking
def search_booking():

    print("\n--- SEARCH BOOKING ---")

    booking_id = get_valid_input("Enter Booking ID: ")

    booking = bookings_collection.find_one({
        "booking_id": booking_id
    })

    if booking:

        print("\nBooking Found!")
        print("Booking ID:", booking["booking_id"])
        print("Customer Name:", booking["customer_name"])
        print("Phone Number:", booking["phone"])
        print("Movie Name:", booking["movie_name"])
        print("Show Date:", booking["show_date"])
        print("Show Time:", booking["show_time"])
        print("Number of Tickets:", booking["tickets"])
        print("Total Amount: Rs.", booking["total_amount"])

    else:
        print("Booking not found!")


# Function to update a booking
def update_booking():

    print("\n--- UPDATE BOOKING ---")

    booking_id = get_valid_input("Enter Booking ID to update: ")

    booking = bookings_collection.find_one({
        "booking_id": booking_id
    })

    if not booking:
        print("Booking not found!")
        return

    customer_name = get_valid_input("Enter New Customer Name: ")

    phone = get_valid_phone("Enter New Phone Number: ")

    movie = get_valid_movie("Enter New Movie ID: ")

    show_date = get_valid_input("Enter New Show Date: ")
    show_time = get_valid_input("Enter New Show Time: ")

    tickets = get_valid_tickets("Enter New Number of Tickets: ")

    total_amount = tickets * TICKET_PRICE

    bookings_collection.update_one(
        {"booking_id": booking_id},
        {
            "$set": {
                "customer_name": customer_name,
                "phone": phone,
                "movie_id": movie["movie_id"],
                "movie_name": movie["movie_name"],
                "show_date": show_date,
                "show_time": show_time,
                "tickets": tickets,
                "total_amount": total_amount
            }
        }
    )

    print("Booking updated successfully!")
    print("New Total Amount: Rs.", total_amount)


# Function to cancel a booking
def delete_booking():

    print("\n--- CANCEL BOOKING ---")

    booking_id = get_valid_input("Enter Booking ID to cancel: ")

    booking = bookings_collection.find_one({
        "booking_id": booking_id
    })

    if not booking:
        print("Booking not found!")
        return

    bookings_collection.delete_one({
        "booking_id": booking_id
    })

    print("Booking cancelled successfully!")
