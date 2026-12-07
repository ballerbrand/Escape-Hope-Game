"""CS 108 Splendid Final Project: ESCAPE HOPE

We've created an animation game based on Guizero for our final project.

@author: Ivan Widjanarko (iw3)
@author: Jooha Yoo (jy49)
@date: Fall, 2022
"""

CANVAS_SIZE = 500


class Figure:
    """A moving obstacle (rectangle or oval) that bounces off the canvas walls."""

    def __init__(self, x1, y1, x2, y2, radius=0, vel_x=0, vel_y=0, color='black'):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
        self.radius = radius
        self.vel_x = vel_x
        self.vel_y = vel_y
        self.color = color

    def draw_rectangle(self, drawing):
        '''Draws the figure as a rectangle'''
        drawing.rectangle(self.x1, self.y1, self.x2, self.y2, self.color)

    def draw_circle(self, drawing):
        '''Draws the figure as an oval'''
        drawing.oval(self.x1, self.y1, self.x2, self.y2, self.color)

    def move(self, drawing=None):
        '''Moves the obstacle and bounces it off the walls (keeps it fully on canvas)'''
        width = self.x2 - self.x1
        height = self.y2 - self.y1

        self.x1 += self.vel_x
        self.y1 += self.vel_y

        if self.x1 < 0:
            self.x1 = 0
            self.vel_x = abs(self.vel_x)
        elif self.x1 + width > CANVAS_SIZE:
            self.x1 = CANVAS_SIZE - width
            self.vel_x = -abs(self.vel_x)

        if self.y1 < 0:
            self.y1 = 0
            self.vel_y = abs(self.vel_y)
        elif self.y1 + height > CANVAS_SIZE:
            self.y1 = CANVAS_SIZE - height
            self.vel_y = -abs(self.vel_y)

        self.x2 = self.x1 + width
        self.y2 = self.y1 + height

    def obstacle_touched(self, player):
        '''Collision detection: True if the player's box overlaps this figure'''
        return (player["x1"] < self.x2 and player["x2"] > self.x1 and
                player["y1"] < self.y2 and player["y2"] > self.y1)
