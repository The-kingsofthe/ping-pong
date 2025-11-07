from turtle import Turtle, Screen
from paddle import Paddle
from ball import Ball
import time
from score import Scoreboard

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Ping Pong")
screen.tracer(0)

# Initialize paddles, ball, and scoreboard
r_paddle = Paddle((350, 0))
l_paddle = Paddle((-350, 0))
ball = Ball()
score = Scoreboard()

# Set up controls
screen.listen()
screen.onkey(r_paddle.go_up, "Up")
screen.onkey(r_paddle.go_down, "Down")
screen.onkey(l_paddle.go_up, "w")
screen.onkey(l_paddle.go_down, "s")

default_sleep = 0.1
game_on = True

# Game loop
while game_on:
    screen.update()
    time.sleep(default_sleep)
    ball.goto(ball.xcor() + ball.x_move, ball.ycor() + ball.y_move)

    # Ball collision with walls
    if ball.ycor() >= 280 or ball.ycor() <= -280:
        ball.y_move *= -1

    # Ball collision with paddles
    if (ball.xcor() >= 330 and ball.distance(r_paddle) <= 50) or (ball.xcor() <= -330 and ball.distance(l_paddle) <= 50):
        ball.x_move *= -1
        default_sleep *= 0.9

    # Ball out of bounds (right side)
    if ball.xcor() > 400:
        ball.goto(0, 0)
        ball.x_move *= -1
        default_sleep = 0.1
        score.l_point()

    # Ball out of bounds (left side)
    if ball.xcor() < -400:
        ball.goto(0, 0)
        ball.x_move *= -1
        default_sleep = 0.1
        score.r_point()

screen.exitonclick()


