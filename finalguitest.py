"""CS 108 Final Project

@author: Ivan Widjanarko (iw3)
@author: Jooha Yoo (jy49)
@date: Fall, 2022
"""

import os
import shutil
import subprocess
from random import randint

from guizero import App, Drawing, Box, Text, Window, PushButton
from guizero.utilities import GUIZeroImage

from finaldrawingtest import Figure
from helpers import get_random_color  # elements came from CS 12 Lab
from playerinfo import Player

# Elements are through the help of Professor Wieringa
# sound comes from https://www.youtube.com/watch?v=XnFlyj9Rn8

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(BASE_DIR, "assets")
MUSIC_FILE = os.path.join(BASE_DIR, "birabutokingdom.mp3")

GAME_SECONDS = 60
CANVAS = 500
STEP = 20
PLAYER_SIZE = 30
START_POS = (20, 20)
TICK_MS = 50


class Music:
    """Plays the background song on loop with macOS `afplay` (silent if unavailable)."""

    def __init__(self, path):
        self.path = path
        self.proc = None
        self.enabled = shutil.which("afplay") is not None and os.path.exists(path)

    def start(self):
        if self.enabled and (self.proc is None or self.proc.poll() is not None):
            self.proc = subprocess.Popen(["afplay", self.path],
                                         stdout=subprocess.DEVNULL,
                                         stderr=subprocess.DEVNULL)

    def stop(self):
        if self.proc is not None and self.proc.poll() is None:
            self.proc.terminate()
        self.proc = None


music = Music(MUSIC_FILE)


# Elements are through the help of Professor Wieringa
def add_image_to_drawing(drawing, image, x, y, anchor="nw", **kwargs):
    return drawing.tk.create_image(x, y, image=image.tk_image, anchor=anchor, **kwargs)


def load_image(name, size):
    return GUIZeroImage(os.path.join(ASSETS, name), width=size[0], height=size[1])


