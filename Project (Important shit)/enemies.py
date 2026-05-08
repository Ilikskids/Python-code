import pygame
enemy_death_sound = None
enemies = []
demon_frames = {}
dragon_frames = {}

#Enemy sounds and animations
def set_enemy_sounds(death_sound):
    global enemy_death_sound
    enemy_death_sound = death_sound

def load_enemy_frames(folder, name, count, size, frames_dict, state):
    frames = []
    for i in range(1, count + 1):
        try:
            img = pygame.image.load(f"{folder}/{name}{i}.png").convert_alpha()
            img = pygame.transform.scale(img, size)
            frames.append(img)
        except:
            try:
                img = pygame.image.load(f"{folder}/{name} {i}.png").convert_alpha()
                img = pygame.transform.scale(img, size)
                frames.append(img)
            except:
                pass
    frames_dict[state] = frames

def load_enemy_animations():
    global demon_frames, dragon_frames

    demon_frames = {"idle": [], "walk": [], "attack": [], "hurt": [], "death": []}
    load_enemy_frames("assets/enemies/demon", "Idle", 3, (160, 160), demon_frames, "idle")
    load_enemy_frames("assets/enemies/demon", "Walk", 6, (160, 160), demon_frames, "walk")
    load_enemy_frames("assets/enemies/demon", "Attack", 4, (180, 180), demon_frames, "attack")
    load_enemy_frames("assets/enemies/demon", "Hurt", 2, (160, 160), demon_frames, "hurt")
    load_enemy_frames("assets/enemies/demon", "Death", 6, (160, 160), demon_frames, "death")

    dragon_frames = {"idle": [], "walk": [], "attack": [], "fire_attack": [], "hurt": [], "death": []}
    load_enemy_frames("assets/enemies/dragon", "Idle", 5, (260, 260), dragon_frames, "idle")
    load_enemy_frames("assets/enemies/dragon", "Walk", 5, (260, 260), dragon_frames, "walk")
    load_enemy_frames("assets/enemies/dragon", "Attack", 4, (300, 300), dragon_frames, "attack")
    load_enemy_frames("assets/enemies/dragon", "Fire_Attack", 6, (320, 320), dragon_frames, "fire_attack")
    load_enemy_frames("assets/enemies/dragon", "Hurt", 2, (260, 260), dragon_frames, "hurt")
    load_enemy_frames("assets/enemies/dragon", "Death", 5, (260, 260), dragon_frames, "death")

def create_demon(x, y):
    return {
        "type": "demon",
        "rect": pygame.Rect(x, y, 80, 80),
        "health": 30,
        "max_health": 30,
        "state": "idle",
        "frame_index": 0,
        "frame_timer": 0,
        "animation_speed": 8,
        "facing": 1,
        "vel_x": 0,
        "damage_cooldown": 0,
        "death_timer": 0,
        "active": True,
        "attack_timer": 0,
        "pos_x": float(x),
        "has_hit": False
    }

def create_dragon(x, y):
    return {
        "type": "dragon",
        "rect": pygame.Rect(x, y, 80, 80),
        "health": 100,
        "max_health": 100,
        "state": "idle",
        "frame_index": 0,
        "frame_timer": 0,
        "animation_speed": 6,
        "facing": 1,
        "vel_x": 0,
        "damage_cooldown": 0,
        "death_timer": 0,
        "active": True,
        "attack_timer": 0,
        "pos_x": float(x),
        "has_hit": False
    }

#Enemy spawn
def spawn_enemies():
    global enemies
    enemies = []
    enemies.append(create_demon(1200, 700))
    enemies.append(create_dragon(1500, 700))

def update_enemy(enemy, player_rect, current_room, is_hitting, attack_rect, player_damage=1):
    if not enemy["active"]:
        return False

    if current_room == "room1" and enemy["type"] != "demon":
        return False
    if current_room == "room2" and enemy["type"] != "dragon":
        return False

    if enemy["damage_cooldown"] > 0:
        enemy["damage_cooldown"] -= 1

    # Player hits enemy
    if is_hitting and attack_rect.colliderect(enemy["rect"]):
        if enemy["damage_cooldown"] == 0:
            enemy["health"] -= player_damage
            enemy["damage_cooldown"] = 15

            if enemy["health"] <= 0 and enemy["state"] != "death":
                enemy["state"] = "death"
                enemy["frame_index"] = 0
                enemy["death_timer"] = 30

                if enemy_death_sound:
                    enemy_death_sound.play()

                return True

            enemy["state"] = "hurt"
            enemy["frame_index"] = 0

    if enemy["state"] not in ["death", "hurt"]:
        dx = player_rect.centerx - enemy["rect"].centerx
        attack_range = 40 if enemy["type"] == "demon" else 80

        if abs(dx) > attack_range:
            enemy["vel_x"] = 1.5 if dx > 0 else -1.5
            enemy["facing"] = 1 if dx > 0 else -1
            enemy["state"] = "walk"
        else:
            enemy["vel_x"] = 0
            if enemy["attack_timer"] <= 0:
                enemy["state"] = "attack" if enemy["type"] == "demon" else "fire_attack"
                enemy["attack_timer"] = 30
                enemy["has_hit"] = False
                enemy["frame_index"] = 0

        enemy["pos_x"] += enemy["vel_x"]
        enemy["rect"].x = int(enemy["pos_x"])

        if enemy["attack_timer"] > 0:
            enemy["attack_timer"] -= 1

    if enemy["state"] == "death":
        enemy["death_timer"] -= 1
        if enemy["death_timer"] <= 0:
            enemy["active"] = False

    # Animation
    enemy["frame_timer"] += 1
    if enemy["frame_timer"] >= enemy["animation_speed"]:
        enemy["frame_timer"] = 0
        frames = get_enemy_frames(enemy)
        if frames:
            enemy["frame_index"] += 1
            if enemy["frame_index"] >= len(frames):
                if enemy["state"] in ["hurt", "attack", "fire_attack"]:
                    enemy["state"] = "idle"
                    enemy["frame_index"] = 0
                elif enemy["state"] == "death":
                    enemy["frame_index"] = len(frames) - 1
                else:
                    enemy["frame_index"] = 0

    return False

def get_enemy_frames(enemy):
    frames = demon_frames if enemy["type"] == "demon" else dragon_frames
    return frames.get(enemy["state"], frames["idle"])

def get_active_enemies(current_room):
    active = []
    for enemy in enemies:
        if not enemy["active"]:
            continue

        if current_room == "room1" and enemy["type"] == "demon":
            active.append(enemy)
        elif current_room == "room2" and enemy["type"] == "dragon":
            active.append(enemy)

    return active

def draw_all_enemies(screen, current_room, show_hitboxes=False):
    for enemy in get_active_enemies(current_room):
        frames = get_enemy_frames(enemy)

        if not frames:
            continue  # skip if no frames loaded

        enemy["frame_index"] %= len(frames)

        image = frames[enemy["frame_index"]]

        if enemy["facing"] == -1:
            image = pygame.transform.flip(image, True, False)

        rect = image.get_rect(center=enemy["rect"].center)
        screen.blit(image, rect)

        if show_hitboxes:
            pygame.draw.rect(screen, (255, 0, 0), enemy["rect"], 2)

def check_enemy_damage_to_player(enemy, player_rect, invincible):
    if invincible:
        return 0

    if enemy["state"] in ["attack", "fire_attack"]:
        if enemy["rect"].colliderect(player_rect):
            if not enemy["has_hit"]:
                enemy["has_hit"] = True
                return 1  # damage

    return 0