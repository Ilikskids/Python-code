import input_functions as input_functions

# put your code below


class Track:
    # TODO: define the Track class with name and location attributes
    def __init__(self, name, location):
        self.name=name
        self.location=location
        pass
    pass


def read_track():
    # TODO: prompt for and read the track name
    name=input_functions.read_string("Enter track name: ")
    # TODO: prompt for and read the track location
    location=input_functions.read_string("Enter track location: ")
    # TODO: create and return a Track object
    return Track(name,location)


def print_track(track):
    # TODO: print the track name
    print(f"Track name: {track.name}")
    # TODO: print the track location
    print(f"Track location: {track.location}")
    pass


def main():
    # TODO: call read_track() and print_track()
    track=read_track()
    print_track(track)
    pass


# leave this line
if __name__ == "__main__":
    main()
