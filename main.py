from pygame import*
from random import randint
from time import sleep
font.init()

WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 255, 255)

window = display.set_mode((700, 500))
display.set_caption('Pin-Pong')
window.fill(BLUE)


clock = time.Clock()
FPS = 60

corner_y = 0


class GameSprite(sprite.Sprite):
    def __init__(self, player_image, speed, x, y, width, height):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (width, height))
        self.speed = speed
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.width = width

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Rocket_1(GameSprite):

    def update(self):
        key_pressed = key.get_pressed()

        if key_pressed[K_w] and self.rect.y > 5:
            self.rect.y -= self.speed
        if key_pressed[K_s] and self.rect.y < 395:
            self.rect.y += self.speed

class Rocket_2(GameSprite):
    def update(self):
        key_pressed = key.get_pressed()

        if key_pressed[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if key_pressed[K_DOWN] and self.rect.y < 395:
            self.rect.y += self.speed




Rocket_1 = Rocket_1('rocket.png', 5, 25, 200, 20, 100)
Rocket_2 = Rocket_2('rocket.png', 5, 655, 200, 20, 100)
Ball = GameSprite('мячик.png', 10, 250, 250, 25, 25)

x = 3
y = 3

txt_1 = font.SysFont('comicsans', 40).render('Победил 2', True, (0,0,0))
txt_2 = font.SysFont('comicsans', 40).render('Победил 1', True, (0,0,0))


count_1 = 0
count_2 = 0

finish = True
running = True
while running:
    window.fill(BLUE)

    for _ in event.get():
        if _.type == QUIT:
            running = False

    if finish == True:
        txt_count_1 = font.SysFont('comicsans', 40).render(str(count_1), True, (0,0,0))
        txt_count_2 = font.SysFont('comicsans', 40).render(str(count_2), True, (0,0,0))
        txt_player_1 = font.SysFont('comicsans', 40).render('Игрок 1', True, (0,0,0))
        txt_player_2 = font.SysFont('comicsans', 40).render('Игрок 2', True, (0,0,0))
        window.blit(txt_count_1, (380, 20))
        window.blit(txt_count_2, (300, 20))
        window.blit(txt_player_1, (50, 20))
        window.blit(txt_player_2, (500, 20))

        Rocket_1.update()
        Rocket_2.update()
        Ball.rect.x += x
        Ball.rect.y += y

        if Ball.rect.y > 500 - Ball.width or Ball.rect.y < 0:
            y *= -1

        if sprite.collide_rect(Rocket_1, Ball) or sprite.collide_rect(Rocket_2, Ball):
            x *= -1
            y *= 1

        Rocket_1.reset()
        Rocket_2.reset()
        Ball.reset()

        y_1 = 0
        y_2 = 10
        for i in range(0,28):
            draw.line(window, (0,0,0), (350, y_1), (350, y_2), 3)
            y_1 += 20
            y_2 += 20

        draw.circle(window, (0,0,0), (350, 250), 100, 3)

        if Ball.rect.x < 0 :
            Ball.rect.x = randint(100, 400)
            Ball.rect.y = randint(100, 400)
            count_2 += 1
            window.blit(txt_count_2, (300, 20))
            if count_2 >= 3:
                window.blit(txt_1, (200, 300))
                running = False
            
            

        if Ball.rect.x > 700 - Ball.width:
            Ball.rect.x = randint(100, 400)
            Ball.rect.y = randint(100, 400)
            count_1 += 1
            window.blit(txt_count_1, (400, 20))
            if count_1 >= 3:
                window.blit(txt_2, (200, 300))
                running = False



    clock.tick(FPS)
    display.update()
display.update()
sleep(2)







