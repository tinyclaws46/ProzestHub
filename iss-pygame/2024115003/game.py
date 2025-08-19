import pygame
import random

pygame.init()

WIDTH = 600
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))

clock = pygame.time.Clock()

phineas_image = pygame.image.load("assets/images/phineas_flipped.png")
isabella_image = pygame.image.load("assets/images/isabella.png")
background_image = pygame.image.load("assets/images/background.png")

isabella_image = pygame.transform.scale(isabella_image, (180, 320))

p_width = phineas_image.get_width()
p_height = phineas_image.get_height()
i_width = isabella_image.get_width()
i_height = isabella_image.get_height()

phineas_x = 50
phineas_y = HEIGHT - p_height
isabella_x = WIDTH - i_width - 50
isabella_y = HEIGHT - i_height

phineas_vx = 5
phineas_vy = 0
isabella_vx = 5
isabella_vy = 0

gravity = 500

green_rects = []
pink_rects = []
rain_texts = []

phineas_score = 0
isabella_score = 0

have_met = False
running = True

font = pygame.font.Font(None, 36)
rain_font = pygame.font.Font(None, 24)

while running:
    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_SPACE]:
        if phineas_y >= HEIGHT - p_height:
            phineas_vy = -400
    if keys[pygame.K_RIGHT]:
        phineas_x += phineas_vx
    if keys[pygame.K_LEFT]:
        phineas_x -= phineas_vx

    if keys[pygame.K_w]:
        if isabella_y >= HEIGHT - i_height:
            isabella_vy = -400
    if keys[pygame.K_d]:
        isabella_x += isabella_vx
    if keys[pygame.K_a]:
        isabella_x -= isabella_vx

    screen.blit(background_image, (0, 0))

    if random.randint(0, 2000) > 1897:
        green_rects.append(pygame.Rect(WIDTH, random.randint(0, HEIGHT - 100), 10, 100))

    if random.randint(0, 2000) > 1897:
        pink_rects.append(pygame.Rect(WIDTH, random.randint(0, HEIGHT - 100), 10, 100))

    for rect in green_rects[:]:
        pygame.draw.rect(screen, (0, 255, 0), rect)
        rect.x -= 5
        if pygame.Rect(phineas_x, phineas_y, p_width, p_height).colliderect(rect):
            green_rects.remove(rect)
            phineas_score += 1

    for rect in pink_rects[:]:
        pygame.draw.rect(screen, (255, 105, 180), rect)
        rect.x -= 5
        if pygame.Rect(isabella_x, isabella_y, i_width, i_height).colliderect(rect):
            pink_rects.remove(rect)
            isabella_score += 1

    phineas_vy += gravity * dt
    isabella_vy += gravity * dt
    phineas_y += phineas_vy * dt
    isabella_y += isabella_vy * dt

    if phineas_y > HEIGHT - p_height:
        phineas_y = HEIGHT - p_height
        phineas_vy = 0
    if isabella_y > HEIGHT - i_height:
        isabella_y = HEIGHT - i_height
        isabella_vy = 0

    screen.blit(phineas_image, (phineas_x, phineas_y))
    screen.blit(isabella_image, (isabella_x, isabella_y))

    phineas_rect = pygame.Rect(phineas_x, phineas_y, p_width, p_height)
    isabella_rect = pygame.Rect(isabella_x, isabella_y, i_width, i_height)
    if phineas_rect.colliderect(isabella_rect):
        if not have_met:
            for _ in range(5):
                rain_texts.append({'x': random.randint(0, WIDTH - 100), 'y': 0})
            have_met = True
    else:
        have_met = False

    for text in rain_texts[:]:
        rain_surface = rain_font.render("waah! kya ladka hai", True, (255, 0, 0))
        screen.blit(rain_surface, (text['x'], text['y']))
        text['y'] += 1
        if text['y'] > HEIGHT:
            rain_texts.remove(text)

    score_text = font.render(f"Phineas Score: {phineas_score}  Isabella Score: {isabella_score}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

    pygame.display.flip()

print(f"Phineas Score: {phineas_score}, Isabella Score: {isabella_score}")

pygame.quit()
