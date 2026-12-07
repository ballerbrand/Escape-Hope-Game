# 🛡️ Escape Hope

**Escape Hope** is a fast, arcade-style browser game. It was my first project: I built it for my Introduction to Programming class (CS 108, Calvin University) with my teammate Jooha Yoo. It started as a Python desktop game and I later ported it to the web.

## The story

Hope College is Calvin University's biggest rival, so you play as a Calvin Knight who is stuck deep in enemy territory at Hope. Your mission is to **escape Hope** and make it back to your one and only home: **Calvin University**. President Boer is waiting there to help you.

You have **60 seconds**. The stone "temptations" Hope throws at you are in the way. If one touches you, you're sent straight back to Hope.

## How to play

| Control | Action |
| --- | --- |
| `W` `A` `S` `D` or arrow keys | Move the Knight |
| On-screen arrows | Move on phones and tablets |

- Start in the **Hope** corner (top left) and reach **Calvin** (bottom right).
- Every escape gives you **+100 points** and **+1 level**, and the next level is harder.
- Obstacles can never enter the Hope or Calvin safe zones.
- Getting hit sends you back to Hope, but you get **1 second of immunity** (the Knight blinks).
- **After level 5, stone triangles chase you.** They're slower than the other obstacles and start far away, but they never stop coming.
- The **Top 3 scores of all time** are on the leaderboard.

## Tech stack

**Web version (what's deployed)**
- HTML5 Canvas, vanilla JavaScript and CSS (no frameworks)
- [Netlify](https://www.netlify.com/) for hosting
- Netlify Functions and [Netlify Blobs](https://docs.netlify.com/blobs/overview/) for the global top-3 leaderboard (`/api/scores`)

**Original desktop version**
- Python 3
- [guizero](https://lawsie.github.io/guizero/) (a Tk wrapper) with Pillow for images

## Project structure

```
web/                      Browser game (deployed to Netlify)
  index.html, game.js, style.css, assets/, music.mp3
netlify/functions/        Leaderboard API (scores.mjs)
netlify.toml              Netlify config
finalguitest.py           Python / guizero game
finaldrawingtest.py       Obstacle class for the Python game
playerinfo.py             Score saving for the Python game
helpers.py                Helper functions from the CS lab
tools_make_sprites.py     Builds the transparent knight and stone sprites
```

## Run it locally

**Web version**
```bash
cd web
python3 -m http.server 8000
# open http://127.0.0.1:8000
```
Locally the leaderboard falls back to your browser's storage. The shared global top 3 works once the game is deployed on Netlify.

**Python version**
```bash
python3 -m venv .venv
.venv/bin/pip install guizero pillow
.venv/bin/python finalguitest.py
```
Music in the Python version uses macOS `afplay`.

## Deploy to Netlify

1. Push this repo to GitHub.
2. In Netlify, choose **Add new site → Import from Git** and pick the repo.
3. Deploy. `netlify.toml` already sets the publish folder (`web`) and the functions folder.

## Credits

- Created by **Ivan Widjanarko** and **Jooha Yoo** (Fall 2022).
- Helper code is adapted from CS 108 lab materials. Thanks to Professor Wieringa for guidance.
- Hope and Calvin logos belong to their respective institutions and are used here for a school project and for fun.
- Music: *Birabu Tou Kingdom*.

> *Never give up. Go Knights!* ⚔️
