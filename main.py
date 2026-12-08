import turtle
from brick import Brick
from player import Player
from missile import Missile
from invader import Invader
import time

screen = turtle.Screen()

gameJustStarted = True

time_left = 0
start_time = .5
last_time = 0

width, height = 800, 600
rows, columns = 10, 10
cell_size = 5
block_spacing = 175

starting_pos = (0, -250)

invader_step = 0
invader_direction = 1

all_missiles = []
all_invader_missiles = []
all_invaders = []
all_bricks = []

keys = {"Left": False, "Right": False}

screen.title("Space Invaders - Python Turtle")
screen.setup(width=width, height=height)
screen.bgcolor("black")
screen.tracer(0)
screen.listen()

player = Player(starting_pos)


def count_down(delta):
    global start_time, time_left

    time_left -= delta


def check_game_over():
    global running

    if len(all_invaders) == 0:
        print("Game Over! Player Wins")
        running = False
    if not player:
        print("Game Over! Invaders Win")
        running = False

    for inv in all_invaders:
        if inv.ycor() <= -250:
            print("Game Over! Invaders Win")
            running = False


def spawn_invaders():
    for x in range(-300, 250, 65):
        for y in range(100, 250, 65):
            new_invader = Invader((x, y))
            all_invaders.append(new_invader)


def spawn_bricks():
    start_x = -300
    start_y = -200

    blocks = 5
    while blocks > 0:
        for row in range(rows):
            for col in range(columns):
                x = start_x + (col * cell_size)
                y = start_y + (row * cell_size)

                new_brick = Brick((x, y))
                all_bricks.append(new_brick)
        blocks -= 1
        start_x += block_spacing


def fire_missile():
    if all_missiles:
        pass
    else:
        new_missile = Missile(player.pos())
        all_missiles.append(new_missile)


def fire_enemy_missile(position):
    new_missile = Missile(position)
    all_invader_missiles.append(new_missile)


def start_enemy_timers():
    global gameJustStarted

    for inv in all_invaders:
        if inv.shoot(all_invaders):
            inv.time_left = inv.start_time
    gameJustStarted = False


def press_left():
    keys['Left'] = True
def release_left():
    keys['Left'] = False


def press_right():
    keys['Right'] = True
def release_right():
    keys['Right'] = False


screen.onkeypress(press_left, 'Left')
screen.onkeyrelease(release_left, 'Left')

screen.onkeypress(press_right, 'Right')
screen.onkeyrelease(release_right, 'Right')

screen.onkey(fire_missile, 'Up')


spawn_bricks()
spawn_invaders()

running = True
while running:
    screen.update()

    if gameJustStarted:
        start_enemy_timers()

    current_time = time.time()
    delta_time = current_time - last_time
    last_time = current_time

    if keys['Left']:
        player.move_left(delta_time)
    if keys['Right']:
        player.move_right(delta_time)


    if invader_step >= 45:
        for invader in all_invaders:
            invader.step_down()


    # Move All Player Missiles
    for missile in all_missiles:
        missile.move(1, 12)

        if missile.ycor() >= height - 300:
            missile.destroy()
            all_missiles.remove(missile)

    for enemy_missile in all_invader_missiles:
        enemy_missile.move(-1, 8)

        if enemy_missile.ycor() <= -height + 300:
            enemy_missile.destroy()
            all_invader_missiles.remove(enemy_missile)


    # Check Brick and Missile Distances
    for brick in all_bricks:
        for missile in all_missiles:
            if brick.distance(missile) <= 10:
                brick.destroy()
                all_bricks.remove(brick)

                missile.destroy()
                all_missiles.remove(missile)

        for e_missile in all_invader_missiles:
            for missile in all_missiles:
                if missile.distance(e_missile) <= 10:
                    missile.destroy()
                    all_missiles.remove(missile)

                    e_missile.destroy()
                    all_invader_missiles.remove(e_missile)

            if brick.distance(e_missile) <= 10:
                brick.destroy()
                all_bricks.remove(brick)

                e_missile.destroy()
                all_invader_missiles.remove(e_missile)

            if e_missile.distance(player) <= 10:
                player.destroy()

                e_missile.destroy()
                all_invader_missiles.remove(e_missile)


    for invader in all_invaders:
        if invader_step < 45:
            invader.move(invader_direction)
        else:
            invader_direction = -invader_direction
            invader_step = 0

        if invader.time_left > 0:
            invader.count_down(delta_time)
        elif invader.time_left <= 0:
            if invader.shoot(all_invaders):
                invader.time_left = invader.start_time
                fire_enemy_missile(invader.pos())

    for invader in all_invaders:
        for missile in all_missiles:
            if invader.distance(missile) <= 20:
                invader.destroy()
                all_invaders.remove(invader)

                missile.destroy()
                all_missiles.remove(missile)

    invader_step += 1
    check_game_over()
    time.sleep(0.02)

screen.exitonclick()
