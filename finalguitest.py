"""CS 108 Final Project

@author: Ivan Widjanarko (iw3)
@author: Jooha Yoo (jy49)
@date: Fall, 2022
"""

from guizero import App, Drawing, Box, Text, Window, PushButton
from finaldrawingtest import Figure
from guizero.utilities import GUIZeroImage
from random import randint
from helpers import get_random_color #elements came from CS 12 Lab
from playerinfo import Player
from playsound import *
import multiprocessing

#Elements are through the help of Professor Wieringa
#sound comes from https://www.youtube.com/watch?v=XnFlyj9Rn8
sound = multiprocessing.Process(target=playsound, args=("birabutokingdom.mp3",))

#Elements are through the help of Professor Wieringa
def add_image_to_drawing(drawing, image, x, y, anchor="nw", **kwargs):
    return drawing.tk.create_image(x, y, image=image.tk_image, anchor=anchor, **kwargs)



class Animation:
   
    def __init__(self,app):
       
        app.title = "ESCAPE HOPE"
   
        self.app = app
       
        #makes the box for the timer, score, and player name
        box = Box(app, layout = 'grid', width = 500, height = 50)

        self.drawing = Drawing(app, width = 500, height = 500)

       
        self.rectangle_list = []
        self.circle_list = []
        self.figure_list = []
        self.level = 0
        self.score = 0
        sound.start()
       
        #This following image came from the following website: https://hope.edu/offices/public-affairs-marketing/downloadable-athletics-logos.html
        self.image0 = GUIZeroImage('/Users/ivanwidjanarko/Desktop/Escape_Hope!/assets/background.PNG', width=500, height=500)
       
        #This image came from the following website: https://calvin.edu/offices-services/communications-marketing/tools-resources/master-logos//
        self.hopebg = GUIZeroImage('/Users/ivanwidjanarko/Desktop/Escape_Hope!/assets/hope_background.PNG', width=100, height=100)
       
        #This image came from the following website: https://gve-group.com/team-member/wiebe-boer/
        self.image2 = GUIZeroImage("/Users/ivanwidjanarko/Desktop/Escape_Hope!/assets/calvin_bg1.PNG", width=100, height=100)
       
        #This image came from the following website: https://gve-group.com/team-member/wiebe-boer/
        self.image3 = GUIZeroImage("/Users/ivanwidjanarko/Desktop/Escape_Hope!/assets/CalvinKnight.PNG", width=30, height=30)
       
        '''Calls the timer and shows the time that is left. '''      
        Text(box, grid = [0,0], text = "Time:", size = 20, align = 'left', color = 'black')
        self.timer = Text(box, grid = [1,0], text = "60", size = 20, align = 'left', color = 'black')
        self.timer.repeat(1000, self.game_timer)
       
        '''Show the level in the box'''
        Text(box, grid = [3,0], text = "Level:", size = 20, align = 'right', color = 'black')
        self.show_levels = Text(box, grid = [4,0], text = 0, size = 20, align = 'right', color = 'black')
        self.show_levels.repeat(1000, self.show_level)

        '''Shows the score in the box'''
        Text(box, grid = [5,0], text = "Score:", size = 20, align = 'right', color = 'black')
        self.actual_score = Text(box, grid = [6,0], text = 0, size = 20, align = 'right', color = 'black')
        self.actual_score.repeat(1000, self.show_score)


       
        '''Draws the first moving black obstacle'''
        self.obstacle1 = Figure(0, 250, 60, 280, color = "black",vel_x=10)
       
        '''Sets initial position for player'''
        self.player = {
            "x1": 20,
            "y1": 20,
            "x2": 40,
            "y2": 40
            }
       
        '''appends the obstacle to the list of rectangle obstacles'''
        self.rectangle_list.append(self.obstacle1)
        '''repeats the drawings every 100 milliseconds'''
        app.repeat(100, self.animation)
        '''repeats the music every 1 minute'''
        app.repeat(60000, self.play_music)
       
        '''Calls key events for "w" "a" "s" and "d". '''
        self.app.when_key_pressed = self.process_key_event
       
        self.playerinfo = Player(app)
       
    def play_music(self):
        '''allows for music to be played'''
        sound.start()
       
    def animation(self):
        self.drawing.clear()
        '''Adds the background image'''
        add_image_to_drawing(drawing=self.drawing, image=self.image0, x=0, y=0)
       
        '''Adds Hope College image into top left corner'''
        add_image_to_drawing(
            drawing=self.drawing,
            image=self.hopebg,
            x=0, y=0
        )
       
        '''Adds Calvin University image into bottom right corner'''
        add_image_to_drawing(
            drawing=self.drawing,
            image=self.image2,
            x=400, y=400
        )
       
        '''Adds President Boer's face photo into the moving circle player'''
        add_image_to_drawing(
            drawing=self.drawing,
            image=self.image3,
            x = self.player["x1"] , y = self.player["y1"]
        )
        '''adds obstacles to a list and allows for movement,
            and asserts that if obstacles are touched
            then go back to initial position'''
       
        for i in self.rectangle_list:
            i.move(self.drawing)
            i.draw_rectangle(self.drawing)
           
            if i.obstacle_touched(self.player):
                self.player = {
                     "x1": 20,
                     "y1": 20,
                     "x2": 40,
                     "y2": 40
                 }
           
        for i in self.circle_list:
            i.move(self.drawing)
            i.draw_circle(self.drawing)
           
            if i.obstacle_touched(self.player):
                self.player = {
                     "x1": 20,
                     "y1": 20,
                     "x2": 40,
                     "y2": 40
                 }
