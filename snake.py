import pygame
from pygame.locals import *
import random

WINDOW_SIZE = (600, 600)
PIXEL_SIZE = 10

# Colisão entre objetos (verifica se as duas posições são iguais)
def collision(pos1, pos2):
    return pos1 == pos2

# Retorna True se a posição estiver fora do limite da tela
def off_limits(pos):
    return not (0 <= pos[0] < WINDOW_SIZE[0] and 0 <= pos[1] < WINDOW_SIZE[1])

# Retorna uma posição aleatória na grade
def random_on_grid():
    x = random.randint(0, WINDOW_SIZE[0] - PIXEL_SIZE)
    y = random.randint(0, WINDOW_SIZE[1] - PIXEL_SIZE)
    return x // PIXEL_SIZE * PIXEL_SIZE, y // PIXEL_SIZE * PIXEL_SIZE

# Reinicia o jogo, reposicionando a cobra e a maçã
def restart_game():
    global snake_pos, apple_pos, snake_direction
    snake_pos = [(250, 50), (240, 50), (230, 50)]
    snake_direction = K_RIGHT
    apple_pos = random_on_grid()

pygame.init() # Inicia o pygame
screen = pygame.display.set_mode(WINDOW_SIZE) # Cria a janela do jogo com tamanho definido
pygame.display.set_caption('Snake') # Define o título da janela

# Cobra
snake_pos = [(250, 50), (240, 50), (230, 50)]
snake_surface = pygame.Surface((PIXEL_SIZE, PIXEL_SIZE))
snake_surface.fill((255, 255, 255))
snake_direction = K_RIGHT

# Maçã
apple_surface = pygame.Surface((PIXEL_SIZE, PIXEL_SIZE))
apple_surface.fill((255, 0, 0))
apple_pos = random_on_grid()

clock = pygame.time.Clock()
FPS = 60

# Controle de tempo da cobra
move_delay = 50  # milissegundos entre movimentos da cobra
last_move = pygame.time.get_ticks()

while True:
    clock.tick(FPS)
    current_time = pygame.time.get_ticks()

    # Eventos
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            quit()
        elif event.type == KEYDOWN:
            # Implementação do WASD
            if event.key == K_w and snake_direction != K_DOWN:
                snake_direction = K_UP
            elif event.key == K_s and snake_direction != K_UP:
                snake_direction = K_DOWN
            elif event.key == K_a and snake_direction != K_RIGHT:
                snake_direction = K_LEFT
            elif event.key == K_d and snake_direction != K_LEFT:
                snake_direction = K_RIGHT
            # Controle pelas SETAS
            elif event.key == K_UP and snake_direction != K_DOWN:
                snake_direction = K_UP
            elif event.key == K_DOWN and snake_direction != K_UP:
                snake_direction = K_DOWN
            elif event.key == K_LEFT and snake_direction != K_RIGHT:
                snake_direction = K_LEFT
            elif event.key == K_RIGHT and snake_direction != K_LEFT:
                snake_direction = K_RIGHT

    # Move a cobra baseado no tempo
    if current_time - last_move > move_delay:
        last_move = current_time

        # Atualiza o corpo da cobra
        for i in range(len(snake_pos) - 1, 0, -1):
            snake_pos[i] = snake_pos[i - 1]

        # Move cabeça
        head_x, head_y = snake_pos[0]
        if snake_direction == K_UP:
            head_y -= PIXEL_SIZE
        elif snake_direction == K_DOWN:
            head_y += PIXEL_SIZE
        elif snake_direction == K_LEFT:
            head_x -= PIXEL_SIZE
        elif snake_direction == K_RIGHT:
            head_x += PIXEL_SIZE
        snake_pos[0] = (head_x, head_y)

        # Colisão com maçã
        if collision(snake_pos[0], apple_pos):
            snake_pos.append((-10, -10))
            apple_pos = random_on_grid()

        # Colisão com o próprio corpo
        for segment in snake_pos[1:]:
            if collision(snake_pos[0], segment):
                restart_game()
                break

        # Colisão com limites da tela
        if off_limits(snake_pos[0]):
            restart_game()

    # Mostrar os elementos da tela
    screen.fill((0, 0, 0))
    screen.blit(apple_surface, apple_pos)
    for pos in snake_pos:
        screen.blit(snake_surface, pos)
    pygame.display.update()