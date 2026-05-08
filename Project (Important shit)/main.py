import pygame
import sys
from map_system import (load_map_assets, set_current_map, draw_background,
                        draw_tiles, draw_objects,
                        handle_horizontal_collision, handle_vertical_collision)
from healthbar import init_healthbar, set_health, draw_healthbar
from effects import load_effect
from enemies import (set_enemy_sounds, load_enemy_animations, spawn_enemies, update_enemy, 
                   draw_all_enemies, check_enemy_damage_to_player, get_active_enemies)

pygame.init()
#Load music + sound effects
pygame.mixer.music.load("assets/music+soundeffects/music/wandering_woodlands.mp3")
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)

enemy_death_sound = pygame.mixer.Sound(
    "assets/music+soundeffects/soundeffects/wolf_monster.mp3"
)
enemy_death_sound.set_volume(0.7)
set_enemy_sounds(enemy_death_sound) 

screen = pygame.display.set_mode((1920, 1080), pygame.NOFRAME)
clock = pygame.time.Clock()

#Debug flag
show_hitboxes = False

#Load map assets and set initial room
load_map_assets()
set_current_map("room1")

#Load enemy animations and spawn enemies
load_enemy_animations()
spawn_enemies()

#Load animations
def load_animation(folder, name, count, size):
    frames = []
    for i in range(1, count + 1):
        img = pygame.image.load(f"{folder}/{name} ({i}).png").convert_alpha()
        img = pygame.transform.scale(img, size)
        frames.append(img)
    return frames

slash_frames = load_effect("assets/effects", 10, (250, 150))
SIZE = (80, 80)

animations = {
    "idle": load_animation("assets/player", "Idle", 10, SIZE),
    "run": load_animation("assets/player", "Run", 10, SIZE),
    "attack": load_animation("assets/player", "Attack", 10, SIZE),
    "jumpattack": load_animation("assets/player", "JumpAttack", 10, SIZE),
    "dead": load_animation("assets/player", "Dead", 10, SIZE),
}

#Player rect
player = pygame.Rect(300, 400, 60, 65)

#Physics variables
vel_x = 0
vel_y = 0
speed = 4
jump_power = -12
gravity = 0.6
on_ground = False

#Attack effect
attack_effect = pygame.Surface((120, 80), pygame.SRCALPHA)

#Dash variables
dash_speed = 12
dashing = False
dash_timer = 0
dash_duration = 10
dash_cooldown = 30
dash_cooldown_timer = 0
dash_dir = 1

#Slash variables
slash_index = 0
slash_timer = 0
slash_speed = 2

#Invincibility
invincible = False
invincible_timer = 0

#Player stats
player_health = 10
max_health = 10

facing = 1
attacking = False
attack_timer = 0
attack_duration = 20
attack_rect = pygame.Rect(0, 0, 100, 100)
attack_cooldown = 0

#Animation control
state = "idle"
frame_index = 0
frame_timer = 0
animation_speed = 5

#Health bar
init_healthbar(200, 900, 300, 40, max_health)
set_health(player_health)

#Transition stuff
current_room = "room1"
target_room = None
transitioning = False
transition_alpha = 0
transition_dir = 0
transition_lock = 0

#Font for debug info
debug_font = pygame.font.Font(None, 24)

