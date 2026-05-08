import pygame

# Global variables for health bar
healthbar_x = 0
healthbar_y = 0
healthbar_w = 0
healthbar_h = 0
healthbar_hp = 0
healthbar_max = 0

def init_healthbar(x, y, w, h, max_health):
    global healthbar_x, healthbar_y, healthbar_w, healthbar_h, healthbar_max, healthbar_hp
    healthbar_x = x
    healthbar_y = y
    healthbar_w = w
    healthbar_h = h
    healthbar_max = max_health
    healthbar_hp = max_health

def set_health(amount):
    global healthbar_hp
    healthbar_hp = amount

def draw_healthbar(surface):
    ratio = healthbar_hp / healthbar_max
    # background
    pygame.draw.rect(surface, (100, 0, 0), (healthbar_x, healthbar_y, healthbar_w, healthbar_h))
    # current health
    pygame.draw.rect(surface, (0, 255, 0), (healthbar_x, healthbar_y, healthbar_w * ratio, healthbar_h))
    # border
    pygame.draw.rect(surface, (255, 255, 255), (healthbar_x, healthbar_y, healthbar_w, healthbar_h), 2)