#            

   
    def process_key_event(self, event):
        '''allows for the key events of "w", "a", "s", "d" to move the player
            and doesnt allow for the user to bounce off the wall'''
        '''elements taken from CS Lecture 12, Slide 25-26'''
        if event.key == 'd':
            if (self.player["x2"] > 480):
                pass
            else:
                self.player["x1"] += 20
                self.player["x2"] += 20
               
        elif event.key == 'a':
            if (self.player["x1"] == 0):
                pass
            else:
                self.player["x1"] -= 20
                self.player["x2"] -= 20

        elif event.key == 'w':
            if (self.player["y1"] == 0):
                pass

            else:
                self.player["y1"] -= 20
                self.player["y2"] -= 20
           
        elif event.key == 's':
            if (self.player["y2"] > 480):
                pass

            else:
                self.player["y1"] += 20
                self.player["y2"] += 20        
       
        '''If the player reaches the endzone, then it moves back to initial position,
            and adds score and level. '''
        if int(self.player["x1"]) in range (380, 520) and int(self.player["y1"]) in range (380, 520):
            self.player["x1"] = 20
            self.player["y1"] = 20
            self.player["x2"] = 40
            self.player["y2"] = 40
            self.actual_score.value = int(self.actual_score.value) + 100
            self.show_levels.value = int(self.show_levels.value) + 1          
       
       
            radius = randint(5, 10)
            rx1 = randint(0, 500)
            ry1 = randint(100, 400)
            rx2 = rx1 + 60
            ry2 = ry1 + 30
           
            cx1 = randint(100, 400)
            cy1 = randint(0, 550)
            cx2 = cx1 + 60
            cy2 = cy1 + 30
           
           
            '''Formula for all random obstacles to produce in the same rectangular forms'''
            '''Elements inspired from the CS Lab 12 draw random figure method'''
            self.random_rectangle = Figure(x1 = rx1, y1 = ry1,
                                x2 = rx2,
                                y2 = ry2,
                                color = get_random_color(), vel_x = randint(10, 20))
           
            '''Formula for all random obstacles to produce in the same circular forms'''
            self.random_circle = Figure(x1 = cx1, y1 = cy1,
                                x2 = cx2,
                                y2 = cy2,
                                 color = get_random_color(), vel_y = randint(10, 20), radius = radius)

            '''Generates the random rectangles and circles appending it from the lists'''
            if self.level % 2 ==0:
                self.rectangle_list.append(self.random_rectangle)
                self.circle_list.append(self.random_circle)
            else:
                self.circle_list.append(self.random_circle)
                self.rectangle_list.append(self.random_rectangle)


    def game_timer(self):
        '''makes a timer for the game'''
        '''elements inspired from https://www.geeksforgeeks.org/how-to-create-a-countdown-timer-using-python/
            a fellow student'''
        if int(self.timer.value) > 0:
            self.timer.value = int(self.timer.value) - 1
           
        '''when timer hits 0 then game will stop'''  
        if int(self.timer.value) == 0:
            self.timer.cancel(self.game_timer)
            sound.terminate()
            self.leaderboard("player_info.txt")
            self.leader_board_show("player_info.txt")
            '''elements from GUIZERO Popup website'''
            play_again = app.yesno(title = "Question", text = "Game Over! Time is up.\n\nWould you like to play again?")

            if play_again == True:
                app.info("Good.", "Good. Never give up")
                sound.start()
                self.reset()
                app.hide()

            else:
                app.error("Ok.", "Okay, see you next time!")
                app.destroy()
   
    def show_score(self):
        '''adds the score'''
        if int(self.player["x1"]) in range (380, 520) and int(self.player["y1"]) in range (380, 520):
            self.actual_score.value = int(self.actual_score.value) + 100
   
    def show_level(self):
        '''adds the level'''
        if int(self.player["x1"]) in range (380, 520) and int(self.player["y1"]) in range (380, 520):
            self.show_levels.value = int(self.show_levels.value) + 1
           
    def reset(self):
        '''if timer hits 0, and player wants to play again,
            then game will run again.'''
        self.rectangle_list = []
        self.circle_list = []
        self.actual_score.value = 0
        self.show_levels.value = 0
        self.rectangle_list.append(self.obstacle1)
       
        self.timer.value = 60
        self.game_timer()
        self.timer.repeat(1000, self.game_timer)
        self.player["x1"] = 20
        self.player["y1"] = 20
        self.player["x2"] = 40
        self.player["y2"] = 40
        app.hide()
       
   

    def leaderboard(self, filename):
        '''elements inspired from https://stackoverflow.com/questions/52448004/leaderboard-from-text-file-in-python'''
        with open("player_info.txt","a+") as file:
            file.write(f'{self.actual_score.value}\n{self.show_levels.value}\n')
           
       
    def leader_board_show(self, filename):
        '''Elements inspired from https://stackoverflow.com/questions/52448004/leaderboard-from-text-file-in-python
           with the help of a classmate'''
       
        score = {}
        leader =  open("player_info.txt", "r")
        line = leader.readlines()
         
        for i in range(len(line)):
            if i % 2 == 0:
                print("Score:", line[i])
                print("Level:", line[i])
                print('-' * 20)  

        print("Highest Level Reached:", max(line[i]))

      
