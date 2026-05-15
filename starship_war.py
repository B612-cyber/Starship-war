import sys
import pygame
from settings import Settings
from ship import Ship
from bullets import Bullet
from enemy import Enemy
from explosion import Explosion
from scoreboard import Scoreboard

class Starship_war:
    def __init__(self):
        pygame.init()
        self.game_active=False
        self.game_over=False
        self.clock=pygame.time.Clock()
        self.settings=Settings()
        self.screen=pygame.display.set_mode((self.settings.screen_width,self.settings.screen_height))
        pygame.display.set_caption("Starship War")
        self.font=pygame.font.SysFont(None,48)
        self.ship=Ship(self)
        self.bullets=pygame.sprite.Group()
        self.enemies=pygame.sprite.Group()
        self.explosions=pygame.sprite.Group()
        self.fire_sound=pygame.mixer.Sound('sound/fire_sound.mp3')
        self.fail_sound=pygame.mixer.Sound('sound/fail.mp3')
        self.enemy_spawn_timer=0
        self.sb=Scoreboard(self)
        self.background=pygame.image.load('image/background.jpg')
        self.background=pygame.transform.scale(self.background,(self.settings.screen_width,self.settings.screen_height))
        self._create_play_button()
        

    def run_game(self):
        while True:
            self._check_events()
            if self.game_active:
                self.ship.update()
                self.boom()
                self.explosions.update()
                self._update_bullets()
                self._update_enemies()
                self._check_enemy_bottom()
            self._update_screen()
            self.clock.tick(60)
            

    def _check_events(self):
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                sys.exit()
            elif event.type==pygame.KEYDOWN:
                self._check_keydown_events(event)    
            elif event.type==pygame.KEYUP:
                self._check_keyup_events(event)
            elif event.type==pygame.MOUSEBUTTONDOWN:
                mouse_pos=pygame.mouse.get_pos()
                self._check_play_button(mouse_pos)    

    def _check_keydown_events(self,event):
        if event.key==pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key==pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key==pygame.K_q:
            sys.exit()
        elif event.key==pygame.K_SPACE:
            self.fire_bullet()

    def _check_keyup_events(self,event):
        if event.key==pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key==pygame.K_LEFT:
            self.ship.moving_left = False

    def _update_screen(self):
        if self.game_active:
            self.screen.blit(self.background,(0,0))
            self.ship.blitme()
            for bullet in self.bullets.sprites():
                bullet.blitme()
            for enemy in self.enemies.sprites():
                enemy.blitme()
            for explosion in self.explosions.sprites():
                explosion.blitme()
            self.sb.show_score()
        else:
            self.screen.fill((0,0,30))
            if self.game_over:
                game_over_text='Your final score:'
                game_over_image=self.font.render(game_over_text,True,(255,255,255))
                game_over_rect=game_over_image.get_rect()
                game_over_rect.centerx=self.screen.get_rect().centerx
                game_over_rect.bottom=self.play_button_rect.top-40
                self.screen.blit(game_over_image,game_over_rect)
                score_text=str(self.sb.score)
                score_image=self.font.render(score_text,True,(255,255,255))
                score_rect=score_image.get_rect()
                score_rect.centerx=self.screen.get_rect().centerx
                score_rect.top=game_over_rect.bottom+10
                self.screen.blit(score_image,score_rect)
            pygame.draw.rect(self.screen,self.play_button_color,self.play_button_rect)
            self.screen.blit(self.play_button_image,self.play_button_image_rect)
        pygame.display.flip() 
            
    def _update_enemies(self):
        self.enemies.update()
        self.enemy_spawn_timer += 1
        if self.enemy_spawn_timer >= self.settings.enemy_spawn_interval:
            new_enemy = Enemy(self)
            self.enemies.add(new_enemy)
            self.enemy_spawn_timer = 0
        for enemy in self.enemies.copy():
            if enemy.rect.top>=self.settings.screen_height:
                self.enemies.remove(enemy)

    def _update_bullets(self):
        self.bullets.update()

        for bullet in self.bullets.copy():
            if bullet.rect.bottom<=0:
                self.bullets.remove(bullet)
    
    def boom(self):
        collisions = pygame.sprite.groupcollide(self.bullets,self.enemies,True,True)
        if collisions:
            self.sb.score += self.settings.enemy_points
            self.sb.prep_score()
        for bullet,hit_enemies in collisions.items():
            for enemy in hit_enemies:
                explosion = Explosion(self,enemy.rect.centerx,enemy.rect.centery)
                self.explosions.add(explosion)
                explosion.boom_sound.play()

    def fire_bullet(self):
        if len(self.bullets)<self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)
            self.fire_sound.play()

    def _check_enemy_bottom(self):
        for enemy in self.enemies.sprites():
            if enemy.rect.bottom>=self.settings.screen_height:
                self.fail_sound.play()
                self.game_active=False
                self.game_over=True
                self.play_button_color=(255,0,0)
                self.play_button_text='Try Again'
                self.play_button_image=self.font.render(self.play_button_text,True,(255,255,255),self.play_button_color)
                self.play_button_image_rect=self.play_button_image.get_rect()
                self.play_button_image_rect.center=self.play_button_rect.center
                break
                
    def _create_play_button(self):
        self.play_button_rect=pygame.Rect(0,0,200,50)
        self.play_button_rect.center=self.screen.get_rect().center
        self.play_button_color=(0,255,0)
        self.play_button_text='Start Game'
        self.play_button_image=self.font.render(self.play_button_text,True,(255,255,255),self.play_button_color)
        self.play_button_image_rect=self.play_button_image.get_rect()
        self.play_button_image_rect.center=self.play_button_rect.center
        
    def _check_play_button(self,mouse_pos):
        if self.play_button_rect.collidepoint(mouse_pos) and not self.game_active:
            self.bullets.empty()
            self.enemies.empty()
            self.explosions.empty()
            self.ship.__init__(self)
            self.enemy_spawn_timer=0
            self.game_over=False
            self.sb.__init__(self)
            self.sb.show_score()
            self.play_button_color=(0,255,0)
            self.play_button_text='Start Game'
            self.play_button_image=self.font.render(self.play_button_text,True,(255,255,255),self.play_button_color)
            self.play_button_image_rect=self.play_button_image.get_rect()
            self.play_button_image_rect.center=self.play_button_rect.center
            self.game_active=True
                

    

if __name__=='__main__':
    sw=Starship_war()
    sw.run_game()