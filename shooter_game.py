#Создай собственный Шутер!

from pygame import *
from random import randint
from time import time as timer

mixer.init()
font.init()

lost = 0
score = 0
live = 3
font2 = font.SysFont(None, 36)
font1 = font.SysFont(None, 50)

class GameSprite(sprite.Sprite):
    def __init__(self, image_player, player_speed, player_x, player_y, width, height):
        super().__init__()
        self.image = transform.scale(image.load(image_player), (width, height))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_a] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_d] and self.rect.x < 700 - 60:
            self.rect.x += self.speed
    
    def fire(self):
        bullet = Bullet("bullet.png", 30, self.rect.centerx, self.rect.top, 15, 20)
        bullets.add(bullet)

class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost
        if self.rect.y > 500:
            self.rect.x = randint(80, 700 - 80)
            self.rect.y = 0
            lost += 1

class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y < 0:
            self.kill()

window = display.set_mode((700, 500))
background = transform.scale(image.load("galaxy.jpg"), (700, 500))

music = mixer.music.load("space.ogg")
mixer.music.play()

sound_fire = mixer.Sound("fire.ogg")

player = Player("rocket.png", 5, 320, 400, 60, 95)

bullets = sprite.Group()

monsters = sprite.Group()
for i in range(5):
    monster = Enemy("ufo.png", randint(1, 3), randint(60, 640), -40, 70, 60)
    monsters.add(monster)
asteroids = sprite.Group()
for i in range(2):
    asteroid = Enemy("asteroid.png", randint(1, 2), randint(60, 640), -40, 70, 60)
    asteroids.add(asteroid)

win = font1.render("YOU WIN", 1, (255, 255, 100))
lose = font1.render("YOU LOSE", 1, (255, 0, 0))

game = True
finish = False
fire_score = 0
ral_time = False

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
        if e.type == KEYDOWN:
            if e.key == K_SPACE:
                if fire_score <= 6 and ral_time == False:
                    fire_score += 1
                    player.fire()
                    sound_fire.play()
                if fire_score > 6 and ral_time == False:
                    last_time = timer()
                    ral_time = True
    if finish != True:
        window.blit(background, (0, 0))
        player.reset()
        player.update()
        monsters.draw(window)
        monsters.update()
        # update()
        asteroids.draw(window)
        asteroids.update()
        bullets.draw(window)
        bullets.update()
        text_lose = font2.render("Пропущенно: " + str(lost), 1, (255, 255, 255))
        text_score = font2.render("Счёт: " + str(score), 1, (255, 255, 255))
        window.blit(text_score, (5, 5))
        window.blit(text_lose, (5, 40))
        if ral_time:
            now_time = timer()
            if now_time - last_time < 3:
                reload = font2.render("Wait! Reload...", 1, (150, 0, 0))
                window.blit(reload, (260, 460))
            else:
                fire_score = 0
                ral_time = False
        sprite_list = sprite.groupcollide(monsters, bullets, True, True)
        for i in sprite_list:
            score += 1
            monster = Enemy("ufo.png", randint(1, 3), randint(60, 640), -40, 70, 60)
            monsters.add(monster)
        if sprite.spritecollide(player, monsters, False) or sprite.spritecollide(player, asteroids, False):
            sprite.spritecollide(player, monsters, True)
            sprite.spritecollide(player, asteroids, True)
            live -= 1
        if live == 0 or lost >= 10:
            finish = True
            window.blit(lose, (200, 200))
        if score > 20:
            finish = True
            window.blit(win, (200, 200))
        if live == 3:
            live_clr = (0, 150, 0)
        if live == 2:
            live_clr = (150, 150, 0)
        if live == 1:
            live_clr = (150, 0, 0)
        text_live = font2.render(str(live), 1, live_clr)
        window.blit(text_live, (650, 10))
        display.update()
    else:
        finish = False
        score = 0
        lost = 0
        live = 3
        fire_score = 0
        for b in bullets:
            b.kill()
        for m in monsters:
            m.kill()
        for a in asteroids:
            a.kill()
        time.delay(3000)
        for i in range(5):
            monster = Enemy("ufo.png", randint(1, 3), randint(60, 640), -40, 70, 60)
            monsters.add(monster)
        asteroids = sprite.Group()
        for i in range(2):
            asteroid = Enemy("asteroid.png", randint(1, 2), randint(60, 640), -40, 70, 60)
            asteroids.add(asteroid)
    time.delay(50)