# Puzzle project by ethan

# import pygame's library


import pygame
import sys
# import enemy from enemies.py
from enemies import Enemy


# initialize pygame's internal variables
pygame.init()

# set variable for screen size in pixels
screen_width = 1550
screen_height = 800

# initialize the window with w+h
screen = pygame.display.set_mode((screen_width, screen_height))

# create a clock that will be used to control the frame rate
clock = pygame.time.Clock()
fps = 20

# images
player_image = pygame.image.load("images/player.png")
enemy_image = pygame.image.load("images/enemy.png")
coin_image = pygame.image.load("images/coin.png")
wall_image = pygame.image.load("images/wall.png")
wall2_image = pygame.image.load("images/wall2.png")

# player
player_x = 335
player_y = 265
player_height = 32
player_speed = 10
score = 0
player_width = 32

# moving
moving_right = False
moving_left = False
moving_up = False
moving_down = False

# objects
player = pygame.Rect(player_x, player_y, player_width, player_height)
#enemy = pygame.Rect(100, 100, 64, 64)
score_ui = pygame.Rect(0, 0, screen_width, 40)

# enemies
enemy_width = enemy_image.get_width() - 10
enemy_height = enemy_image.get_height() - 10
enemy_speed = 5

# enemy objects
enemy1 = Enemy(420, 130, enemy_width, enemy_height, enemy_speed, "v", 25, 345)
enemy8 = Enemy(1045, 400, enemy_width, enemy_height, enemy_speed, "v", 380, 750)
enemy9 = Enemy(125, 425, enemy_width, enemy_height, enemy_speed, "h", 125, 500)
enemy10 = Enemy(650, 540, enemy_width, enemy_height, enemy_speed, "v", 540, 800)
enemy11 = Enemy(500, 799, enemy_width, enemy_height, enemy_speed, "v", 540, 800)
enemy12 = Enemy(350, 540, enemy_width, enemy_height, enemy_speed, "v", 540, 800)
enemy2 = Enemy(700, 220, enemy_width, enemy_height, enemy_speed, "h", 700, 1000)
enemy6 = Enemy(999, 150, enemy_width, enemy_height, enemy_speed, "h", 700, 1000)
enemy7 = Enemy(999, 290, enemy_width, enemy_height, enemy_speed, "h", 700, 1000)
enemy3 = Enemy(1135, 350, enemy_width, enemy_height, enemy_speed, "h", 1135, 1450)
enemy4 = Enemy(1120, 500, enemy_width, enemy_height, enemy_speed, "h", 1120, 1450)
enemy5 = Enemy(50, 190, enemy_width, enemy_height, enemy_speed, "h", 50, 225)

enemies = [enemy1, enemy2, enemy3, enemy4, enemy5, enemy6, enemy7, enemy8, enemy9, enemy10, enemy11, enemy12]

# walls
wall_width = wall_image.get_width()
wall_height = wall_image.get_height()

wall2_width = wall2_image.get_width()
wall2_height = wall2_image.get_height()

# wall coordinates

walls = [
    pygame.Rect(690, 80, wall_width, wall_height),
    pygame.Rect(690, 310, wall_width, wall_height),
    pygame.Rect(690, 390, wall_width, wall_height),
    pygame.Rect(1100, 310, wall_width, wall_height),
    pygame.Rect(1100, 80, wall_width, wall_height),
    pygame.Rect(1490, 200, wall_width, wall_height),
    pygame.Rect(1490, 300, wall_width, wall_height),
    pygame.Rect(1490, 440, wall_width, wall_height),
    pygame.Rect(1120, 580, wall_width, wall_height),
    pygame.Rect(310, 515, wall_width, wall_height),
    pygame.Rect(120, 510, wall_width, wall_height),
    pygame.Rect(280, 200, wall_width, wall_height)
]

walls2 = [
    pygame.Rect(500, 200, wall2_width, wall2_height),
    pygame.Rect(500, 310, wall2_width, wall2_height),
    pygame.Rect(700, 350, wall2_width, wall2_height),
    pygame.Rect(700, 150, wall2_width, wall2_height),
    pygame.Rect(900, 150, wall2_width, wall2_height),
    pygame.Rect(900, 350, wall2_width, wall2_height),
    pygame.Rect(1100, 200, wall2_width, wall2_height),
    pygame.Rect(1100, 310, wall2_width, wall2_height),
    pygame.Rect(1300, 200, wall2_width, wall2_height),
    pygame.Rect(1300, 425, wall2_width, wall2_height),
    pygame.Rect(1300, 560, wall2_width, wall2_height),
    pygame.Rect(1120, 560, wall2_width, wall2_height),
    pygame.Rect(800, 700, wall2_width, wall2_height),
    pygame.Rect(500, 500, wall2_width, wall2_height),
    pygame.Rect(310, 500, wall2_width, wall2_height),
    pygame.Rect(120, 630, wall2_width, wall2_height),
    pygame.Rect(1, 390, wall2_width, wall2_height),
    pygame.Rect(200, 390, wall2_width, wall2_height),
    pygame.Rect(375, 310, wall2_width, wall2_height),
    pygame.Rect(280, 310, wall2_width, wall2_height),
    pygame.Rect(280, 200, wall2_width, wall2_height),
    pygame.Rect(460, 200, wall2_width, wall2_height),
    pygame.Rect(1470, 200, wall2_width, wall2_height),
]
# coins
coin_width = coin_image.get_width()
coin_height = coin_image.get_height()

