import pygame

def load_effect(folder, count, size):
    frames = []
    for i in range(1, count + 1):
        img = pygame.image.load(f"{folder}/{i}.png").convert_alpha()
        img = pygame.transform.scale(img, size)
        frames.append(img)
    return frames