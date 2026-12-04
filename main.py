
from movie import (
    add_movie,
    view_movies,
    search_movie,
    update_movie,
    delete_movie
)

from booking import (
    create_booking,
    view_bookings,
    search_booking,
    update_booking,
    delete_booking
)


def main():

    while True:

        print("\n================================")
        print("     MOVIE TICKET BOOKING SYSTEM")
        print("================================")

        print("\n--- MOVIE MANAGEMENT ---")
        print("1. Add Movie")
        print("2. View Movies")
        print("3. Search Movie")
        print("4. Update Movie")
        print("5. Delete Movie")

        print("\n--- TICKET BOOKING MANAGEMENT ---")
        print("6. Create Booking")
        print("7. View Bookings")
        print("8. Search Booking")
        print("9. Update Booking")
        print("10. Delete Booking")
        print("11. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_movie()

        elif choice == "2":
            view_movies()

        elif choice == "3":
            search_movie()

        elif choice == "4":
            update_movie()

        elif choice == "5":
            delete_movie()

        elif choice == "6":
            create_booking()

        elif choice == "7":
            view_bookings()

        elif choice == "8":
            search_booking()

        elif choice == "9":
            update_booking()

        elif choice == "10":
            delete_booking()

        elif choice == "11":
            print("Thank you for using Movie Ticket Booking System!")
            break

        else:
            print("Invalid choice! Please enter 1 to 11.")


if __name__ == "__main__":
    main()
