// ESCAPE HOPE - web port of the guizero game.
// Authors: Ivan Widjanarko (iw3), Jooha Yoo (jy49)
(() => {
  const SIZE = 500, STEP = 20, PLAYER = 30, START = [20, 20], TICK = 50, GAME_SECONDS = 60;
  const IMMUNE_MS = 1000, CHASER_FROM_LEVEL = 6;
  // Safe zones: Hope (start) and Calvin (goal). Obstacles can never enter these.
  const SAFE = [{ x: 0, y: 0, w: 125, h: 125 }, { x: SIZE - 125, y: SIZE - 125, w: 125, h: 125 }];
  const $ = (id) => document.getElementById(id);
  const canvas = $('canvas'), ctx = canvas.getContext('2d');

  const img = {};
  const files = { bg: 'background', hope: 'hope_background', calvin: 'calvin_bg1', knight: 'knight_clear',
    wide: 'stone_wide', square: 'stone_square', circle: 'stone_circle', triangle: 'stone_triangle' };
  for (const [k, f] of Object.entries(files)) { img[k] = new Image(); img[k].src = `assets/${f}.png`; }
  const music = new Audio('music.mp3');
  music.loop = true;
  let muted = false;

  const rand = (a, b) => Math.floor(Math.random() * (b - a + 1)) + a;
  const dir = () => (Math.random() < 0.5 ? -1 : 1);
  const overlap = (a, b) => a.x < b.x + b.w && a.x + a.w > b.x && a.y < b.y + b.h && a.y + a.h > b.y;
  const inSafe = (box) => SAFE.some((z) => overlap(box, z));

  // sprite -> [width, height] on screen
  const SPRITES = { wide: [64, 31], square: [34, 34], circle: [34, 34], triangle: [34, 30] };

  class Figure {
    // kind: 'wide' (horizontal patrol), 'circle'/'square' (vertical patrol), 'triangle' (chaser)
    constructor(kind, x, y, { vx = 0, vy = 0, speed = 0 } = {}) {
      [this.w, this.h] = SPRITES[kind];
      Object.assign(this, { kind, x, y, vx, vy, speed });
    }
    box() { // slightly smaller than the sprite so hits feel fair
      return { x: this.x + 4, y: this.y + 4, w: this.w - 8, h: this.h - 8 };
    }
    // move one axis at a time; walls and safe zones reflect the obstacle
    step(dx, dy, bounce) {
      this.x += dx;
      if (this.x < 0 || this.x + this.w > SIZE || inSafe(this)) {
        this.x -= dx;
        if (bounce) this.vx = -this.vx;
      }
      this.y += dy;
      if (this.y < 0 || this.y + this.h > SIZE || inSafe(this)) {
        this.y -= dy;
        if (bounce) this.vy = -this.vy;
      }
    }
    move() {
      if (this.kind === 'triangle') { // chaser: heads straight for the player
        const dx = player.x + PLAYER / 2 - (this.x + this.w / 2);
        const dy = player.y + PLAYER / 2 - (this.y + this.h / 2);
        const d = Math.hypot(dx, dy) || 1;
        this.step((dx / d) * this.speed, (dy / d) * this.speed, false);
      } else {
        this.step(this.vx, this.vy, true);
      }
    }
    touches(p) { return overlap(this.box(), { x: p.x + 4, y: p.y + 4, w: PLAYER - 8, h: PLAYER - 8 }); }
    draw() { ctx.drawImage(img[this.kind], this.x, this.y, this.w, this.h); }
  }

  // random position outside the safe zones (and at least minDist away from the player)
  function randomSpot(kind, ranges, minDist = 0) {
    const [w, h] = SPRITES[kind];
    for (let i = 0; i < 200; i++) {
      const x = rand(ranges.x0, ranges.x1 - w), y = rand(ranges.y0, ranges.y1 - h);
      const box = { x: x - 6, y: y - 6, w: w + 12, h: h + 12 };
      if (inSafe(box)) continue;
      if (Math.hypot(x + w / 2 - player.x, y + h / 2 - player.y) < minDist) continue;
      return [x, y];
    }
    return [SIZE / 2, SIZE / 2];
  }

  let player, figures, level, score, seconds, running = false, loop, clock, playerName = 'Knight', immuneUntil = 0;

  const show = (id) => ['start', 'game', 'over'].forEach((s) => $(s).classList.toggle('hidden', s !== id));
  const resetPlayer = () => { player = { x: START[0], y: START[1] }; };
  const hud = () => { $('time').textContent = seconds; $('level').textContent = level; $('score').textContent = score; };

  function startGame() {
    level = 0; score = 0; seconds = GAME_SECONDS; immuneUntil = 0;
    resetPlayer();
    figures = [new Figure('wide', 150, 250, { vx: 5 })];
    hud(); show('game');
    running = true;
    if (!muted) music.play().catch(() => {});
    clearInterval(loop); clearInterval(clock);
    loop = setInterval(frame, TICK);
    clock = setInterval(() => { seconds--; hud(); if (seconds <= 0) gameOver(); }, 1000);
  }

  function frame() {
    if (!running) return;
    const now = performance.now();
    const immune = now < immuneUntil;
    ctx.drawImage(img.bg, 0, 0, SIZE, SIZE);
    ctx.drawImage(img.hope, 0, 0, 100, 100);
    ctx.drawImage(img.calvin, SIZE - 100, SIZE - 100, 100, 100);
    let hit = false;
    for (const f of figures) {
      f.move(); f.draw();
      if (!immune && f.touches(player)) hit = true;
    }
    // player is drawn last; blinks while immune. Sprite keeps its aspect ratio (transparent background).
    const kw = img.knight.naturalWidth / img.knight.naturalHeight * 34;
    const blink = immune && Math.floor(now / 100) % 2 === 0;
    ctx.save();
    ctx.globalAlpha = blink ? 0.35 : 1;
    ctx.drawImage(img.knight, player.x + (PLAYER - kw) / 2, player.y - 2, kw, 34);
    ctx.restore();
    if (hit) { resetPlayer(); immuneUntil = now + IMMUNE_MS; } // back to Hope + 1s immunity
  }

  function press(key) {
    if (!running) return;
    const p = player;
    if (key === 'd' && p.x + PLAYER + STEP <= SIZE) p.x += STEP;
    else if (key === 'a' && p.x - STEP >= 0) p.x -= STEP;
    else if (key === 'w' && p.y - STEP >= 0) p.y -= STEP;
    else if (key === 's' && p.y + PLAYER + STEP <= SIZE) p.y += STEP;
    if (p.x >= SIZE - 120 && p.y >= SIZE - 120) reachGoal();
  }

  function reachGoal() {
    resetPlayer(); level++; score += 100; hud();
    // horizontal patroller (stone slab)
    let [x, y] = randomSpot('wide', { x0: 0, x1: SIZE, y0: 60, y1: 440 });
    figures.push(new Figure('wide', x, y, { vx: dir() * rand(4, 9) }));
    // vertical patroller (stone circle or square)
    const kind = Math.random() < 0.5 ? 'circle' : 'square';
    [x, y] = randomSpot(kind, { x0: 60, x1: 440, y0: 0, y1: SIZE });
    figures.push(new Figure(kind, x, y, { vy: dir() * rand(4, 9) }));
    // after level 5, a slow stone triangle starts far away and chases the player
    if (level >= CHASER_FROM_LEVEL) {
      [x, y] = randomSpot('triangle', { x0: 0, x1: SIZE, y0: 0, y1: SIZE }, 300);
      const speed = Math.min(1.2 + 0.15 * (level - CHASER_FROM_LEVEL), 2.6); // px per tick, slower than patrollers
      figures.push(new Figure('triangle', x, y, { speed }));
    }
  }

  async function gameOver() {
    running = false;
    clearInterval(loop); clearInterval(clock);
    music.pause(); music.currentTime = 0;
    $('result').textContent = `Time is up, ${playerName}! Score: ${score} (level ${level})`;
    show('over');
    renderTop3(await submitScore());
  }

  // ---- leaderboard (global via Netlify Function, local fallback) ----
  const LOCAL_KEY = 'escape-hope-top3';
  const merge = (list, entry) => [...list, entry].sort((a, b) => b.score - a.score).slice(0, 3);
  const localTop = () => { try { return JSON.parse(localStorage.getItem(LOCAL_KEY)) || []; } catch { return []; } };

  async function fetchTop3() {
    try {
      const r = await fetch('/api/scores');
      if (!r.ok) throw new Error();
      return (await r.json()).top3;
    } catch { return localTop(); }
  }

  async function submitScore() {
    const entry = { name: playerName, score, level };
    if (score > 0) {
      localStorage.setItem(LOCAL_KEY, JSON.stringify(merge(localTop(), entry)));
      try {
        const r = await fetch('/api/scores', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(entry) });
        if (r.ok) return (await r.json()).top3;
      } catch { /* offline / no backend: use local */ }
    }
    return fetchTop3();
  }

  function renderTop3(list) {
    document.querySelectorAll('.top3').forEach((ol) => {
      ol.replaceChildren();
      if (!list.length) { const li = document.createElement('li'); li.textContent = 'No scores yet - be the first!'; ol.append(li); }
      for (const e of list) {
        const li = document.createElement('li');
        li.textContent = `${e.name} - ${e.score} pts (level ${e.level})`; // textContent: safe from XSS
        ol.append(li);
      }
    });
  }

  // ---- wiring ----
  $('play').onclick = () => { playerName = $('name').value.trim().slice(0, 12) || 'Knight'; startGame(); };
  $('again').onclick = startGame;
  $('quit').onclick = async () => { show('start'); renderTop3(await fetchTop3()); };
  $('mute').onclick = () => { muted = !muted; $('mute').textContent = muted ? '🔇' : '🔊'; muted ? music.pause() : running && music.play(); };
  document.querySelectorAll('.pad button').forEach((b) => (b.onclick = () => press(b.dataset.k)));
  addEventListener('keydown', (e) => {
    const map = { w: 'w', a: 'a', s: 's', d: 'd', ArrowUp: 'w', ArrowLeft: 'a', ArrowDown: 's', ArrowRight: 'd' };
    const k = map[e.key] || map[e.key.toLowerCase()];
    if (k && running) { e.preventDefault(); press(k); }
  });

  fetchTop3().then(renderTop3);
})();
