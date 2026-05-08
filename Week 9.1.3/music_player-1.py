import pygame
import sys
from pygame import mixer

# Constants
WIN_WIDTH = 600
WIN_HEIGHT = 800

TOP_COLOR = (30, 177, 250)
BOTTOM_COLOR = (29, 77, 181)

# Genre dictionary (replaces Ruby module)
GENRE = {
    "POP": 1,
    "CLASSIC": 2,
    "JAZZ": 3,
    "ROCK": 4
}

# Initialization
def init():
    global track_font

    pygame.init()
    pygame.mixer.init()

    screen = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
    pygame.display.set_caption("Music Player")

    track_font = pygame.font.SysFont(None, 24)

    return screen

# Put your record definitions here
GENRE = {
    1 : "Pop",
    2 : "Classic",
    3 : "Jazz",
    4 : "Rock"
}
albums = []
selected_album = None
now_playing = None
class Album():
    # NB: you will need to add tracks to the following and finish the initialiser
    
    # complete the missing code:
    def __init__(self, title, artist, artwork, tracks, genre):
        self.title = title
        self.artist = artist
        self.artwork = pygame.image.load("images/" + artwork)
        self.tracks = tracks
        self.genre = genre

class Track():
    def __init__(self, name, location):
        self.name = name
        self.location = location
# Load albums and tracks
def load_albums():
    global albums
    file = open("album.txt", "r")
    album_count = int(file.readline())

    index = 0
    while index < album_count:
        artist = file.readline().strip()
        title = file.readline().strip()
        year = file.readline().strip()
        genre = int(file.readline().strip())
        track_count = int(file.readline())

        tracks = []
        a = 0
        while a < track_count:
            track_title = file.readline().strip()
            track_location = file.readline().strip()
            tracks.append(Track(track_title, track_location))
            a += 1
        albums.append(Album(title, artist, "placeholder.png", tracks, genre))
        index += 1


# Draw the artwork on the screen for all the albums
def draw_albums(screen, albums):
    x, y = 50, 50

    for album in albums:
        image = pygame.transform.scale(album.artwork, (100, 100))
        screen.blit(image, (x, y))

        album.rect = pygame.Rect(x, y, 100, 100)

        title_text = track_font.render(album.title, True, (0,0,0))
        genre_text = track_font.render(GENRE[album.genre], True, (0,0,0))
        artist_text = track_font.render(album.artist, True, (0,0,0))
        screen.blit(title_text, (x, y + 105))
        screen.blit(genre_text, (x, y + 125))
        screen.blit(artist_text, (x, y + 145))
        x += 150
        if x > 400:
            x = 50
            y += 180 

def draw_tracks(screen):
    if selected_album is None:
        return
    if len(selected_album.tracks) == 0:
        screen.blit(track_font.render("No tracks available", True, (0,0,0)), (50, 400))
        return
    y = 400
    index = 0

    while index < len(selected_album.tracks):
        title = selected_album.tracks[index].name

        if now_playing == index:
            title = "Now Playing: " + title

        screen.blit(track_font.render(title, True, (0,0,0)), (50, y))

        y += 30
        index += 1
# Detects if a 'mouse sensitive' area has been clicked on
# returns True or False

def area_clicked(leftX, topY, rightX, bottomY):
    mouseX, mouseY = pygame.mouse.get_pos()

    if mouseX > leftX and mouseX < rightX and mouseY > topY and mouseY < bottomY:
        return True
    return False


# Takes a String title and an Integer ypos
# You may want to use the following
def display_track(screen, title, ypos):
    screen.blit(track_font.render(title, True, (0, 0, 0)), (50, ypos))


# Takes a track index and an album and plays the Track
def play_track(track, album):
    # complete the missing code
    song_location = album.tracks[track].location
    pygame.mixer.music.load(song_location)
    pygame.mixer.music.play()


# Draw a coloured background using TOP_COLOR and BOTTOM_COLOR
def draw_background(screen):
    screen.fill(TOP_COLOR)

# Update
def update():
    pass

# Draws the album images and the track list
def draw(screen):
    draw_background(screen)
    draw_albums(screen, albums)
    draw_tracks(screen)
    pygame.display.flip()


# Mouse Click Handling
def handle_mouse_click():
    global selected_album, now_playing

    mouse_pos = pygame.mouse.get_pos()

    #album click
    for album in albums:
        if hasattr(album, "rect") and album.rect.collidepoint(mouse_pos):
            selected_album = album
            now_playing = None
            return

    #track click
    if selected_album is not None:

        y = 400
        index = 0

        while index < len(selected_album.tracks):

            if 50 <= mouse_pos[0] <= 400 and y <= mouse_pos[1] <= y+30:
                play_track(index, selected_album)
                now_playing = index
                return

            y += 30
            index += 1

def main():
    # Initialise
    screen = init()
    clock = pygame.time.Clock()

    load_albums()

    # Main Loop
    while True:
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    handle_mouse_click()

        # Update Logic
        update()
        # Draw
        draw(screen)
        # Clock tick
        clock.tick(60)


if __name__ == "__main__":
    main()