class Animation:

    def __init__(self, window, app):
        self.app = app
        self.window = window
        window.title = "ESCAPE HOPE"
        window.bg = "white"

        # box for the timer, level and score
        box = Box(window, width=CANVAS, height=50, align="top")
        self.drawing = Drawing(window, width=CANVAS, height=CANVAS)
        self.drawing.bg = "white"

        # This following image came from: https://hope.edu/offices/public-affairs-marketing/downloadable-athletics-logos.html
        self.image0 = load_image("background.PNG", (CANVAS, CANVAS))
        self.hopebg = load_image("hope_background.PNG", (100, 100))
        # Calvin image: https://calvin.edu/offices-services/communications-marketing/tools-resources/master-logos//
        self.image2 = load_image("calvin_bg1.PNG", (100, 100))
        # Player image: https://gve-group.com/team-member/wiebe-boer/
        self.image3 = load_image("CalvinKnight.PNG", (PLAYER_SIZE, PLAYER_SIZE))

        Text(box, text="Time:", size=20, align="left")
        self.timer = Text(box, text=str(GAME_SECONDS), size=20, align="left")
        Text(box, text="  Level:", size=20, align="left")
        self.show_levels = Text(box, text="0", size=20, align="left")
        Text(box, text="  Score:", size=20, align="left")
        self.actual_score = Text(box, text="0", size=20, align="left")

        self.playerinfo = Player(app)
        self.seconds_left = GAME_SECONDS
        self.level = 0
        self.score = 0
        self.running = True
        self.rectangle_list = []
        self.circle_list = []
        self.player = {}
        self.new_game()

        # game loop, countdown and music loop
        window.repeat(TICK_MS, self.animation)
        window.repeat(1000, self.game_timer)
        window.repeat(2000, music.start)

        window.when_key_pressed = self.process_key_event
        window.focus()

    # ---------------------------------------------------------------- state
    def reset_player(self):
        x, y = START_POS
        self.player = {"x1": x, "y1": y,
                       "x2": x + PLAYER_SIZE, "y2": y + PLAYER_SIZE}

    def new_game(self):
        '''Resets everything for a fresh game'''
        self.level = 0
        self.score = 0
        self.seconds_left = GAME_SECONDS
        self.timer.value = str(GAME_SECONDS)
        self.show_levels.value = "0"
        self.actual_score.value = "0"
        # the first moving black obstacle
        self.rectangle_list = [Figure(0, 250, 60, 280, color="black", vel_x=5)]
        self.circle_list = []
        self.reset_player()
        self.running = True
        music.start()

    # ------------------------------------------------------------- drawing
    def animation(self):
        if not self.running:
            return
        self.drawing.clear()
        add_image_to_drawing(self.drawing, self.image0, 0, 0)
        # Hope College image in the top left corner
        add_image_to_drawing(self.drawing, self.hopebg, 0, 0)
        # Calvin University image in the bottom right corner
        add_image_to_drawing(self.drawing, self.image2, CANVAS - 100, CANVAS - 100)

        hit = False
        for fig in self.rectangle_list:
            fig.move()
            fig.draw_rectangle(self.drawing)
            hit = hit or fig.obstacle_touched(self.player)
        for fig in self.circle_list:
            fig.move()
            fig.draw_circle(self.drawing)
            hit = hit or fig.obstacle_touched(self.player)

        # player is drawn last so it appears on top of obstacles
        add_image_to_drawing(self.drawing, self.image3,
                             self.player["x1"], self.player["y1"])

        if hit:  # touched an obstacle: back to Hope
            self.reset_player()

    # -------------------------------------------------------------- input
    def process_key_event(self, event):
        '''w, a, s, d move the player; the player cannot leave the canvas'''
        if not self.running:
            return
        key = event.key.lower()
        p = self.player
        if key == 'd' and p["x2"] + STEP <= CANVAS:
            p["x1"] += STEP
            p["x2"] += STEP
        elif key == 'a' and p["x1"] - STEP >= 0:
            p["x1"] -= STEP
            p["x2"] -= STEP
        elif key == 'w' and p["y1"] - STEP >= 0:
            p["y1"] -= STEP
            p["y2"] -= STEP
        elif key == 's' and p["y2"] + STEP <= CANVAS:
            p["y1"] += STEP
            p["y2"] += STEP

        # reaching Calvin: back to start, +score, +level, more obstacles
        if p["x1"] >= CANVAS - 120 and p["y1"] >= CANVAS - 120:
            self.reach_goal()

    def reach_goal(self):
        self.reset_player()
        self.level += 1
        self.score += 100
        self.show_levels.value = str(self.level)
        self.actual_score.value = str(self.score)

        # Obstacles spawn outside the Hope/Calvin zones so they never trap the player
        # Elements inspired from the CS Lab 12 draw random figure method
        rx1 = randint(0, 440)
        ry1 = randint(110, 360)
        self.rectangle_list.append(
            Figure(rx1, ry1, rx1 + 60, ry1 + 30, color=get_random_color(),
                   vel_x=choice_dir() * randint(4, 10)))

        cx1 = randint(110, 360)
        cy1 = randint(0, 470)
        self.circle_list.append(
            Figure(cx1, cy1, cx1 + 30, cy1 + 30, radius=15, color=get_random_color(),
                   vel_y=choice_dir() * randint(4, 10)))

    # -------------------------------------------------------------- timer
    def game_timer(self):
        '''countdown; when it hits 0 the game is over'''
        if not self.running:
            return
        self.seconds_left -= 1
        self.timer.value = str(self.seconds_left)
        if self.seconds_left <= 0:
            self.game_over()

    def game_over(self):
        self.running = False
        music.stop()
        self.playerinfo.save(self.score, self.level)
        summary = self.playerinfo.summary((self.score, self.level))
        self.app.info("Leaderboard", summary)
        # elements from GUIZERO Popup website
        play_again = self.app.yesno("Question",
                                    "Game Over! Time is up.\n\nWould you like to play again?")
        if play_again:
            self.app.info("Good.", "Good. Never give up")
            self.new_game()
            self.window.focus()
        else:
            self.app.error("Ok.", "Okay, see you next time!")
            quit_game()


def choice_dir():
    return 1 if randint(0, 1) else -1


def quit_game():
    music.stop()
    app.destroy()


def play_window():
    '''opens the game window and hides the start page'''
    global game_window
    if game_window is not None:
        return
    app.hide()
    game_window = Window(app, width=700, height=650)
    game_window.tk.protocol("WM_DELETE_WINDOW", quit_game)
    Animation(game_window, app)


game_window = None

if __name__ == '__main__':
    '''startpage for game'''
    app = App(width=800, height=600, bg='maroon')
    app.tk.protocol("WM_DELETE_WINDOW", quit_game)
    Text(app, text="\n\nWELCOME TO", size=25, color='white')
    Text(app, text="ESCAPE HOPE", size=50, color='gold')
    Text(app, text="INSTRUCTIONS:", size=20, color='white')
    Text(app, text="This game will prove whether you'd be a faithful Knight or not.. \n Try to escape within the limited time and avoid all the temptations \n Hope College offers to return to your one and only home that is \n Calvin University. In fact, our President Boer will be there to help you. \n", size=20, color='white')
    PushButton(app, text="I'm READY to fight as a Knight", command=play_window)
    PushButton(app, text="Quit, I am HOPE!", command=quit_game)
    Text(app, text="\n \n Reminders:", size=15, color='white')
    Text(app, text="1) Temptations = obstacles \n 2) Keys you'll need: 'w', 'a', 's', 'd' \n 3) You'll automatically be taken back \n to Hope if touched by the obstacles.\n 4) PAY ATTENTION TO THE TIMER", size=15, color='white')

    app.display()
    music.stop()
