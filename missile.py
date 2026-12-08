from turtle import Turtle


class Missile(Turtle):
    def __init__(self, position):
        super().__init__()

        self.shape('square')
        self.color('white')
        self.shapesize(stretch_wid=.15, stretch_len=.5)
        self.left(90)
        self.penup()
        self.goto(position)

    def move(self, direction, speed):
        new_y = self.ycor() + (speed * direction)
        self.goto(self.xcor(), new_y)

    def destroy(self):
        self.clear()
        self.hideturtle()

