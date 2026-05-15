import pygame

class Scoreboard:

    def __init__(self,game):
        self.screen=game.screen
        self.screen_rect=self.screen.get_rect()
        self.settings=game.settings
        self.text_color=(250,250,250)
        self.font=pygame.font.SysFont(None,48)
        self.score=0
        self.prep_score()

    def prep_score(self):
        score_str=str(self.score)
        self.score_image=self.font.render(score_str,True,self.text_color,self.settings.bg_color)

        self.score_rect=self.score_image.get_rect()
        self.score_rect.right=self.screen_rect.right-20
        self.score_rect.top=20

    def show_score(self):
        self.screen.blit(self.score_image,self.score_rect)