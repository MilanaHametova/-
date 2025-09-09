from pygame import*
from random import randint

window = display.set_mode((700, 500))
display.set_caption("Шутер")
background = transform.scale(image.load("bg.jpg"), (700, 500))

mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()

FPS = 60
clock = time.Clock()

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (80, 65))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < 700 - 85:
            self.rect.x += self.speed
    def fire(self):
        bullet = Bullet("bullet.png", self.rect.centerx - 10, self.rect.top - 30, 15, 20, 30)
        bullets.add(bullet)

class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost
        if self.rect.y > 500:
            self.rect.y = -65
            self.rect.x = randint(5, 615)
            lost = lost + 1

class Asteroid(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y > 500:
            self.rect.y = -65
            self.rect.x = randint(5, 615)

class Bullet(GameSprite):
    def __init__(self, player_image, player_x, player_y, player_speed, width, height):
        super().__init__(player_image, player_x, player_y, player_speed)
        self.image = transform.scale(self.image,(width, height))
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y < 0:
            self.kill()

game = True
finish = False

lost = 0
hit = 0
font.init()
font1 = font.SysFont('Arial', 26)
font2 = font.SysFont('Arial', 66)

player = Player('rocket.png', 320, 420, 5)
monsters = sprite.Group()
bullets = sprite.Group()
for i in range(6):
    monster = Enemy('alien.png', randint(5,615), -65, randint(1, 3))
    monsters.add(monster)
asteroids = sprite.Group()
for i in range(2):
    asteroid = Enemy('asteroid.png', randint(5,615), -65, randint(1, 2))
    asteroids.add(asteroid)

text_final_win = font2.render("Победа", True, (50, 205, 50))
text_final_lose = font2.render("Проигрыш", True, (220, 20, 60))

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
        elif e.type == KEYDOWN and e.key == K_SPACE:
            player.fire()
    if finish != True:
        window.blit(background, (0, 0))

        if sprite.spritecollide(player, monsters, False):
            finish = True
            window.blit(text_final_lose, (230, 240))
        if sprite.spritecollide(player, asteroids, False):
            finish = True
            window.blit(text_final_lose, (230, 240))
        if hit >= 10:
            finish = True
            window.blit(text_final_win, (240, 240))
        if lost >= 3:
            finish = True
            window.blit(text_final_lose, (230, 240))

        text_lose = font1.render("Пропущено: " + str(lost), 1, (255, 255, 255))
        window.blit(text_lose, (2, 473))
        player.reset()
        player.update()
        monsters.draw(window)
        monsters.update()
        asteroids.draw(window)
        asteroids.update()
        bullets.draw(window)
        bullets.update()

        sprites_list = sprite.groupcollide(monsters, bullets, True, True)
        for element in sprites_list:
            hit += 1
            monster = Enemy('alien.png', randint(5,615), -65, randint(1, 3))
            monsters.add(monster)
        text_hit = font1.render("Счёт: " + str(hit), 1, (255, 255, 255))
        window.blit(text_hit, (2, 451))


    else:
        lost = 0
        hit = 0
        for monster in monsters:
            monster.kill()
        for asteroid in asteroids:
            asteroid.kill()
        
        for i in range(6):
            monster = Enemy('alien.png', randint(5,615), -65, randint(1, 3))
            monsters.add(monster)
        for i in range(2):
            asteroid = Enemy('asteroid.png', randint(5,615), -65, randint(1, 2))
            asteroids.add(asteroid)

        finish = False
        time.delay(5000)


    display.update()
    clock.tick(FPS)