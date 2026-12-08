from turtle import Turtle


class Player(Turtle):
    def __init__(self, position):
        super().__init__()

        self.shape('triangle')
        self.color('white')
        #self.shapesize()
        self.left(90)
        self.penup()
        self.goto(position)

        self.move_speed = 85

    def move_left(self, delta):
        new_x = self.xcor() - (self.move_speed * delta)
        self.goto(new_x, self.ycor())

    def move_right(self, delta):
        new_x = self.xcor() + (self.move_speed * delta)
        self.goto(new_x, self.ycor())

    def destroy(self):
        self.clear()
        self.hideturtle()
