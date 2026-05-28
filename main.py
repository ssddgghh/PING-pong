from pygame import *
from random import randint
# подгружаем отдельно функции для работы со шрифтом
font.init()
font1 = font.Font(None, 80)
win = font1.render('YOU WIN!', True, (255, 255, 255))
lose = font1.render('YOU LOSE!', True, (180, 0, 0))

font2 = font.SysFont('Arial', 36)

mixer.init()

score = 0
goal = 30
lost = 0
max_lost = 3
crit = 2

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        sprite.Sprite.__init__(self)

        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed

        # каждый спрайт должен хранить свойство rect - прямоугольник, в который он вписан
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
 
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update1(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 0:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < 400:
            self.rect.y += self.speed
    def update2(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 0:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < 400:
            self.rect.y += self.speed


win_width = 700
win_height = 500
display.set_caption("PING pong")
window = display.set_mode((win_width, win_height))
 
# создаем спрайты
rocket1 = Player('wall.png', 10, 250, 20, 75, 15)
rocket2 = Player('wall.png', 650, 250, 20, 75, 15)
ball = GameSprite('ball.png', 350, 250, 20, 20, 10)

speed_x = 8
speed_y = 8
finish = False
run = True
while run:
    for e in event.get():
        if e.type == QUIT:
            run = False

    if not finish:
        if ball.rect.y < 0 or ball.rect.y > 480:
            speed_y *= -1
        if sprite.collide_rect(ball, rocket1) or sprite.collide_rect(ball, rocket2):
            speed_x *= -1
        ball.rect.x += speed_x
        ball.rect.y += speed_y
        rocket1.update1()
        rocket2.update2()
        ball.update()
        rocket1.reset()
        rocket2.reset()
        ball.reset()
    display.update()
    window.fill((120, 120, 255))
    # цикл срабатывает каждую 0.05 секунд
    time.delay(50)