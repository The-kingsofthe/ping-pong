from turtle import Turtle
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.left_score = 0
        self.right_score = 0
        self.update_score()
    def l_point(self):
        self.left_score += 1
        self.update_score()
    def r_point(self):
        self.right_score += 1
        self.update_score()        
    def update_score(self):
        self.clear()
        self.goto(-100,250)
        self.write(self.left_score, align="center",font= ("Courire",40,"normal"))
        self.goto(100,250)
        self.write(self.right_score, align="center",font= ("Courire",40,"normal"))
    def game_over(self):
        self.screen.bgcolor("darkred")
        self.goto(0,0)
        self.write(f"Gama Over  \nFinial Score: {self.score} ",align="center",font= ("Courier",40,"normal"))