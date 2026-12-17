import turtle

# TODO:
#   1. Přidejte na stromek další ozdoby pomocí funkce ball()
#   2. Změňte barvu pozadí a text přání

BG_COLOR = "#262873"


def ball(pen, x, y, size=10, color="red"):
    """Nakreslí vyplněný kruh o poloměru size."""
    pen.penup()
    pen.setpos(x, y)
    pen.color(color)
    pen.begin_fill()
    pen.pendown()
    pen.circle(size)
    pen.end_fill()


def main():
    myTurtle = turtle.Turtle()
    screen = turtle.Screen()
    screen.title("Merry Christmas")
    screen.bgcolor(BG_COLOR)

    # drawing the tree
    myTurtle.color("green")
    myTurtle.pensize(5)
    myTurtle.begin_fill()

    # this is the  right half of the tree
    myTurtle.forward(100)
    myTurtle.left(150)
    myTurtle.forward(90)
    myTurtle.right(150)
    myTurtle.forward(60)
    myTurtle.left(150)
    myTurtle.forward(60)
    myTurtle.right(150)
    myTurtle.forward(40)
    myTurtle.left(150)
    myTurtle.forward(100)

    # this is the left half of the tree
    myTurtle.left(60)
    myTurtle.forward(100)
    myTurtle.left(150)
    myTurtle.forward(40)
    myTurtle.right(150)
    myTurtle.forward(60)
    myTurtle.left(150)
    myTurtle.forward(60)
    myTurtle.right(150)
    myTurtle.forward(90)
    myTurtle.left(150)
    myTurtle.forward(133)
    myTurtle.end_fill()

    # create the trunk of the tree
    myTurtle.color("red")
    myTurtle.pensize(1)
    myTurtle.begin_fill()
    myTurtle.right(90)
    myTurtle.forward(70)
    myTurtle.right(90)
    myTurtle.forward(33)
    myTurtle.right(90)
    myTurtle.forward(70)
    myTurtle.end_fill()

    # create star at the top of tree
    myTurtle.speed(1)
    myTurtle.penup()
    myTurtle.color("yellow")
    myTurtle.goto(-28, 110)
    myTurtle.begin_fill()
    myTurtle.pendown()
    for _ in range(5):
        myTurtle.forward(40)
        myTurtle.right(144)
    myTurtle.end_fill()

    # create different color balls
    ball(myTurtle, 95, -5)
    ball(myTurtle, -110, -5)
    ball(myTurtle, 80, 40, size=7, color="yellow")
    ball(myTurtle, -98, 40, size=7, color="yellow")
    ball(myTurtle, 70, 70, size=5)
    ball(myTurtle, -93, 70, size=5)

    # create moon in sky
    ball(myTurtle, 230, 180, 60, "white")
    # overlap with full circle of BG color to make a crescent shape
    ball(myTurtle, 210, 180, 60, BG_COLOR)

    # print greeting message
    myTurtle.penup()
    msg = "Merry Christmas"
    myTurtle.goto(0, -200)  # y is in minus because tree trunk was below x axis
    myTurtle.color("white")
    myTurtle.pendown()
    myTurtle.write(msg, move=False, align="center", font=("Arial", 20, "bold"))

    myTurtle.hideturtle()
    screen.mainloop()


if __name__ == "__main__":
    main()
