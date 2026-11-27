#создай игру "Лабирин!
from pygame import *



class GameMahlukKain(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__()

        self.image = transform.scale(image.load(player_image), (65, 65))
        self.speed = player_speed

        self.rect = self.image.get_rect()                                
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
            
class Player(GameMahlukKain):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < win_height - 80:
            self.rect.y += self.speed

class Enemy(GameMahlukKain):
    def update(self):
        if self.rect.x <= 470:
            self.direction = "right"
        if self.rect.x >= win_width - 85:
            self.direction = "left"

        if self.direction == "left":
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed

class Wally(sprite.Sprite):
    def __init__(self, color_1, color_2, color_3, wall_x, wall_y, wall_width, wall_height):
        super().__init__()
        self.color_1 = color_1
        self.color_2 = color_2
        self.color_3 = color_3
        self.width = wall_width
        self.height = wall_height
        self.image = Surface((self.width, self.height))
        self.image.fill((color_1, color_2, color_3))
        self.rect = self.image.get_rect()
        self.rect.x = wall_x
        self.rect.y = wall_y
    def draw_wall(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

win_width = 700
win_height = 500
window = display.set_mode((win_width, win_height))
display.set_caption("Maze")
background = transform.scale(image.load("background.jpg"), (win_width, win_height))

packman = Player('hero.png', 5, win_height - 80, 5)
monster = Enemy('cyborg.png', win_width - 80, 280, 2)
final = GameMahlukKain('treasure.png', win_width - 120, win_height - 80, 0)

font.init()
font = font.Font(None, 70)
lose = font.render('L FOR YOU!!', True, (180, 0, 0))
win = font.render('W FOR YOU!!', True,(255, 205, 3))

#                        x   y    w    h
w1 = Wally(30, 100, 39, 0, 400, 200, 10)
w2 = Wally(30, 100, 39, 300, 280, 10, 300)
w3 = Wally(30, 100, 39, 150, 280, 300, 10)
w4 = Wally(30, 100, 39, 0, 170, 300, 10)
w5 = Wally(30, 100, 39, 300, 170, 10, 200)

game = True
finish = False
clock = time.Clock()
FPS = 60

mixer.init()
mixer.music.load('jungles.ogg')
mixer.music.play()
kick = mixer.Sound('kick.ogg')

while game:
    for e in event.get():
        if e.type ==QUIT:
            game = False

        if finish != True:
            packman.update()
            monster.update()
            window.blit(background,(0, 0))
            packman.reset()
            monster.reset()
            final.reset()
            w1.draw_wall()
            w2.draw_wall()
            w3.draw_wall()
            w4.draw_wall()
            

            if sprite.collide_rect(packman, monster) or sprite.collide_rect (packman, w1) or sprite.collide_rect (packman, w2) or sprite.collide_rect (packman, w3):
                finish = True
                window.blit(lose, (200, 300))
                kick.play()  

            if sprite.collide_rect(packman, final): 
                finish = True
                window.blit(win, (200, 300))
                kick.play()

    display.update()
    clock.tick(FPS)