def play_window():
    '''if play again pushbutton is clicked, then game will run again'''
    window = Window(app, width=700, height=700)
   
    Animation(window)
    app.hide()
def quit_window():
    '''if quit pushbutton is clicked, then game will be destroyed.'''
    window = Window(app, width=700, height=700)
    Animation(window)
    app.destroy()
   
     
if __name__ == '__main__':
    '''startpage for game'''
    app = App(width=800, height = 600, bg='maroon')
    Text(app, text="\n\nWELCOME TO", size = 25, color='white')
    Text(app, text="ESCAPE HOPE", size = 50, color='gold')
    Text(app, text="INSTRUCTIONS:",size = 20, color='white')
    Text(app, text = "This game will prove whether you'd be a faithful Knight or not.. \n Try to escape within the limited time and avoid all the temptations \n Hope College offers to return to your one and only home that is \n Calvin University. In fact, our President Boer will be there to help you. \n", size = 20, color='white')
    PushButton(app, text= "I'm READY to fight as a Knight", command=play_window)
    PushButton(app, text="Quit, I am HOPE!", command=quit_window)
    Text(app, text="\n \n Reminders:",size = 15, color='white')
    Text(app, text="1) Temptations = obstacles \n 2) Keys you'll need: 'w', 'a', 's', 'd' \n 3) You'll automatically be taken back \n to Hope if touched by the obstacles.\n 4) PAY ATTENTION TO THE TIMER",size = 15, color='white')
     
   
    app.display()
    sound.terminate()




