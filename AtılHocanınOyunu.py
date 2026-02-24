import turtle
import random

screen = turtle.Screen()
screen.bgcolor("blue")
screen.setup(width=800, height=600)
screen.title("catch the turtle")
gameover=False
FONT = ("Arial",16,"normal")
ÇARPICI = 10
turtlelist = []
score = 0
countdownturtle=turtle.Turtle()

# Score Turtle
def Setup_ScoreTurtle():
    global score_turtle
    score_turtle = turtle.Turtle()
    score_turtle.hideturtle()
    score_turtle.color("red")
    score_turtle.penup()
    topheight = screen.window_height()
    y = topheight * 0.45
    score_turtle.setpos(0, y)
    score_turtle.write(arg="Score: 0", move=False, align="center", font=FONT)

def makeTurtle(x, y):
    t = turtle.Turtle()
    t.shape("turtle")
    t.shapesize(2, 2)
    t.color("dark green")
    t.penup()
    t.goto(x * ÇARPICI, y * ÇARPICI)

    def handle_click(x_click, y_click):
        global score
        score += 1
        score_turtle.clear()
        score_turtle.write(arg=f"Score: {score}", move=False, align="center", font=FONT)

    t.onclick(handle_click)
    turtlelist.append(t)

def HideTurtle():
    for t in turtlelist:
        t.hideturtle()

def showTurtle():
    if not gameover:
        HideTurtle()
        random.choice(turtlelist).showturtle()
        screen.ontimer(showTurtle,500)
def countdown(time):
    global gameover
    countdownturtle.hideturtle()
    countdownturtle.color("red")
    countdownturtle.penup()
    topheight = screen.window_height()
    y = topheight * 0.40
    countdownturtle.setpos(0, y)

    countdownturtle.clear()
    if time > 0:
        countdownturtle.write(arg=f"Time: {time}", move=False, align="center", font=FONT)
        screen.ontimer(lambda: countdown(time-1), 1000)  # 1 saniye sonra tekrar çağır
    else:
        gameover=True
        countdownturtle.write(arg="Game Over", move=False, align="center", font=FONT)


# Örnek çağrılar
X_coord = [-20, -10, 0, 10, 20]
Y_coord = [20, 10, 0, -10]

def setupTurtle():
    for x in X_coord:
        for y in Y_coord:
            makeTurtle(x, y)

turtle.tracer(0)
Setup_ScoreTurtle()
setupTurtle()
HideTurtle()
countdown(10)
turtle.tracer(1)
showTurtle()

turtle.done()