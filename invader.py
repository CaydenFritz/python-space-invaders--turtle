from turtle import Turtle, TNavigator
import random

choice_numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


class Invader(Turtle):
    def __init__(self, position):
        super().__init__()

        self.shape('arrow')
        self.color('gray')
        self.left(90)
        self.shapesize(stretch_wid=2, stretch_len=2)
        self.penup()
        self.goto(position)

        self.move_speed = 2

        self.time_left = 0
        self.start_time = random.randrange(4, 8)

    def move(self, direction):
        new_x = self.xcor() + (direction * self.move_speed)
        self.goto(new_x, self.ycor())

    def move_right(self):
        new_x = self.xcor() + 15
        self.goto(new_x, self.ycor())

    def step_down(self):
        new_y = self.ycor() - 15
        self.goto(self.xcor(), new_y)

    def check_for_invaders(self, invaders):
        for invader in invaders:
            if invader is self:
                continue

            same_column = abs(self.xcor() - invader.xcor()) < 5
            in_front = 0 < (self.ycor() - invader.ycor()) <= 100

            if same_column and in_front:
                return False
        return True

    def shoot(self, invaders):
        num_1 = random.choice(choice_numbers)
        num_2 = random.choice(choice_numbers)

        if num_1 == num_2:
            return self.check_for_invaders(invaders)
        return False

    def count_down(self, delta):
        self.time_left -= delta

    def destroy(self):
        self.clear()
        self.hideturtle()
