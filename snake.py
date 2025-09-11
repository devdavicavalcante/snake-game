import pygame
from pygame.locals import *
import random

WINDOW_SIZE = (600, 600)
PIXEL_SIZE = 10
score = 0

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
    global snake_pos, apple_pos, snake_direction, score
    snake_pos = [(250, 50), (240, 50), (230, 50)]
    snake_direction = K_RIGHT
    apple_pos = random_on_grid()
    score = 0

# Mostra o score na tela
def show_score(choice, color, font, size):
    score_font = pygame.font.SysFont(font, size)
    score_surface = score_font.render('Score: ' + str(score), True, color)
    score_rect = score_surface.get_rect()
    if choice == 1:
        score_rect.midtop = (WINDOW_SIZE[0] // 10, 15)  # canto superior esquerdo
    else:
        score_rect.midtop = (WINDOW_SIZE[0] // 2, PIXEL_SIZE)  # topo central
    screen.blit(score_surface, score_rect)

# Menu inicial e ao morrer
def menu():
    menu_font = pygame.font.SysFont('consolas', 40)
    menu_surface = menu_font.render('Pressione ENTER para Jogar', True, (255, 255, 255))
    menu_rect = menu_surface.get_rect(center=(WINDOW_SIZE[0] // 2, WINDOW_SIZE[1] // 2))

    while True:
        screen.fill((0, 0, 0))
        screen.blit(menu_surface, menu_rect)
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                quit()
            elif event.type == KEYDOWN:
                if event.key == K_RETURN:  # ENTER começa o jogo
                    return

# Inicialização do Pygame
pygame.init()
screen = pygame.display.set_mode(WINDOW_SIZE)
pygame.display.set_caption('Snake')

# Cobra
snake_surface = pygame.Surface((PIXEL_SIZE, PIXEL_SIZE))
snake_surface.fill((0, 255, 0))  # verde

# Maçã
apple_surface = pygame.Surface((PIXEL_SIZE, PIXEL_SIZE))
apple_surface.fill((255, 0, 0))  # vermelho

clock = pygame.time.Clock()
FPS = 60
move_delay = 50  # milissegundos entre movimentos da cobra
last_move = pygame.time.get_ticks()

# Chama o menu inicial
menu()
restart_game()  # inicia o jogo

while True:
    clock.tick(FPS)
    current_time = pygame.time.get_ticks()

    # Eventos
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            quit()
        elif event.type == KEYDOWN:
            # WASD
            if event.key == K_w and snake_direction != K_DOWN:
                snake_direction = K_UP
            elif event.key == K_s and snake_direction != K_UP:
                snake_direction = K_DOWN
            elif event.key == K_a and snake_direction != K_RIGHT:
                snake_direction = K_LEFT
            elif event.key == K_d and snake_direction != K_LEFT:
                snake_direction = K_RIGHT
            # Setas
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

        # Atualiza corpo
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
            score += 1

        # Checa se morreu
        died = False
        for segment in snake_pos[1:]:
            if collision(snake_pos[0], segment):
                died = True
                break
        if off_limits(snake_pos[0]):
            died = True

        if died:
            menu()         # mostra menu ao morrer
            restart_game() # reinicia o jogo

    # Tela
    screen.fill((0, 0, 0))
    screen.blit(apple_surface, apple_pos)
    for pos in snake_pos:
        screen.blit(snake_surface, pos)
    show_score(1, (255, 255, 255), 'consolas', 20)
    pygame.display.update()
