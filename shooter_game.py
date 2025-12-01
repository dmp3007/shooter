from pygame import *
from random import randint
from time import time as timer
font.init()
#подключить возможности текста


#создай окно игры
window = display.set_mode((700, 500))
display.set_caption('Шутер')
background = transform.scale(image.load('wallpaper.JPG'), (700, 500))

#создать свою иконку в панели задач (СНИЗУ!)
icon = image.load('ico.png')  # Твоя иконка
display.set_icon(icon)



mixer.init()
mixer.music.load('sound_shoot.mp3') #тут вставить фоновую музыку
#подключить музыку на фон 
mixer.music.set_volume(0.1) #1 - макс, 0 - выкл
#устанавливаем громкость
mixer.music.play()
#начать проигрывание фоновой музыки
# kick = mixer.Sound('.ogg') #тут при проигрыше
# money = mixer.Sound('.ogg') #тут при победе
#загрузить звук для разового вопроизведения
#воспроизвести звук
fire_sound = mixer.Sound('fire.ogg')
fire_sound.set_volume(0.1)

font_win = font.SysFont('Arial', 70)
font_standart = font.SysFont('Arial', 30)
#установить шрифт/размер 70. Создали обьект Font с такими параметрами


class  GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed, wit, height):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (wit, height))
        #
        self.speed = player_speed
        self.rect = self.image.get_rect() 
        #прямоугольник на котором картинка = получаем ее координаты  
        self.rect.x = player_x #получаем координату х
        self.rect.y = player_y #по y соответственно
    def reset(self):
    #отрисовываем картинку в ее координатах (которые задали)
        window.blit(self.image, (self.rect.x, self.rect.y))

#делаем класс-наследник от основы, в него мы запихиваем метод с управлением

class Player(GameSprite):
    def update(self):
        keys_pressed = key.get_pressed()
        #прописали для первого спрайта
        # if keys_pressed[K_w] and self.rect.y > 0:
        #     self.rect.y -= self.speed
        # if keys_pressed[K_s] and self.rect.y < 400:
        #     self.rect.y += self.speed
        if keys_pressed[K_a] and self.rect.x > 0:
            self.rect.x -= self.speed
        if keys_pressed[K_d] and self.rect.x < 620:
            self.rect.x += self.speed
        #обработали нажатия пользователя c условием что они не выходят из поля зрения
    def shoot(self):
        bullet = Bullet('bullet.png', self.rect.centerx, self.rect.top, -10, 20, 15)
        #                            центр по х,         Верхняя часть спрайта игрока
        bullets.add(bullet)
    
class Enemy(GameSprite):
    def update(self):
        global count_fly
        self.rect.y += self.speed
        if self.rect.y >= 500:
            count_fly += 1
            x_en = randint(0, 600)
            self.rect.x = x_en
            self.rect.y = -100
            
class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y <= -50:
            self.kill()

class Comet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y >= 500:
            x_en = randint(0, 600)
            self.rect.x = x_en
            self.rect.y = -100


clock = time.Clock()
FPS = 60
#задали частоту кадров
#     clock.tick(FPS) в конце также

main_char = Player('simlpe.png', 10, 410, 5, 80, 90)

enemyes = sprite.Group()
for name in range(5):
    enemy1 = Enemy('shoot.png', randint(0, 600), -100, randint(1, 3), 90, 90)
    enemyes.add(enemy1)

comets = sprite.Group()
for name in range(3):
    invisible = Comet('muha.png', randint(0, 600), -100, randint(2, 5), 80, 80)
    comets.add(invisible)

bullets = sprite.Group()



#создали спрайты
finish = 0
count_fly = 0 #пролетевших
count_shooted = 0

count_fire = 0 #колво выстреленных
rel_time = False #Включение перезарядки
game = True
while game == True:
    
    for e in event.get():
    #       список всего-всего что нажал пользователь
        if e.type == QUIT:
            game = False
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                if count_fire <= 5 and rel_time == False:
                    count_fire += 1
                    main_char.shoot()
                    fire_sound.play()
                if count_fire > 5 and rel_time == False:
                    rel_time = True
                    start_rel = timer()
                    #узнали время когда начали перезаряжаться


            
    #ВЫХОД       1  - True
    if finish != 1:
        window.blit(background, (0, 0))
    
        main_char.update()
        main_char.reset()
        enemyes.update()
        bullets.update()
        comets.update()
        #перемещение группы спрайтов по алг. в update()
        enemyes.draw(window)
        bullets.draw(window)
        comets.draw(window)
        #обновление положения

        if rel_time == True:
            now_time = timer()
            if now_time-start_rel < 3:
                label_rel = font_standart.render('Перезарядка через:' + str(3 - int(now_time-start_rel)), True, (250, 70, 20))
                #                               текст    ,чтобы меньше пикселизация, (цвет RGB)
                window.blit(label_rel, (200, 460)) 
            else:
                count_fire = 0 
                rel_time = False


        fly_away = font_standart.render('Пропущено:' + str(count_fly), True, (250, 20, 20))
        #                               текст    ,чтобы меньше пикселизация, (цвет RGB)
        window.blit(fly_away, (20, 20))
        got_shooted = font_standart.render('Подстрелено:' + str(count_shooted), True, (20, 250, 20))
        #                                  текст    ,чтобы меньше пикселизация, (цвет RGB)
        window.blit(got_shooted, (20, 50))
        collides = sprite.groupcollide(enemyes, bullets, True, True)
        #сохраняем возможные столкновения двух групп, унинчтожение врагов, пуль
        for i in collides:
            count_shooted += 1
            enemy1 = Enemy('shoot.png', randint(0, 600), -100, randint(1, 3), 90, 90)
            enemyes.add(enemy1)

        if sprite.spritecollide(main_char, comets, False):
        #проверка столкнулись ли эти 2 груп.спрайта, нужно ли удалить столкнувшихся монстров
        #Возврат списка спрайтов столкнувшихся
            finish = True
            lose = font_win.render('Вы проиграли', True, (250, 20, 20))
            window.blit(lose, (200, 200))


        if sprite.spritecollide(main_char, enemyes, False):
        #проверка столкнулись ли эти 2 груп.спрайта, нужно ли удалить столкнувшихся монстров
        #Возврат списка спрайтов столкнувшихся
            finish = True
            lose = font_win.render('Вы проиграли', True, (250, 20, 20))
            window.blit(lose, (200, 200))
        if count_shooted > 10:
            finish = True
            win = font_win.render('Вы победили', True, (20, 250, 20))
            window.blit(win, (200, 200))
    clock.tick(FPS)
    display.update()
    #на каждом while отрисовываем заного содержимое окна



#установить pyinstaller от 28.11.2025

#pip list в терминале - показывает все модули/плагины и т.п.
#pip - пакетный менеджер. install - устанавливаем что? название чего

#Если хочешь сделать исполняемым файлом написанное на pygame - проверяй 
#font_win = font.Font(None, 70) изменяется на font_win = font.SysFont('Arial', 70)
#далее:
#