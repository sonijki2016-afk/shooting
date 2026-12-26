import random

WIDTH = 800
HEIGHT = 600
TITLE = "Fruit Shooter"

player = Rect((375, 530), (50, 40))

bullets = []
fruits = []
bombs = []

score = 0
lives = 3
game_over = False
spawn_timer = 0


def draw():
    screen.fill((135, 206, 235))

    # Ground
    screen.draw.filled_rect(
        Rect((0, 580), (800, 20)), "green"
    )

    # Player
    screen.draw.filled_rect(player, "blue")
    screen.draw.filled_rect(
        Rect((player.centerx - 5, player.top - 15), (10, 20)),
        "darkblue"
    



