
from database import movies_collection


# Function to get non-empty input
def get_valid_input(message):

    while True:
        value = input(message).strip()

        if value == "":
            print("This field cannot be empty!")
        else:
            return value


# Function to get valid duration
def get_valid_duration():

    while True:
        try:
            duration = int(input("Enter Duration (minutes): "))

            if duration <= 0:
                print("Duration must be greater than zero!")
            else:
                return duration

        except ValueError:
            print("Please enter a valid number!")


# Function to add a movie
def add_movie():

    print("\n--- ADD MOVIE ---")

    movie_id = get_valid_input("Enter Movie ID: ")

    if movies_collection.find_one({"movie_id": movie_id}):
        print("Movie ID already exists!")
        return

    movie_name = get_valid_input("Enter Movie Name: ")
    language = get_valid_input("Enter Language: ")
    genre = get_valid_input("Enter Genre: ")
    duration = get_valid_duration()
    release_date = get_valid_input("Enter Release Date (DD-MM-YYYY): ")

    movie = {
        "movie_id": movie_id,
        "movie_name": movie_name,
        "language": language,
        "genre": genre,
        "duration": duration,
        "release_date": release_date
    }

    movies_collection.insert_one(movie)

    print("Movie added successfully!")


# Function to view all movies
def view_movies():

    print("\n--- MOVIE LIST ---")

    movies = movies_collection.find()

    if movies_collection.count_documents({}) == 0:
        print("No movies found!")
        return

    for movie in movies:
        print("\nMovie ID:", movie["movie_id"])
        print("Movie Name:", movie["movie_name"])
        print("Language:", movie["language"])
        print("Genre:", movie["genre"])
        print("Duration:", movie["duration"], "minutes")
        print("Release Date:", movie["release_date"])


# Function to search a movie
def search_movie():

    print("\n--- SEARCH MOVIE ---")

    search_value = get_valid_input("Enter Movie ID or Movie Name: ")

    movie = movies_collection.find_one({
        "$or": [
            {"movie_id": search_value},
            {"movie_name": {"$regex": f"^{search_value}$", "$options": "i"}}
        ]
    })

    if movie:
        print("\nMovie Found!")
        print("Movie ID:", movie["movie_id"])
        print("Movie Name:", movie["movie_name"])
        print("Language:", movie["language"])
        print("Genre:", movie["genre"])
        print("Duration:", movie["duration"], "minutes")
        print("Release Date:", movie["release_date"])

    else:
        print("Movie not found!")


# Function to update a movie
def update_movie():

    print("\n--- UPDATE MOVIE ---")

    movie_id = get_valid_input("Enter Movie ID to update: ")

    movie = movies_collection.find_one({"movie_id": movie_id})

    if not movie:
        print("Movie not found!")
        return

    movie_name = get_valid_input("Enter New Movie Name: ")
    language = get_valid_input("Enter New Language: ")
    genre = get_valid_input("Enter New Genre: ")
    duration = get_valid_duration()
    release_date = get_valid_input("Enter New Release Date: ")

    movies_collection.update_one(
        {"movie_id": movie_id},
        {
            "$set": {
                "movie_name": movie_name,
                "language": language,
                "genre": genre,
                "duration": duration,
                "release_date": release_date
            }
        }
    )

    print("Movie updated successfully!")


# Function to delete a movie
def delete_movie():

    print("\n--- DELETE MOVIE ---")

    movie_id = get_valid_input("Enter Movie ID to delete: ")

    movie = movies_collection.find_one({"movie_id": movie_id})

    if not movie:
        print("Movie not found!")
        return

    movies_collection.delete_one({"movie_id": movie_id})

    print("Movie deleted successfully!")
