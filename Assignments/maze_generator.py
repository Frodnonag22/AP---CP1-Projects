# AP Maze generator

import turtle as t
import random as r

screen = t.Screen()
artist = t.Turtle()
artist.speed(0)

def setup_screen():
    """Sets up the Turtle screen"""
    screen.bgcolor("Black")
    artist.color("White")

def carve_path(generation_selection):
    """Chooses the guarenteed path"""
    if generation_selection == 1:
        return [[0, 0, 0, 2, 2], [0, 0, 0, 0, 0], [0, 0, 0, 2, 2], [2, 0, 2, 0, 0], [2, 0, 0, 0, 0], [2, 2, 0, 0, 0]]
    else:
        return [[2, 0, 2, 2, 2], [0, 2, 0, 0, 0], [2, 2, 0, 0, 0], [0, 0, 2, 2, 2], [0, 0, 0, 0, 0], [2, 2, 2, 0, 0]]

def draw_walls():
    """Draws the outer walls of the maze and the openings"""
    artist.up()
    artist.goto(-120, 120)
    artist.fd(40)
    artist.down()
    artist.goto(120, 120)
    artist.goto(120,-120)
    artist.up()
    artist.goto(80,-120)
    artist.down()
    artist.goto(-120,-120)
    artist.goto(-120, 120)

def draw_rows():
    """Draws all the vertical walls"""
    all_rows = carve_path(1)
    artist.up()
    distance = 0
    for row in all_rows:
        distance += 40
        for wall in row:
            if wall == 2:
                artist.up()
                artist.fd(40)
            else:
                wall_chance = r.randint(1, 10)
                if wall_chance >= 7:
                    artist.up()
                    artist.fd(40)
                    artist.down()
                    artist.right(90)
                    artist.fd(40)
                    artist.right(180)
                    artist.fd(40)
                    artist.right(90)
                else:
                    artist.up()
                    artist.fd(40)
        artist.up()
        artist.goto(120, 120)
        artist.right(90)
        artist.fd(distance)
        artist.right(90)
        artist.fd(240)
        artist.right(180)
    artist.left(90)

def draw_columns():
    """Draws all the horizontal walls"""
    all_columns = carve_path(2)
    artist.up()
    distance = 0
    for column in all_columns:
        distance += 40
        for wall in column:
            if wall == 2:
                artist.up()
                artist.fd(40)
            else:
                wall_chance = r.randint(1, 10)
                if wall_chance >= 7:
                    artist.up()
                    artist.fd(40)
                    artist.down()
                    artist.right(90)
                    artist.fd(40)
                    artist.right(180)
                    artist.fd(40)
                    artist.right(90)
                else:
                    artist.up()
                    artist.fd(40)
        artist.up()
        artist.goto(-120, 120)
        artist.right(90)
        artist.fd(distance)
        artist.right(90)
        artist.fd(240)
        artist.right(180)
    artist.left(90)

def draw_maze():
    """Draws the maze"""
    setup_screen()
    draw_walls()
    draw_rows()
    draw_columns()

def main():
    """Makes the maze appear all at once"""
    screen.tracer(0)
    draw_maze()
    screen.update()

main()

t.exitonclick()