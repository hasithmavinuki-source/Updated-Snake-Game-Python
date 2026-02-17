from os import close

ALINGMENT = "center"
FONT = ("Times New Roman", 16, "normal")

from turtle import Turtle

class Scoreboard(Turtle) :
    def __init__(self):
        super().__init__()
        self.score = 0
        with open ("Highest_Score.txt" , mode = "r") as saved_file :
            old_data = int(saved_file.read())
        self.highest_score = old_data
        self.penup()
        self.hideturtle()

    def update_score(self) :
        self.clear()
        self.score += 1
        self.goto(0,250)


    def reset_score(self):
        self.clear()
        self.score = 0
        self.highest_score_tracor()


    def highest_score_tracor(self) :
        self.penup()
        self.hideturtle()
        self.goto(40, 250)
        if self.score > self.highest_score :
            self.highest_score = self.score
        with open("Highest_Score.txt", mode="w") as file:
            file.write(f"{self.highest_score}")

        self.write(arg=f"SCORE = {self.score}  HIGHEST SCORE :{self.highest_score}", move=False, align=ALINGMENT,
                  font=FONT)



