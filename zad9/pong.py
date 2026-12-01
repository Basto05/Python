import pygame
import random
import sys

pygame.init()

WIDTH, HEIGHT = 800, 500
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

PADDLE_WIDTH = 12
PADDLE_HEIGHT = 90
BALL_SIZE = 14
PADDLE_SPEED = 6
BALL_SPEED_X = 5
BALL_SPEED_Y = 4
WIN_SCORE = 11

FONT = pygame.font.Font(None, 60)
SMALL_FONT = pygame.font.Font(None, 30)
CLOCK = pygame.time.Clock()


def reset_ball(direction):
    ball = pygame.Rect(
        WIDTH // 2 - BALL_SIZE // 2,
        HEIGHT // 2 - BALL_SIZE // 2,
        BALL_SIZE,
        BALL_SIZE
    )
    speed_x = BALL_SPEED_X * direction
    speed_y = random.choice([-BALL_SPEED_Y, BALL_SPEED_Y])
    return ball, speed_x, speed_y


def main():
    left_paddle = pygame.Rect(
        30, HEIGHT // 2 - PADDLE_HEIGHT // 2,
        PADDLE_WIDTH, PADDLE_HEIGHT
    )
    right_paddle = pygame.Rect(
        WIDTH - 30 - PADDLE_WIDTH,
        HEIGHT // 2 - PADDLE_HEIGHT // 2,
        PADDLE_WIDTH, PADDLE_HEIGHT
    )

    ball, ball_speed_x, ball_speed_y = reset_ball(random.choice([-1, 1]))
    left_score = 0
    right_score = 0
    game_over = False
    winner = ""

    running = True
    while running:
        CLOCK.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                left_score = 0
                right_score = 0
                game_over = False
                winner = ""
                left_paddle.centery = HEIGHT // 2
                right_paddle.centery = HEIGHT // 2
                ball, ball_speed_x, ball_speed_y = reset_ball(
                    random.choice([-1, 1])
                )

        keys = pygame.key.get_pressed()

        if not game_over:
            # Gracz 1: W i S.
            if keys[pygame.K_w] and left_paddle.top > 0:
                left_paddle.y -= PADDLE_SPEED
            if keys[pygame.K_s] and left_paddle.bottom < HEIGHT:
                left_paddle.y += PADDLE_SPEED

            # Gracz 2: strzalki gora i dol.
            if keys[pygame.K_UP] and right_paddle.top > 0:
                right_paddle.y -= PADDLE_SPEED
            if keys[pygame.K_DOWN] and right_paddle.bottom < HEIGHT:
                right_paddle.y += PADDLE_SPEED

            ball.x += ball_speed_x
            ball.y += ball_speed_y

            if ball.top <= 0 or ball.bottom >= HEIGHT:
                ball_speed_y *= -1

            if ball.colliderect(left_paddle) and ball_speed_x < 0:
                ball.left = left_paddle.right
                ball_speed_x *= -1

            if ball.colliderect(right_paddle) and ball_speed_x > 0:
                ball.right = right_paddle.left
                ball_speed_x *= -1

            if ball.right < 0:
                right_score += 1
                ball, ball_speed_x, ball_speed_y = reset_ball(1)
            elif ball.left > WIDTH:
                left_score += 1
                ball, ball_speed_x, ball_speed_y = reset_ball(-1)

            if left_score >= WIN_SCORE:
                game_over = True
                winner = "wygrywa gracz 1!"
            elif right_score >= WIN_SCORE:
                game_over = True
                winner = "wygrywa gracz 2!"

        SCREEN.fill(BLACK)

        for y in range(0, HEIGHT, 25):
            pygame.draw.rect(SCREEN, WHITE, (WIDTH // 2 - 2, y, 4, 14))

        pygame.draw.rect(SCREEN, WHITE, left_paddle)
        pygame.draw.rect(SCREEN, WHITE, right_paddle)
        pygame.draw.ellipse(SCREEN, WHITE, ball)

        SCREEN.blit(FONT.render(str(left_score), True, WHITE), (WIDTH // 2 - 80, 20))
        SCREEN.blit(FONT.render(str(right_score), True, WHITE), (WIDTH // 2 + 45, 20))

        if game_over:
            message = FONT.render(winner, True, WHITE)
            restart = SMALL_FONT.render("nacisnij R zeeby zagrac ponownie", True, WHITE)
            SCREEN.blit(message, message.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 20)))
            SCREEN.blit(restart, restart.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 30)))
        else:
            controls = SMALL_FONT.render(
                "gracz 1: W/S     gracz 2: strzalki", True, WHITE
            )
            SCREEN.blit(controls, controls.get_rect(center=(WIDTH // 2, HEIGHT - 20)))

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
