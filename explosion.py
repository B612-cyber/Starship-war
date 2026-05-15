import pygame
from pygame.sprite import Sprite

class Explosion(Sprite):
    
    def __init__(self,game,x,y):
        super().__init__()
        self.screen = game.screen
        self.image = pygame.image.load('image/boom.png')
        self.rect = self.image.get_rect(center=(x,y))
        self.boom_sound=pygame.mixer.Sound('sound/boom_sound.mp3')
        self.duration = 20
        self.timer = 0

    def update(self):
        self.timer += 1
        if self.timer >= self.duration:
            self.kill()

    def blitme(self):
        self.screen.blit(self.image,self.rect)
        
