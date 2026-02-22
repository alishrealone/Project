import pygame
import random

# Initialize pygame
pygame.init()

# Screen size
WIDTH = 400
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird (Simple)")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 30)

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 150, 255)
GREEN = (0, 200, 0)
RED = (255, 0, 0)

# Bird
bird_x = 50
bird_y = 300
bird_radius = 15
gravity = 0.5
bird_velocity = 0
jump = -8

# Pipes
pipe_width = 60
pipe_gap = 150
pipe_x = WIDTH
pipe_height = random.randint(150, 400)
pipe_speed = 3

score = 0
game_over = False

def draw_bird(x, y):
    pygame.draw.circle(screen, BLUE, (int(x), int(y)), bird_radius)

def draw_pipe(x, height):
    top_pipe = pygame.Rect(x, 0, pipe_width, height)
    bottom_pipe = pygame.Rect(x, height + pipe_gap, pipe_width, HEIGHT)
    pygame.draw.rect(screen, GREEN, top_pipe)
    pygame.draw.rect(screen, GREEN, bottom_pipe)
    return top_pipe, bottom_pipe

running = True
while running:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not game_over:
                bird_velocity = jump
            if event.key == pygame.K_r and game_over:
                bird_y = 300
                bird_velocity = 0
                pipe_x = WIDTH
                pipe_height = random.randint(150, 400)
                score = 0
                game_over = False

    if not game_over:
        # Bird movement
        bird_velocity += gravity
        bird_y += bird_velocity

        # Pipe movement
        pipe_x -= pipe_speed
        if pipe_x < -pipe_width:
            pipe_x = WIDTH
            pipe_height = random.randint(150, 400)
            score += 1

        top_pipe, bottom_pipe = draw_pipe(pipe_x, pipe_height)

        # Collision
        bird_rect = pygame.Rect(bird_x - bird_radius, bird_y - bird_radius,
                                 bird_radius*2, bird_radius*2)

        if bird_rect.colliderect(top_pipe) or bird_rect.colliderect(bottom_pipe):
            game_over = True

        if bird_y < 0 or bird_y > HEIGHT:
            game_over = True

    draw_bird(bird_x, bird_y)

    # Score
    score_text = font.render("Score: " + str(score), True, RED)
    screen.blit(score_text, (10, 10))

    if game_over:
        over_text = font.render("Game Over! Press R", True, RED)
        screen.blit(over_text, (80, 250))

    pygame.display.update()
    clock.tick(60)

pygame.quit()