coins = [
    pygame.Rect(180, 260, coin_width, coin_height),
    pygame.Rect(1200, 240, coin_width, coin_height),
    pygame.Rect(1300, 670, coin_width, coin_height),
    pygame.Rect(215, 550, coin_width, coin_height),
    pygame.Rect(1300, 130, coin_width, coin_height),
]

# colors using RGB
player_color = (95, 235, 128)
bg_color = (56, 94, 201)
text_color = (255, 255, 255)
ui_color = (0, 0, 0)

# font for the game
game_font = pygame.font.SysFont("", 30)

# FUNCTIONS

def draw_sprites():
    # draw the player image
    draw_walls()

    draw_walls2()

    screen.blit(player_image, player)

    #draw enemy image
    draw_enemies()

    draw_coins()

    # draw the ui bar under the text
    pygame.draw.rect(screen, ui_color, score_ui)
    # draw the score text
    draw_text(("Score: " + str(score)), game_font, text_color, 10, 10)

def draw_coins():
    # checks for coin object in coins list
    for coin in coins:
        # draws the coin image at the x, y position of each object
        screen.blit(coin_image, (coin[0], coin[1]))

    global score

    for coin in coins:
        # detects the collision between coin and player
        if coin.colliderect(player):
            # removes coin from objects list
            coins.remove(coin)
            score += 20
            # print(score)

def draw_text(text, font, color, x, y):
    image = font.render(text, True, color)
    screen.blit(image, (x, y))

def draw_walls():
    for wall in walls:
        screen.blit(wall_image, (wall[0], wall[1]))

        for wall in walls:
            if wall.colliderect(player):
                if moving_right:
                    player.x = wall.left - player.width
                elif moving_left:
                    player.x = wall.right
                elif moving_down:
                    player.y = wall.top - player.height
                elif moving_up:
                    player.y = wall.bottom


def draw_walls2():
    for wall2 in walls2:
        screen.blit(wall2_image, (wall2[0], wall2[1]))

        for wall2 in walls2:
            if wall2.colliderect(player):
                if moving_right:
                    player.x = wall2.left - player.width
                elif moving_left:
                    player.x = wall2.right
                elif moving_down:
                    player.y = wall2.top - player.height
                elif moving_up:
                    player.y = wall2.bottom

def draw_enemies():
    global game_scene, enemy_speed
    for enemy in enemies:
        screen.blit(enemy_image, enemy.rect)
        # e_speed = enemy.speed
        # horizontal direction
        e_move = enemy.speed
        if enemy.direction == "h":
            enemy.rect.x += e_move
            if enemy.rect.x <= enemy.start or enemy.rect.x >= enemy.end:
                enemy.speed = -e_move

         #vertical direction
        if enemy.direction == "v":
            enemy.rect.y += e_move
            if enemy.rect.y <= enemy.start or enemy.rect.y >= enemy.end :
                enemy.speed = -e_move
        elif enemy.direction == "d":

            if enemy.rect.y <= enemy.start:
                enemy.speed = abs(e_move)
            elif enemy.rect.y <= enemy.start:
                enemy.speed = -abs(e_move)

            enemy.rect.y += e_move


    #detects collision between enemy and player
    for enemy in enemies:
        if player.colliderect(enemy):
            sys.exit()

# MAIN GAME LOOP
while True:
    # tick forward at 24 fps
    clock.tick(fps)

    # for loop gets the users inputs
    for event in pygame.event.get():

    # quits when you exit the window
        if event.type == pygame.QUIT:
            sys.exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos=pygame.mouse.get_pos()
            print(mouse_pos)

        # this event happens when a key is pressed
        key = pygame.key.get_pressed()

        moving_right = False
        moving_left = False
        moving_up = False
        moving_down = False

        # if d is pressed
        if key[pygame.K_d]:
            # move the player in the positive x direction (right)
            player.x = player.x + player_speed
            moving_right = True
            # screen boundary
            if player.x >= screen_width - player_width:
                player.x = screen_width - player_width

        # if A is pressed
        elif key[pygame.K_a]:
            player.x = player.x - player_speed
            moving_left = True
            # screen boundary
            if player.x <= 0:
                player.x = 0
        # if w is pressed
        elif key[pygame.K_w]:
            # move the player in - y direction (up)
            player.y = player.y - player_speed
            moving_up = True
            if player.y <= player_height / 2:
                player.y = player_height /2
        # if s is pressed
        if key[pygame.K_s]:
            # move the player in the positive y direction (down)
            player.y = player.y + player_speed
            moving_down = True
            if player.y >= screen_height - player_height:
                player.y = screen_height - player_height

    if score == 100:
                    sys.exit()

    # fill the screen with a solid color:
    screen.fill(bg_color)

    # draw player rectangle
    #pygame.draw.rect(screen, player_color, (player_x, player_y, player_width, player_height))

    # draw sprites to the screen
    draw_sprites()

    # at the end of each loop, calls screen to update with all the sprites
    pygame.display.flip()