#Game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_F3:  # Press F3 to toggle hitboxes
                show_hitboxes = not show_hitboxes
                print(f"Debug hitboxes: {'ON' if show_hitboxes else 'OFF'}")

    keys = pygame.key.get_pressed()

    #Movement input
    if state != "dead":
    #Movement input
        if not dashing:
            vel_x = 0
            if keys[pygame.K_a]:
                vel_x = -speed
                facing = -1
            if keys[pygame.K_d]:
                vel_x = speed
                facing = 1

    #Jump
            if keys[pygame.K_SPACE] and on_ground:
                vel_y = jump_power
                on_ground = False

    #Attack input
            if keys[pygame.K_j] and not attacking and attack_cooldown == 0:
                attacking = True
                attack_timer = attack_duration
                slash_index = 0
                attack_cooldown = 15

    #Dash
            if keys[pygame.K_LSHIFT] and dash_cooldown_timer == 0:
                dashing = True
                dash_timer = dash_duration
                dash_cooldown_timer = dash_cooldown
                dash_dir = facing
                invincible = True
                invincible_timer = dash_duration

    #Gravity
    vel_y += gravity

    #Dash logic
    if dashing:
        vel_x = dash_dir * dash_speed
        dash_timer -= 1
        if dash_timer <= 0:
            dashing = False

    #Collisions
    player = handle_horizontal_collision(player, vel_x)
    player, vel_y, on_ground = handle_vertical_collision(player, vel_y)

    #Update enemies and check damage to player
    active_enemies = get_active_enemies(current_room)

    is_hitting = attacking and 3 <= slash_index <= 6

    for enemy in active_enemies:
        update_enemy(enemy, player, current_room, is_hitting, attack_rect, 5)

        damage = check_enemy_damage_to_player(enemy, player, invincible)
        if damage > 0:
            player_health -= damage
            invincible = True
            invincible_timer = 30
            set_health(player_health)

            if player_health <= 0:
                player_health = 0
                state = "dead"

    #Room transitions
    screen_w = screen.get_width()
    if transition_lock > 0:
        transition_lock -= 1

    if not transitioning and transition_lock == 0:
        if player.right >= screen_w and vel_x > 0:
            if current_room == "room1":
                target_room = "room2"
                transitioning = True
                transition_dir = 1
                player.right = screen_w
        elif player.left <= 0 and vel_x < 0:
            if current_room == "room2":
                target_room = "room1"
                transitioning = True
                transition_dir = -1
                player.left = 0

    #Clamp player to screen edges
    if player.left < 0:
        player.left = 0
    if player.right > screen_w:
        player.right = screen_w

    #Transition effect
    if transitioning:
        transition_alpha += 15
        if transition_alpha >= 255:
            current_room = target_room
            set_current_map(current_room)
            if transition_dir == 1:
                player.left = 50
            else:
                player.right = screen_w - 50
            transition_alpha = 0
            transitioning = False
            transition_lock = 20

    #Animation frame update
    frame_timer += 1
    if frame_timer >= animation_speed:
        frame_timer = 0
        frame_index += 1
        if frame_index >= len(animations[state]):
            if state == "dead":
                frame_index = len(animations[state]) - 1
            else:
                frame_index = 0
                if state in ["attack", "jumpattack"]:
                    attacking = False

    current_image = animations[state][frame_index]

    #Slash effect update
    if attacking:
        slash_timer += 1
        if slash_timer >= slash_speed:
            slash_timer = 0
            slash_index += 1
            if slash_index >= len(slash_frames):
                slash_index = len(slash_frames) - 1

    #State machine
    if state != "dead":
        if attacking:
            state = "jumpattack" if not on_ground else "attack"
        elif not on_ground:
            state = "jumpattack"
        elif vel_x != 0:
            state = "run"
        else:
            state = "idle"
    if state == "dead":
        vel_x = 0
        vel_y = 0

    #Flip image if facing left
    if facing == -1:
        current_image = pygame.transform.flip(current_image, True, False)

    #Hitbox
    if is_hitting:
        attack_rect.width = 150
        attack_rect.height = 100

        if facing == 1:
            attack_rect.topleft = (player.right, player.top)
        else:
            attack_rect.topright = (player.left, player.top)
    else:
        attack_rect.width = 0
        attack_rect.height = 0

    #Slash visual
    if attacking:
        current_slash = slash_frames[slash_index]

        if facing == 1:
            slash_pos = (player.right - 70, player.centery - 60)
        else:
            current_slash = pygame.transform.flip(current_slash, True, False)
            slash_pos = (player.left - 185, player.centery - 60)

    #Dash cooldown
    if dash_cooldown_timer > 0:
        dash_cooldown_timer -= 1

    #Attack cooldown
    if attack_cooldown > 0:
        attack_cooldown -= 1
    #Invincibility timer
    if invincible:
        invincible_timer -= 1
        if invincible_timer <= 0:
            invincible = False

    #Drawing
    draw_background(screen)
    draw_tiles(screen)
    draw_objects(screen)
    
    #Draw enemies
    draw_all_enemies(screen, current_room, show_hitboxes)

    image_rect = current_image.get_rect(center=player.center)
    screen.blit(current_image, image_rect)

    #Draw debug hitboxes
    if show_hitboxes:
        # Draw player hitbox
        pygame.draw.rect(screen, (0, 255, 255), player, 2)
        
        # Draw attack hitbox (if attacking and active)
        if attacking and 3 <= slash_index <= 6:
            pygame.draw.rect(screen, (255, 0, 255), attack_rect, 2)
        
        # Draw debug info
        debug_text = [
            f"DEBUG MODE - Hitboxes: ON",
            f"Player Health: {player_health}/{max_health}",
            f"Player Pos: ({player.x}, {player.y})",
            f"Room: {current_room}",
            f"Invincible: {invincible}",
            f"Enemies in room: {len(get_active_enemies(current_room))}"
        ]
        
        #Add enemy info
        y_offset = 10
        for text in debug_text:
            text_surface = debug_font.render(text, True, (255, 255, 0))
            screen.blit(text_surface, (10, y_offset))
            y_offset += 25
        
        # Show FPS
        fps = int(clock.get_fps())
        fps_text = debug_font.render(f"FPS: {fps}", True, (255, 255, 0))
        screen.blit(fps_text, (10, screen.get_height() - 30))

    #Draw attack effects
    if attacking:
        screen.blit(current_slash, slash_pos)

    #Fade transition
    if transitioning:
        fade = pygame.Surface(screen.get_size())
        fade.fill((0, 0, 0))
        fade.set_alpha(transition_alpha)
        screen.blit(fade, (0, 0))

    # Health bar
    set_health(player_health)
    draw_healthbar(screen)

    # Adjust music volume on death
    if state == "dead":
        pygame.mixer.music.set_volume(0.2)

    
    pygame.display.flip()
    clock.tick(60)

# Credits (keep as comments)
# https://www.gameart2d.com/the-knight-free-sprites.html
# https://craftpix.net/freebies/free-slash-sprite-cartoon-effects/
# https://free-game-assets.itch.io/free-monster-sprites-pixel-art
#https://opengameart.org/content/wolf-monster-sound
#https://opengameart.org/content/fantasy-song-pack-volume-1