import turtle as t
import random as rd

# Screen
t.bgcolor('green')
t.title("Caterpillar Game")

# Caterpillar
caterpillar = t.Turtle()
caterpillar.shape('square')
caterpillar.penup()
caterpillar.speed(0)
caterpillar.hideturtle()

# Leaf
leaf = t.Turtle()
leaf_shape = ((0,0),(14,2),(18,6),(20,20),(6,18),(2,14))
t.register_shape('leaf', leaf_shape)
leaf.shape('leaf')
leaf.color('red')
leaf.penup()
leaf.hideturtle()

# Text turtle
text_turtle = t.Turtle()
text_turtle.hideturtle()
text_turtle.write("Press SPACE to start",
                  align="center",
                  font=("Arial",18,"bold"))

# Score turtle
score_turtle = t.Turtle()
score_turtle.hideturtle()
score_turtle.penup()

game_started = False
game_paused = False


# ---------------- FUNCTIONS ----------------

def display_score(score):
    score_turtle.clear()
    x = (t.window_width()/2) - 80
    y = (t.window_height()/2) - 60
    score_turtle.setpos(x, y)
    score_turtle.write(f"Score: {score}",
                       align="right",
                       font=("Arial",18,"bold"))


def place_leaf():
    leaf.hideturtle()
    leaf.setx(rd.randint(-250, 250))
    leaf.sety(rd.randint(-200, 200))
    leaf.showturtle()


def outside_window():
    left = -t.window_width()/2
    right = t.window_width()/2
    top = t.window_height()/2
    bottom = -t.window_height()/2

    x, y = caterpillar.pos()
    return x < left or x > right or y > top or y < bottom


def game_over():
    global game_started
    game_started = False
    caterpillar.color("yellow")
    leaf.color("yellow")

    t.penup()
    t.hideturtle()
    t.write("GAME OVER!\nPress SPACE to restart",
            align="center",
            font=("Arial",24,"bold"))


def pause_game():
    global game_paused
    game_paused = True


def resume_game():
    global game_paused
    game_paused = False


def start_game():
    global game_started, game_paused

    if game_started:
        return

    t.clear()
    text_turtle.clear()

    game_started = True
    game_paused = False

    caterpillar.color("black")
    leaf.color("red")

    caterpillar.goto(0, 0)
    caterpillar.setheading(0)

    score = 0
    speed = 2
    length = 3

    caterpillar.shapesize(1, length, 1)
    caterpillar.showturtle()

    display_score(score)
    place_leaf()

    while game_started:
        if not game_paused:
            caterpillar.forward(speed)

            if caterpillar.distance(leaf) < 20:
                place_leaf()
                length += 1
                speed += 0.5
                score += 10
                caterpillar.shapesize(1, length, 1)
                display_score(score)

            if outside_window():
                game_over()
                break


# Movement controls
def move_up():
    caterpillar.setheading(90)

def move_down():
    caterpillar.setheading(270)

def move_left():
    caterpillar.setheading(180)

def move_right():
    caterpillar.setheading(0)


# Key bindings
t.listen()
t.onkey(start_game, "space")
t.onkey(move_up, "Up")
t.onkey(move_down, "Down")
t.onkey(move_left, "Left")
t.onkey(move_right, "Right")
t.onkey(pause_game, "p")
t.onkey(resume_game, "r")

t.mainloop()
