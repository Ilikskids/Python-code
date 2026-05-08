import input_functions as input_functions

GENRE_NAMES = {
    1: "Pop",
    2: "Classic",
    3: "Jazz",
    4: "Rock"
}


class Album:
    # Optional: you may add an __init__ method
    pass


def read_album():
    print("Enter Album")

    # TODO: Read the album name (string)
    album_name =input_functions.read_string("Enter album name: ")

    # TODO: Read the artist name (string)
    artist_name =input_functions.read_string("Enter artist name: ")

    # TODO: Read the genre number (integer between 1 and 4)
    genre_number =input_functions.read_integer_in_range("Enter Genre between 1 - 4: ",1 , 4)

    album = Album()

    # TODO: Assign values to the album object
    album.name =album_name
    album.artist =artist_name
    album.genre =genre_number

    return album


def print_album(album):
    print("Album information is:")

    # TODO: Print album name
    print(album.name)
    # TODO: Print artist name
    print(album.artist)
    # TODO: Print genre number
    print(f"Genre is {album.genre}")
    # TODO: Print genre name using GENRE_NAMES dictionary
    print(GENRE_NAMES[album.genre])

def main():
    album = read_album()
    print_album(album)


if __name__ == "__main__":
    main()
