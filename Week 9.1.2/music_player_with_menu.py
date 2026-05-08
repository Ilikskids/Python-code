import input_functions

# It is suggested that you put together code from your 
# previous tasks to start this. eg:
# 8.1T Read Album with Tracks
GENRE = {
    1 : "Pop",
    2 : "Classic",
    3 : "Jazz",
    4 : "Rock"
}

class Album():
    # NB: you will need to add tracks to the following and finish the initialiser
    
    # complete the missing code:
    def __init__(self, title, artist, genre, year, tracks):
        self.genre = genre
        self.title = title
        self.artist = artist
        self.year = year
        self.tracks = tracks

class Track():
    def __init__(self, name, location):
        self.name = name
        self.location = location

# Reads in and returns a single track from the given file
def read_track(music_file):
    name=music_file.readline().strip()
    location=music_file.readline().strip()
    track= Track(name, location)
    return track


# Returns an array of tracks read from the given file
def read_tracks(music_file):
    count = int(music_file.readline())
    tracks = []

    # Put a while loop here which increments an index to read the tracks

    index=0
    while index<count:
        track = read_track(music_file)
        tracks.append(track)
        index+=1
    return tracks


# Takes an array of tracks and prints them to the terminal
def print_tracks(tracks):
    index=0
    while index<len(tracks):
        print_track(tracks[index])
        index+=1
    return tracks
# Reads in and returns a single album from the given file, with all its tracks
def read_album(music_file):
    # read in all the Album's fields/attributes including all the tracks
    # complete the missing code
    album_artist = music_file.readline().strip()
    album_title = music_file.readline().strip()
    album_year = music_file.readline().strip()   # read year but ignore it
    album_genre = int(music_file.readline().strip())


    tracks = read_tracks(music_file)
    album = Album(album_title, album_artist, album_genre, album_year, tracks)
    return album

def read_albums(filename):
    albums = []

    with open(filename, "r") as music_file:
        album_count = int(music_file.readline())

        index = 0
        while index < album_count:
            album = read_album(music_file)
            albums.append(album)
            index += 1

    return albums
# Takes a single album and prints it to the terminal along with all its tracks
def print_album(album):
    # print out all the albums fields/attributes
    # Complete the missing code.
    print(album.artist)
    print(album.title)
    print(f"Year is {album.year}")
    print(f"Genre: {GENRE[album.genre]}")
    print_tracks(album.tracks)
    # print out the tracks

# Takes a single track and prints it to the terminal
def print_track(track):
    print(f"Track title is: {track.name}")
    print(f"Track file location is: {track.location}")

def display_albums(albums):
    print("1. Display all albums")
    print("2. Display albums by genre")

    choice = input_functions.read_int("Choose option: ")

    if choice == 1:
        index = 0
        while index < len(albums):
            print_album(albums[index])
            index += 1

    elif choice == 2:
        print("Genres:")
        index = 1
        while index <= len(GENRE):
            print(f"{index}. {GENRE[index]}")
            index += 1

        genre_choice = input_functions.read_int("Select genre: ")

        index = 0
        while index < len(albums):
            if albums[index].genre == genre_choice:
                print_album(albums[index])
            index += 1


def play_album(albums):
    album_number = input_functions.read_int("Enter album number: ")-1

    if album_number >=0 and album_number <len(albums):

        album = albums[album_number]

        print(f"Tracks in {album.title}:")

        index = 0
        while index < len(album.tracks):
            print_track(album.tracks[index])
            index += 1

        track_number = input_functions.read_int("Select track number: ")-1

        if track_number >= 0 and track_number < len(album.tracks):
            track = album.tracks[track_number]

            print(f"Playing track {track.name} from album {album.title}")


def list_albums(albums):
    index = 0
    while index < len(albums):
        print(f"{index + 1}. {albums[index].title} by {albums[index].artist}")
        index += 1

def update_album(albums):
    list_albums(albums)
    album_number = input_functions.read_int("Enter album number to update: ")-1
    if album_number >=0 and album_number <len(albums):
        album = albums[album_number]
        print("1. Change title")
        print("2. Change genre")
        choice = input_functions.read_int("Choose option: ")

        if choice == 1:
            new_title = input_functions.read_string("Enter new title: ")
            album.title = new_title

        elif choice == 2:
            print("Genres:")
            index = 1
            while index <= len(GENRE):
                print(f"{index}. {GENRE[index]}")
                index += 1

            new_genre = input_functions.read_int("Select new genre: ")
            album.genre = new_genre

        print("Updated Album:")
        print_album(album)

        input("Press Enter to return to menu...")
def menu():
    print("Text Music Player")
    print("1. Read in Albums")
    print("2. Display Albums")
    print("3. Select an Album to play")
    print("4. Update an existing Album")
    print("5. Exit")


def main():
    albums = []
    finished = False

    while finished == False:

        menu()

        choice = input_functions.read_int("Enter choice: ")

        if choice == 1:
            filename = input_functions.read_string("Enter filename: ")
            albums = read_albums(filename)

        elif choice == 2:
            if len(albums) > 0:
                display_albums(albums)
            else:
                print("No albums loaded.")

        elif choice == 3:
            if len(albums) > 0:
                play_album(albums)
            else:
                print("No albums loaded.")

        elif choice == 4:
            if len(albums) > 0:
                update_album(albums)
            else:
                print("No albums loaded")

        elif choice == 5:
            finished = True

        else:
            print("Invalid option")

if __name__ == "__main__":
    main()
