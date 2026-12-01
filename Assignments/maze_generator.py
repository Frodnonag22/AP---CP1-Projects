# AP Maze generator

import turtle as t
import random as r
import time

t.speed(0)
screen = t.Screen()
artist = t.Turtle()

def setup_screen():
    """Sets up the Turtle screen"""
    screen.bgcolor("Black")
    artist.color("White")

def draw_walls():
    artist.up()
    artist.goto(-60, 60)
    artist.fd(20)
    artist.down()
    artist.goto(60, 60)
    artist.goto(60,-60)
    artist.up()
    artist.goto(40,-60)
    artist.down()
    artist.goto(-60,-60)
    artist.goto(-60, 60)

def draw_columns():
    """Draws all the walls"""
    all_columns = [[2, 0, 0, 0, 0], [0, 2, 0, 0, 0], [0, 0, 2, 0, 0], [0, 0, 0, 2, 0], [0, 0, 0, 0, 2]]
    artist.up()
    for column in all_columns:
        for wall in column:
            chance_of_wall = r.randint(1, 10)
            if wall == 0 or wall == 1:
                if chance_of_wall < 7:
                    line_value = 0
                else:
                    line_value = 1
            elif wall == 2 or wall == 3:
                line_value = wall % 2
            artist.fd(20)
            if line_value == 1:
                artist.right(90)
                artist.fd(20)
                artist.right(180)
                artist.fd(20)
                artist.right(90)
                artist.up()
                artist.fd(20)
                artist.down()
            else:
                artist.up()
                artist.fd(20)

setup_screen()
draw_walls()
draw_columns()
t.exitonclick()

print()

all_rows = [[2, 0, 0, 0, 0], [0, 2, 0, 0, 0], [0, 0, 2, 0, 0], [0, 0, 0, 2, 0], [0, 0, 0, 0, 2]]
