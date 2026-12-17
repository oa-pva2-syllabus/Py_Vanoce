from turtle import *

# TODO:
#   Změňte vždy jeden parametr a program znovu spusťte:
#   1. velikost stromu n
#   2. hloubku rekurze (číslo 15 ve volání tree)
#   3. zkracování větví (0.8 a 0.5 ve funkci tree)

n = 50


def tree(depth, length):
    if depth <= 0:
        return
    forward(length)
    tree(depth - 1, length * 0.8)
    right(120)
    tree(depth - 3, length * 0.5)
    right(120)
    tree(depth - 3, length * 0.5)
    right(120)
    backward(length)


speed("fastest")
left(90)
forward(3 * n)
color("dark green")
backward(n * 4.8)
tree(15, n)
backward(n / 2)
exitonclick()
