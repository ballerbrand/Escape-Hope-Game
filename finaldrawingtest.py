"""CS 108 Splendid Final Project: ESCAPE HOPE

We've created an animation game based on Guizero for our final project.

@author: Ivan Widjanarko (iw3)
@author: Jooha Yoo (jy49)
@date: Fall, 2022
"""

class Figure:
    def __init__(self, x1, y1, x2, y2, radius=0, vel_x=0, vel_y=0, color= 'black'):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
        self.radius = radius
        self.vel_x = vel_x
        self.vel_y = vel_y
        self.color = color
   

       
    def draw_rectangle(self, drawing):
        '''Draws the rectangles; it gives its general formula'''
        drawing.rectangle(self.x1, self.y1, self.x2, self.y2, self.color)
       
    def draw_circle(self, drawing):
        '''Draws the circles; it gives its general formula'''
        drawing.oval(self.x1, self.y1, self.x2, self.y2, self.color)

    def move(self, drawing):
        '''The drawings moves the obstacles and asserts that it will bounce off the wall'''
        self.x1 += self.vel_x
        self.x2 += self.vel_x
        self.y1 += self.vel_y
        self.y2 += self.vel_y
   
        if (self.x1 > 450) or (self.x1 < 0):
            self.vel_x *= -1
           
            assert self.x1 != 470
            assert self.x1 != -20
       
        elif (self.y1 > 450) or (self.y1 < 0):
            self.vel_y *= -1
           
            assert self.y1 != 470
            assert self.y1 != -20
       
           
    def obstacle_touched(self, player):
        '''This is a collision detection'''
        if int(player["x1"]) in range (self.x1, self.x2) and int(player["y1"]) in range (self.y1, self.y2):
            return True
        if int(player["x2"]) in range (self.x1, self.x2) and int(player["y2"]) in range (self.y1, self.y2):
            return True
        else:
            return False