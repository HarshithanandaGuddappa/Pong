from turtle import *
import turtle
import time
#Initiate the Displaye Screen
screen = turtle.Screen()
screen.setup(width = 810,height=820)
screen.bgcolor("#AEC6CF")
screen.title("Pong Game")
screen.tracer(0)



#Create the Paddle Class
class Paddle(Turtle):
    def __init__(self,position):
        super().__init__()
        self.shape("square")
        self.color("#3D426B")
        self.shapesize(stretch_wid=6,stretch_len=1)
        self.penup()
        self.goto(position)
        self.moving_up = False
        self.moving_down = False

    def start_up(self): self.moving_up = True
    def stop_up(self) : self.moving_up = False
    def start_down(self):self.moving_down = True
    def stop_down(self): self.moving_down = False

    def move(self):
        if self.moving_up and self.ycor() < 340:
            self.sety(self.ycor() + 10) 
        if self.moving_down and self.ycor() > -340:
            self.sety(self.ycor() - 10) 


paddle = Paddle((-375,0))

screen.listen()
screen.onkeypress(paddle.start_up,"w")
screen.onkeyrelease(paddle.stop_up,"w")
screen.onkeypress(paddle.start_down,"s")
screen.onkeyrelease(paddle.stop_down,"s")
# Main Game Loop
while True:
    time.sleep(0.015)
    paddle.move()  # Move the paddle every frame if a key is held
    screen.update()    

    

#Exit when you click on the screen
screen.exitonclick()