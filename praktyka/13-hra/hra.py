"""Робота 13: заготовка гри. Цикл кадрів уже крутиться — додайте гравця, ворога, зіткнення й рахунок.

Потрібен pygame-ce:  python -m pip install pygame-ce
Запуск:     python praktyka/13-hra/hra.py
Перевірка:  python praktyka/13-hra/perevir.py
"""
import random
import pygame

SHYRYNA, VYSOTA = 640, 480

pygame.init()
ekran = pygame.display.set_mode((SHYRYNA, VYSOTA))
pygame.display.set_caption("Моя гра")
hodynnyk = pygame.time.Clock()
shryft = pygame.font.SysFont("arial", 24)

gravets = pygame.Rect(300, 420, 60, 20)
shvydkist_gravtsia = 6

moneta = pygame.Rect(random.randint(0, SHYRYNA - 20), 0, 20, 20)
shvydkist_monety = 3

rakhunok = 0
zhyttia = 3

pratsiuie = True
while pratsiuie:
    # 1. ввід
    for podiia in pygame.event.get():
        if podiia.type == pygame.QUIT:
            pratsiuie = False
    klavishi = pygame.key.get_pressed()
    if zhyttia > 0:
        if klavishi[pygame.K_LEFT] or klavishi[pygame.K_a]:
            gravets.x -= shvydkist_gravtsia
        if klavishi[pygame.K_RIGHT] or klavishi[pygame.K_d]:
            gravets.x += shvydkist_gravtsia
    elif klavishi[pygame.K_r]:
        rakhunok = 0
        zhyttia = 3
        shvydkist_monety = 3
        moneta.topleft = (random.randint(0, SHYRYNA - 20), 0)

    # 2. оновити стан: рух обʼєкта, межі екрана, зіткнення й наслідок
    gravets.clamp_ip(ekran.get_rect())

    if zhyttia > 0:
        moneta.y += shvydkist_monety

        if gravets.colliderect(moneta):
            rakhunok += 1
            moneta.topleft = (random.randint(0, SHYRYNA - 20), 0)
            if rakhunok % 5 == 0:
                shvydkist_monety += 1

        if moneta.top > VYSOTA:
            zhyttia -= 1
            moneta.topleft = (random.randint(0, SHYRYNA - 20), 0)

    # 3. намалювати кадр
    ekran.fill((30, 30, 40))
    pygame.draw.rect(ekran, (80, 200, 120), gravets)
    pygame.draw.ellipse(ekran, (240, 200, 40), moneta)
    ekran.blit(shryft.render(f"Рахунок: {rakhunok}   Життя: {zhyttia}", True, (255, 255, 255)), (10, 10))
    if zhyttia == 0:
        ekran.blit(shryft.render("Гру закінчено, R - заново", True, (255, 80, 80)), (190, 220))
    pygame.display.flip()

    # 4. темп
    hodynnyk.tick(60)

pygame.quit()
