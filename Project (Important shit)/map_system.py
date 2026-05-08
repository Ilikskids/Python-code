import pygame

TILE_SIZE = 64

#Global map data
bg = None
tiles = {}
image = {}
objects = {}
maps = {}
current_map = ""
solid_tiles = []

#Load assets
def load_map_assets():
    global bg, tiles, image, objects, maps
    bg = pygame.image.load("assets/map/png/BG.png").convert()
    bg = pygame.transform.scale(bg, (1920, 1080))

    tiles.update({
        "1": pygame.image.load("assets/map/png/Tiles/1.png").convert_alpha(),
        "2": pygame.image.load("assets/map/png/Tiles/2.png").convert_alpha(),
        "3": pygame.image.load("assets/map/png/Tiles/3.png").convert_alpha(),
        "4": pygame.image.load("assets/map/png/Tiles/4.png").convert_alpha(),
        "5": pygame.image.load("assets/map/png/Tiles/5.png").convert_alpha(),
        "6": pygame.image.load("assets/map/png/Tiles/6.png").convert_alpha(),
        "7": pygame.image.load("assets/map/png/Tiles/7.png").convert_alpha(),
        "8": pygame.image.load("assets/map/png/Tiles/8.png").convert_alpha(),
        "9": pygame.image.load("assets/map/png/Tiles/9.png").convert_alpha(),
        "10": pygame.image.load("assets/map/png/Tiles/10.png").convert_alpha(),
        "11": pygame.image.load("assets/map/png/Tiles/11.png").convert_alpha(),
        "12": pygame.image.load("assets/map/png/Tiles/12.png").convert_alpha(),
        "13": pygame.image.load("assets/map/png/Tiles/13.png").convert_alpha(),
        "14": pygame.image.load("assets/map/png/Tiles/14.png").convert_alpha(),
        "15": pygame.image.load("assets/map/png/Tiles/15.png").convert_alpha(),
        "16": pygame.image.load("assets/map/png/Tiles/16.png").convert_alpha(),
    })

    image.update({
        "tree1": pygame.image.load("assets/map/png/Object/Tree_1.png").convert_alpha(),
        "tree2": pygame.image.load("assets/map/png/Object/Tree_2.png").convert_alpha(),
        "tree3": pygame.image.load("assets/map/png/Object/Tree_3.png").convert_alpha(),
        "bush1": pygame.image.load("assets/map/png/Object/Bush (1).png").convert_alpha(),
        "bush2": pygame.image.load("assets/map/png/Object/Bush (2).png").convert_alpha(),
        "bush3": pygame.image.load("assets/map/png/Object/Bush (3).png").convert_alpha(),
        "bush4": pygame.image.load("assets/map/png/Object/Bush (4).png").convert_alpha(),
        "Mushroom1": pygame.image.load("assets/map/png/Object/Mushroom_1.png").convert_alpha(),
        "Mushroom2": pygame.image.load("assets/map/png/Object/Mushroom_2.png").convert_alpha(),
        "sign1": pygame.image.load("assets/map/png/Object/Sign_1.png").convert_alpha(),
        "sign2": pygame.image.load("assets/map/png/Object/Sign_2.png").convert_alpha(),
        "stone": pygame.image.load("assets/map/png/Object/Stone.png").convert_alpha(),
        "crate": pygame.image.load("assets/map/png/Object/Crate.png").convert_alpha()
    })

    objects["room1"] = [
        {"image": image["crate"], "pos": (500, 700), "solid": True},
        {"image": image["tree1"], "pos": (800, 730)},
        {"image": image["tree2"], "pos": (1000, 480)},
        {"image": image["bush1"], "pos": (1000, 730)},
        {"image": image["bush3"], "pos": (1500, 730)}
    ]
    objects["room2"] = [
        {"image": image["tree3"], "pos": (600, 500)}
    ]

    maps["room1"] = [
        "........................",
        "........................",
        "........................",
        "........................",
        "........................",
        "........................",
        "........................",
        "........................",
        "........................",
        "........................",
        "........................",
        "........................",
        "1222222222222222222222222222222223",
        "3555555555555555555555555555555556"
    ]
    maps["room2"] = [
        "........................",
        "........................",
        "........................",
        "........................",
        "........................",
        "........................",
        "........................",
        "........................",
        "........................",
        "........................",
        "........................",
        "........................",
        "1222222222222222222222222222222223",
        "3555555555555555555555555555555556"
    ]

def set_current_map(map_name):
    global current_map
    current_map = map_name
    rebuild_collision()

def rebuild_collision():
    global solid_tiles
    solid_tiles.clear()
    level = maps[current_map]
    for row_i, row in enumerate(level):
        for col_i, tile in enumerate(row):
            if tile != ".":
                rect = pygame.Rect(col_i * TILE_SIZE, row_i * TILE_SIZE, TILE_SIZE, TILE_SIZE)
                solid_tiles.append(rect)

def get_object_collisions():
    rects = []
    for obj in objects[current_map]:
        if obj.get("solid"):
            rect = obj["image"].get_rect(topleft=obj["pos"])
            rects.append(rect)
    return rects

#Draw
def draw_background(screen):
    screen.blit(bg, (0, 0))

def draw_tiles(screen):
    level = maps[current_map]
    for row_i, row in enumerate(level):
        for col_i, tile in enumerate(row):
            if tile in tiles:
                screen.blit(tiles[tile], (col_i * TILE_SIZE, row_i * TILE_SIZE))

def draw_objects(screen):
    for obj in objects[current_map]:
        screen.blit(obj["image"], obj["pos"])

#Collision handle
def handle_vertical_collision(player_rect, vel_y):
    on_ground = False
    future_rect = player_rect.copy()
    future_rect.y += vel_y

    for tile in solid_tiles + get_object_collisions():
        if future_rect.colliderect(tile):
            if vel_y > 0:
                player_rect.bottom = tile.top
                vel_y = 0
                on_ground = True
            elif vel_y < 0:
                player_rect.top = tile.bottom
                vel_y = 0
            return player_rect, vel_y, on_ground

    player_rect.y += vel_y
    return player_rect, vel_y, on_ground

def handle_horizontal_collision(player_rect, vel_x):
    future_rect = player_rect.copy()
    future_rect.x += vel_x

    for tile in solid_tiles + get_object_collisions():
        if future_rect.colliderect(tile):
            if vel_x > 0:
                player_rect.right = tile.left
            elif vel_x < 0:
                player_rect.left = tile.right
            return player_rect

    player_rect.x += vel_x
    return player_rect