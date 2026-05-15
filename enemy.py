import pygame
from pygame.sprite import Sprite
import random

class Enemy(Sprite):
    def __init__(self, game):
        super().__init__()
        self.screen = game.screen
        self.settings = game.settings
        self.image = pygame.image.load('image/enemy.png')
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, self.settings.screen_width - self.rect.width)
        self.rect.y = -self.rect.height
        self.y = float(self.rect.y)

    def update(self):
        self.y += self.settings.enemy_speed
        self.rect.y = self.y

    def blitme(self):
        self.screen.blit(self.image, self.rect)