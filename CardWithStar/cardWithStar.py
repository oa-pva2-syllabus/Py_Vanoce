from turtle import Turtle
from random import randint

# TODO:
#   1. Změňte počet a velikost hvězd na obloze
#   2. Přidejte pod stromek dárky pomocí funkce createRectangle()


def createRectangle(pen, color, x, y, width, height):
    pen.penup()
    pen.color(color)
    pen.fillcolor(color)
    pen.goto(x, y)
    pen.pendown()
    pen.begin_fill()

    pen.forward(width)
    pen.left(90)
    pen.forward(height)
    pen.left(90)
    pen.forward(width)
    pen.left(90)
    pen.forward(height)
    pen.left(90)

    # fill the above shape
    pen.end_fill()
    # Reset the orientation of the turtle
    pen.setheading(0)


def createCircle(pen, x, y, radius, color):
    pen.penup()
    pen.color(color)
    pen.fillcolor(color)
    pen.goto(x, y)
    pen.pendown()
    pen.begin_fill()
    pen.circle(radius)
    pen.end_fill()


def createStar(pen, x, y, size, color):
    pen.penup()
    pen.color(color)
    pen.goto(x, y)
    pen.begin_fill()
    pen.pendown()
    for _ in range(5):
        pen.forward(size)
        pen.right(144)
    pen.end_fill()


BG_COLOR = "#0080ff"

# "Yesterday is history, tomorrow is a mystery, but today is a gift. That is why it is called the present.”
# 	                                                    — Oogway to Po under the peach tree, Kung Fu Panda
oogway = Turtle()
# set turtle speed
oogway.speed(2)
screen = oogway.getscreen()
# set background color
screen.bgcolor(BG_COLOR)
# set tile of screen
screen.title("Merry Christmas")
# maximize the screen
screen.setup(width=1.0, height=1.0)

y = -100
# create tree trunk
createRectangle(oogway, "red", -15, y - 60, 30, 60)

# create tree
width = 240
oogway.speed(10)
while width > 10:
    width = width - 10
    height = 10
    x = 0 - width / 2
    createRectangle(oogway, "green", x, y, width, height)
    y = y + height

# create a star a top of tree
oogway.speed(1)
createStar(oogway, -20, y + 10, 40, "yellow")

treeHeight = y + 40

# create moon in sky
# create a full circle
createCircle(oogway, 230, 180, 60, "white")
# overlap with full circle of BG color to make a crescent shape
createCircle(oogway, 220, 180, 60, BG_COLOR)

# now add few stars in sky
oogway.speed(10)
starCount = randint(20, 30)
for _ in range(starCount):
    xStar = randint(-(screen.window_width() // 2), screen.window_width() // 2)
    yStar = randint(treeHeight, screen.window_height() // 2)
    size = randint(5, 20)
    createStar(oogway, xStar, yStar, size, "white")

# print greeting message
oogway.speed(1)
oogway.penup()
msg = "Merry Christmas"
oogway.goto(0, -200)  # y is in minus because tree trunk was below x axis
oogway.color("white")
oogway.pendown()
oogway.write(msg, move=False, align="center", font=("Arial", 15, "bold"))

oogway.hideturtle()
screen.mainloop()
