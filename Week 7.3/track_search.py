import input_functions

# Task 6.1 T - use the code from 5.1 to help with this

class Track:
    def __init__(self, name, location):
        self.name = name
        self.location = location

# Reads in and returns a single track from the given file
def read_track(music_file):
    name = music_file.readline().strip()
    location = music_file.readline().strip()
    return Track(name, location)

# Returns an array of tracks read from the given file
def read_tracks(music_file):
    count = int(music_file.readline())
    tracks = []
    # Put a while loop here which increments an index to read the tracks
    index = 0
    while index < count:
        track = read_track(music_file)
        tracks.append(track)
        index+=1

    return tracks

def print_tracks(tracks):
    index=0
    # print all the tracks use tracks[x] to access each track
    while index < len(tracks):
        print(tracks[index].name.strip())
        print(tracks[index].location.strip())
        index += 1
    

def print_track(track):
    print(f"Track title is: {track.title}")
    print(f"Track file location is: {track.file_location}")

# search for track by name
# returns the index of the track or -1 if not found
def search_for_track_name(tracks, search_string):
    # put a while loop here that searches through the tracks
    # Use the read_string() function from input_functions.py to get the search string
    # NB: you might need to use .strip() to compare the strings correctly
    # put your code here.
    index=0
    while index < len(tracks):
        if tracks[index].name.strip()==search_string.strip():
            return index
        index+=1
    return -1
    

def main():
    # Open the file using "with" to ensure it gets closed later
    with open("album.txt", "r") as music_file:
        tracks = read_tracks(music_file)
        print_tracks(tracks)

    search_string = input_functions.read_string("Enter the track name you wish to find: ")
    index = search_for_track_name(tracks, search_string)
    if index > -1:
        print(f"Found {tracks[index].name} at index {index}")
    else:
        print("Entry not found")

main()