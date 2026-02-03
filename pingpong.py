from pygame import *

init()

win_width = 600
win_height = 400
window = display.set_mode((win_width, win_height))
display.set_caption("Ping Pong")

clock = time.Clock()

p1 = "g.png"
p2 = "b.png"
p3 = "ball.png"

background = transform.scale(image.load(p1), (win_width, win_height))

font1 = font.Font(None, 70)

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


class Player(GameSprite):
    def l(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 0:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < win_height - self.rect.height:
            self.rect.y += self.speed

    def r(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 0:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < win_height - self.rect.height:
            self.rect.y += self.speed


class Ball(GameSprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        super().__init__(player_image, player_x, player_y, size_x, size_y, player_speed)
        self.speed_x = player_speed
        self.speed_y = player_speed

    def update(self):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y


ld1 = Player(p2, 20, 150, 15, 80, 6)
ld2 = Player(p2, win_width-35, 150, 15, 80, 6)
ball = Ball(p3, win_width//2, win_height//2, 20, 20, 4)

finish = False
run = True

while run:
    for e in event.get():
        if e.type == QUIT:
            run = False

    window.blit(background, (0, 0))

    if not finish:
        ld1.l()
        ld2.r()
        ball.update()

        if ball.rect.y <= 0 or ball.rect.y >= win_height - ball.rect.height:
            ball.speed_y *= -1

        if sprite.collide_rect(ld1, ball) or sprite.collide_rect(ld2, ball):
            ball.speed_x *= -1

        if ball.rect.x < 0:
            finish = True
            lose_text = font1.render("P1 LOSE", True, (255, 0, 0))

        if ball.rect.x > win_width:
            finish = True
            lose_text = font1.render("P2 LOSE", True, (255, 0, 0))

        ld1.reset()
        ld2.reset()
        ball.reset()

    else:
        window.blit(lose_text, (200, 170))

    display.update()
    clock.tick(60)
