"""The pixel art for the profile README: a title screen from my game, section title bars, panels for About, experience,
the arcade, the tech stack, side projects and contact, plus pixel buttons.

Every panel with text also comes in a phone-sized version (*-narrow.svg) that the README swaps in on small
screens, so the pixel text never shrinks to an unreadable size.

The look is calm on purpose: one dark navy panel style, cream text, green labels, soft yellow only for a few
key numbers, short lines, and slow, faint animation.

Usage: python3 scripts/retro_art.py   (writes art/pixel/*.svg)
"""
import html
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from retro_kit import FONT, Text, frame, runs_path, sprite_paths  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "art", "pixel")

# ---------------------------------------------------------------- palette (kept small and soft)
INK = "#1b1325"
PANEL, EDGE = "#0f1629", "#30405f"
CREAM, MUTED = "#fff1e8", "#9aa3c7"
GREEN, YELLOW = "#7ee787", "#f3ef7d"
NAVY, NAVY_HI = "#1d2b53", "#2f4380"
WIDE, NARROW = 846, 360  # 846 px is GitHub's README column on desktop, so art pixels land on screen pixels


# ---------------------------------------------------------------- content (edit the words here)
HERO_ROLE = "FULL-STACK SOFTWARE DEVELOPER"
HERO_LINES = [
    "> hey, I'm Mohit. I build AI chat apps end to end",
    "> serverless, event-driven backends on AWS",
    "> LLM endpoints, LangChain agents, vector search",
    "> in-app payments on iOS and Android",
    "> 2+ years shipping to production",
]
HERO_LINES_NARROW = [  # at most 23 characters, so the line and its cursor sit inside the title card
    "> I build AI chat apps",
    "> serverless on AWS",
    "> LLM agents, LangChain",
    "> in-app payments",
    "> 2+ years in prod",
]

ABOUT_TEXT = ("I build AI chat apps with **20M+** visits a month and **600K+** installs, end to end: "
              "serverless backends on AWS, LLM endpoints, in-app payments and the web and mobile apps on top.")
ABOUT_FACTS = [
    ("NOW", "Software Developer at 4 Way Technologies"),
    ("BUILDING", "SpicyChat AI · PixelChat AI · ChatReal AI"),
    ("STUDIED", "B.Tech CSE, MAIT Delhi (2024) · CGPA 8.7"),
    ("BASED IN", "Gurgaon, India"),
]

JOB = {
    "company": "4 WAY TECHNOLOGIES",
    "when": "AUG 2024 - NOW",
    "role": "Software Developer · Delhi, India",
    "blocks": [
        {"name": "SPICYCHAT AI & PIXELCHAT AI", "sub": "AI character chat platforms, built for NextDay AI",
         "badges": ["20M+ VISITS/MO", "600K+ INSTALLS"],
         "bullets": [
             "Backend and frontend, end to end, on web, iOS and Android",
             "Serverless microservices on AWS Lambda, API Gateway and DynamoDB",
             "Event-driven jobs on EventBridge, SQS and Step Functions",
             "Content moderation and payments features for SpicyChat",
             "Localization in 9 languages, cached on Cloudflare's CDN",
             "Premium content via Contentful + GraphQL, no app release",
         ],
         "short": [
             "Full-stack on web, iOS and Android",
             "Serverless on AWS Lambda and DynamoDB",
             "Async jobs on SQS and Step Functions",
             "Moderation and payments features",
             "Localization in 9 languages",
         ]},
        {"name": "CHATREAL AI", "sub": "In-house AI companion app with 3D characters",
         "badges": ["IOS + ANDROID"],
         "bullets": [
             "In-app purchases and subscriptions, verified server-side",
             "Real-time renewals and cancellations via Google Cloud Pub/Sub",
             "NestJS APIs with rate limits on chat and LLM endpoints",
         ],
         "short": [
             "In-app subscriptions, verified server-side",
             "Real-time renewals via GCP Pub/Sub",
             "Rate-limited chat and LLM APIs",
         ]},
    ],
    "footer": "Private client code, but happy to walk you through the design.",
}

ARCADE_TITLE = "PUSH TO PROD"
ARCADE_TEXT = ("A tiny Mario-style platformer I built from scratch. Stomp bugs, grab coffee and carry "
               "your code from localhost to production.")
ARCADE_NOTE = "Canvas and Web Audio, no libraries. A bot plays every level to prove it can be beaten. Works on phones too."

STACK = [
    ("LANGUAGES", ["TypeScript", "JavaScript", "Python", "SQL", "C++"]),
    ("BACKEND", ["Node.js", "NestJS", "Express", "REST", "GraphQL", "Socket.IO", "Microservices"]),
    ("AI & LLM", ["LLM integration", "LangChain", "Agent workflows", "ChromaDB"]),
    ("CLOUD", ["AWS Lambda", "API Gateway", "DynamoDB", "S3", "SQS", "EventBridge", "Step Functions",
               "CloudWatch", "Serverless", "GCP Pub/Sub", "Cloudflare"]),
    ("WEB & MOBILE", ["React", "React Native", "Next.js", "In-app purchases"]),
    ("DATA & CMS", ["PostgreSQL", "MySQL", "MongoDB", "ClickHouse", "Databricks", "Contentful"]),
    ("DEVOPS", ["Docker", "GitHub Actions", "Jest", "Postman", "Git"]),
]

PROJECTS = [
    ("chat-pulse", "CHAT-PULSE", "chat", "Real-time chat with JWT auth, group chats and read receipts",
     ["React", "Chakra UI", "Node.js", "Express", "Socket.IO", "MongoDB"]),
    ("car-pricing-api", "CAR PRICING API", "car", "NestJS API that prices used cars from approved sale reports",
     ["NestJS", "TypeScript", "TypeORM", "SQLite", "Jest"]),
    ("blogpulse", "BLOGPULSE", "page", "Markdown blog on Next.js with static generation and an API",
     ["Next.js", "React", "MongoDB", "Markdown"]),
    ("expensify", "EXPENSIFY", "coin", "Expense manager with Google sign-in and Firebase sync",
     ["React", "Redux", "Firebase", "Jest", "Webpack"]),
]

CONTACT_TEXT = "Always happy to talk about AI chat backends, serverless on AWS and in-app payments."
CONTACT_NOTE = "mohitpal2621@gmail.com · Gurgaon, India"
SCORES_TITLE = "HIGH SCORES"
HIGH_SCORES = [  # rank, score, what it counts (at most 15 characters, so a row fits a phone), said aloud
    ("1ST", "20M+", "VISITS A MONTH", "20M+ visits a month"),
    ("2ND", "600K+", "APP INSTALLS", "600K+ app installs"),
    ("3RD", "340+", "LEETCODE SOLVES", "340+ LeetCode problems solved"),
    ("4TH", "2+", "YEARS IN PROD", "2+ years shipping to production"),
]
NEXT_UP = ("5TH", "???", "YOUR TEAM NEXT?", "your team next?")
SCORE_COLOURS = ["#ffec27", "#ffa300", "#ff77a8", "#29adff", "#00e436", "#ff6c24"]  # the game's, top row first

SECTIONS = [  # anchor, title, icon
    ("about", "ABOUT ME", "about"),
    ("experience", "WHAT I'VE SHIPPED", "shipped"),
    ("arcade", "ARCADE", "arcade"),
    ("stack", "TECH STACK", "stack"),
    ("projects", "SIDE PROJECTS", "projects"),
    ("activity", "ACTIVITY", "activity"),
    ("contact", "LET'S CONNECT", "contact"),
]
NAV = [("about", "ABOUT"), ("experience", "EXPERIENCE"), ("arcade", "ARCADE"), ("stack", "STACK"),
       ("projects", "PROJECTS"), ("activity", "ACTIVITY"), ("contact", "CONTACT")]


# ---------------------------------------------------------------- small helpers
def save(name, svg_text):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
        fh.write(svg_text)


def check_text(*strings):
    missing = {c for s in strings for c in s if c != " " and c not in FONT}
    if missing:
        raise ValueError(f"the pixel font has no glyph for {sorted(missing)}")


def doc(W, H, body, defs, title, desc=""):
    d = f'<desc id="d">{html.escape(desc)}</desc>' if desc else ""
    lab = "t d" if desc else "t"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
            f'aria-labelledby="{lab}"><title id="t">{html.escape(title)}</title>{d}<defs>{defs}</defs>'
            f'<g shape-rendering="crispEdges">{body}</g></svg>\n')


def panel(W, H):
    return frame(2, 2, W - 10, H - 10, PANEL, EDGE, shadow="#000000")


SHINE = ('<linearGradient id="shine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
         '<stop offset=".5" stop-color="#fff" stop-opacity=".05"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>')


def shine(W, H, dur=10):
    """A faint light that glides across a panel every few seconds."""
    return (f'<rect x="-120" y="6" width="90" height="{H - 18}" fill="url(#shine)">'
            f'<animate attributeName="x" values="-120;-120;{W};{W}" keyTimes="0;.62;.9;1" dur="{dur}s" repeatCount="indefinite"/></rect>')


def anim_discrete(values, dur, begin=0, attr="opacity"):
    n = len(values)
    times = ";".join(f"{i / n:.4f}" for i in range(n))
    b = f' begin="{-begin:g}s"' if begin else ""
    return (f'<animate attributeName="{attr}" calcMode="discrete" values="{";".join(map(str, values))}" '
            f'keyTimes="{times}" dur="{dur:g}s"{b} repeatCount="indefinite"/>')


# ---------------------------------------------------------------- rich text: "plain **highlight** plain", wrapped
def segments(text):
    out = []
    for i, part in enumerate(re.split(r"\*\*", text)):
        for tok in re.split(r"( )", part):
            if tok:
                out.append((tok, i % 2 == 1))
    return out


def wrap(text, width):
    lines, cur, n = [], [], 0
    for tok, hl in segments(text):
        if tok == " ":
            if cur:
                cur.append((tok, hl))
                n += 1
            continue
        if n + len(tok) > width and cur:
            while cur and cur[-1][0] == " ":
                cur.pop()
            lines.append(cur)
            cur, n = [], 0
        cur.append((tok, hl))
        n += len(tok)
    while cur and cur[-1][0] == " ":
        cur.pop()
    if cur:
        lines.append(cur)
    return lines


def draw_segs(T, segs, x, y, base, hl, scale=2, anchor="start"):
    n = sum(len(t) for t, _ in segs)
    if anchor == "middle":
        x -= T.width("x" * n, scale) / 2
    elif anchor == "end":
        x -= T.width("x" * n, scale)
    runs = []
    for tok, h in segs:
        if runs and runs[-1][1] == h:
            runs[-1][0] += tok
        else:
            runs.append([tok, h])
    out, pos = [], 0
    for s, h in runs:
        if s.strip():
            out.append(T(s, x + pos * 6 * scale, y, hl if h else base, scale))
        pos += len(s)
    return "".join(out)


def paragraph(T, text, x, y, width, base=CREAM, hl=YELLOW, scale=2, lh=26, anchor="start"):
    check_text(text.replace("**", ""))
    lines = wrap(text, width)
    body = "".join(draw_segs(T, segs, x, y + i * lh, base, hl, scale, anchor) for i, segs in enumerate(lines))
    return body, y + len(lines) * lh


def chip(T, label, x, y, color=CREAM, h=24):
    w = T.width(label, 2) + 20
    return (f'<rect x="{x + 3}" y="{y + 3}" width="{w}" height="{h}" fill="#000"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{NAVY}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="2" fill="{NAVY_HI}"/>'
            + T(label, x + 10, y + (h - 14) // 2 + 1, color, 2)), w


def chip_width(T, label):
    return T.width(label, 2) + 20


def chips(T, items, x, y, x_max, color=CREAM, gap=8, row_gap=6, h=24):
    out, cx, cy = [], x, y
    for it in items:
        w = chip_width(T, it)
        if cx + w > x_max and cx > x:
            cx, cy = x, cy + h + row_gap
        s, _ = chip(T, it, cx, cy, color, h)
        out.append(s)
        cx += w + gap
    return "".join(out), cy + h


# ---------------------------------------------------------------- pixel canvas for the little scenes
class Canvas:
    """A tiny pixel buffer that turns into one merged <path> per colour."""

    def __init__(self, w, h):
        self.w, self.h = w, h
        self.px = [[None] * w for _ in range(h)]

    def rect(self, x, y, w, h, c):
        for yy in range(max(0, y), min(self.h, y + h)):
            for xx in range(max(0, x), min(self.w, x + w)):
                self.px[yy][xx] = c

    def dot(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.px[y][x] = c

    def sprite(self, x, y, rows, key):
        for ry, row in enumerate(rows):
            for rx, ch in enumerate(row):
                c = key.get(ch)
                if c:
                    self.dot(x + rx, y + ry, c)

    def svg(self):
        by = {}
        for y, row in enumerate(self.px):
            x = 0
            while x < self.w:
                c = row[x]
                if c is None:
                    x += 1
                    continue
                s = x
                while x < self.w and row[x] == c:
                    x += 1
                by.setdefault(c, []).append(f"M{s} {y}h{x - s}v1h-{x - s}z")
        return "".join(f'<path fill="{c}" d="{"".join(d)}"/>' for c, d in by.items())


def layer(rows, key, x=0, y=0):
    out = []
    for ch, col in key.items():
        d = runs_path(rows, ch, x, y)
        if d and col:
            out.append(f'<path fill="{col}" d="{d}"/>')
    return "".join(out)


# ---------------------------------------------------------------- the hero: my game's title screen
# The README opens on the title screen of PUSH TO PROD, set in the game's night world: the same palette,
# tiles, sprites and logo lettering as docs/game, so the profile and the game read as one thing. The whole
# picture links to the game. Its motion is CSS, so a device that asks for reduced motion gets the still
# frame, and the still frame is a finished picture on its own.
GP = 4  # one game pixel is 4 px here: tiles, sprites and the logo share one grid

NIGHT_SKY = ["#0c1022", "#111d35", "#152448", "#1d2b53", "#25356b"]
NIGHT_TILE = {"g": "#29adff", "G": "#065ab5", "d": "#5f574f", "D": "#3a3640"}
GAME_BLUE = "#29adff"
LOGO = "MOHIT PAL"
LOGO_BANDS = ["#ffec27", "#ffec27", "#ffa300", "#ff6c24"]  # the game's title colours, top to bottom
# the game stamps its logo outline one pixel all round and three pixels deep underneath
LOGO_RIM = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (1, -1), (-1, 1), (1, 1),
            (0, 2), (1, 2), (-1, 2), (0, 3), (1, 3), (-1, 3)]
HI_SCORE = [("HI-SCORE ", CREAM), ("20M+", YELLOW), (" VISITS/MO", CREAM)]
PLAY = {False: "▶ CLICK TO PLAY", True: "▶ TAP TO PLAY"}

# ---- sprites, copied from docs/game/art.js
HERO_KEY = {"k": INK, "h": "#2e1f27", "s": "#d58c5d", "R": "#ff004d", "r": "#be1250", "c": "#29adff",
            "C": "#065ab5", "w": "#fff1e8", "j": "#1d2b53", "f": "#fff1e8"}
HEAD = [
    "................",
    "....kkkkkkk.....",
    "...kRRRRRRRk....",
    "..kRhhhhhhhhk...",
    "..kRhhhhhhhhhk..",
    "..krrhhhsssssk..",
    "..krrhhssssksk..",
    "..krrhsssssksk..",
    "...khsssssssk...",
    "....kksssskk....",
]
TORSO = ["...kcccwwccck...", "..kccccccccck...", "..kCcccccccCsk..", "..kCCCCCCCCkk..."]
RUN = [HEAD + TORSO + legs for legs in ([".kjjjk..kjjjk...", "kfffk....kfffk.."],
                                        ["....kjjjjjk.....", "....kffffk......"],
                                        ["..kjjjkkjjjk....", ".kfffk..kfffk..."])]
JUMP = HEAD + ["..kkcccwwccckk..", ".kscccccccccsk..", "..kCcccccccCk...", "..kCCCCCCCCk....",
               "...kjjjkjjjjk...", "...kfffkkffk...."]
BUG_KEY = {"k": INK, "g": "#00e436", "G": "#008751", "l": "#a8e72e", "w": "#fff1e8", "e": "#000000"}
_BUG_BODY = ["...kkgglgggkk...", "..kgglllggGggk..", ".kwwkgggggGgggk.", ".kwekgggggGgggk.",
             ".kwwkGGGGGGGGGk.", "..kkGGGGGGGGGk..", "...kkkkkkkkkk..."]
BUG = [
    ["." * 16] * 3 + ["...k......k.....", "....k....k......", ".....kkkkkk....."] + _BUG_BODY
    + ["...k.k..k..k.k..", "..k..k..k..k..k.", "." * 16],
    ["." * 16] * 3 + ["....k......k....", "....k.....k.....", ".....kkkkkk....."] + _BUG_BODY
    + ["....k.k..k.k....", "....k.k..k.k....", "." * 16],
    ["." * 16] * 10 + ["....kkkkkkkk....", "..kkggglgggGkk..", ".kwekgggggGgggk.", ".kkkGGGGGGGGGkk.",
                       "..kkkkkkkkkkkk..", "." * 16],
]
BIT_KEY = {"k": INK, "y": "#ffec27", "Y": "#ffa300", "o": "#ab5236", "w": "#fff1e8"}
BIT = [
    [".....kkkkkk.....", "....kywwyyyk....", "...kywyyoyyYk...", "...kyyyooyyYk...", "...kyyyyoyyYk...",
     "...kyyyyoyyYk...", "...kyyyyoyyYk...", "...kyyyyoyyYk...", "...kyyyoooyYk...", "....kyyyyyYk....",
     ".....kkkkkk....."],
    ["......kkkk......", ".....kywyYk.....", ".....kwyyYk.....", ".....kyoyYk.....", ".....kyoyYk.....",
     ".....kyoyYk.....", ".....kyoyYk.....", ".....kyoyYk.....", ".....kyoyYk.....", ".....kyyyYk.....",
     "......kkkk......"],
    [".......kk.......", "......kwYk......"] + ["......kyYk......"] * 8 + [".......kk......."],
    ["......kkkk......", ".....kywyYk.....", ".....kwooYk.....", ".....koyoYk.....", ".....koyoYk.....",
     ".....koyoYk.....", ".....koyoYk.....", ".....koyoYk.....", ".....kyooYk.....", ".....kyyyYk.....",
     "......kkkk......"],
]
BIT_SPIN = [0, 1, 2, 3, 2, 1]  # the coin turns edge-on and back
GROUND_TOP = [
    "gggggggggggggggg", "gGgggggGgggggGgg", "GdGgGdGGgGGdGgGd", "dddGdddddGdddddd",
    "dddddddddddddddd", "ddDddddddddDdddd", "dddddddddddddddd", "ddddddDdddddddDd",
    "dddddddddddddddd", "dDddddddddDddddd", "dddddddddddddddd", "ddddddDddddddddd",
    "dddddddddddddDdd", "ddDddddddddddddd", "dddddddddDdddddd", "dddddddddddddddd",
]


# ---- the game's own drawing helpers, ported from docs/index.html
def js_round(v):
    """Math.round: halves go up."""
    return int(math.floor(v + 0.5))


def seeded(seed):
    """The game's seeded random numbers, reproduced exactly (JavaScript does this maths in doubles)."""
    state = [seed]

    def rnd():
        state[0] = int(float(state[0]) * 1103515245.0 + 12345.0) & 0x7FFFFFFF
        return state[0] / 0x7FFFFFFF
    return rnd


class Rects:
    """Plain rectangles, gathered into one path per colour."""

    def __init__(self):
        self.by = {}

    def add(self, x, y, w, h, colour):
        if w > 0 and h > 0:
            self.by.setdefault(colour, []).append(f"M{x} {y}h{w}v{h}h{-w}z")

    def svg(self):
        return "".join(f'<path fill="{c}" d="{"".join(d)}"/>' for c, d in self.by.items())


def pixels_path(points):
    """One path covering a set of (x, y) pixels, merged into horizontal runs."""
    rows = {}
    for x, y in points:
        rows.setdefault(y, []).append(x)
    out = []
    for y in sorted(rows):
        xs = sorted(rows[y])
        start = prev = xs[0]
        for x in xs[1:] + [None]:
            if x is not None and x == prev + 1:
                prev = x
                continue
            out.append(f"M{start} {y}h{prev - start + 1}v1h-{prev - start + 1}z")
            if x is not None:
                start = prev = x
    return "".join(out)


def disc(cv, cx, cy, r, colour):
    for dy in range(-r, r + 1):
        half = js_round(math.sqrt(r * r - dy * dy))
        cv.rect(cx - half, cy + dy, half * 2 + 1, 1, colour)


def night_sky(w, h):
    """The game's night sky: five bands, with a checkerboard dither where they meet."""
    band = h / len(NIGHT_SKY)
    sky = Rects()
    for i, c in enumerate(NIGHT_SKY):
        sky.add(0, js_round(i * band), w, math.ceil(band) + 1, c)
    dither = ""
    for i in range(1, len(NIGHT_SKY)):
        y0 = js_round(i * band)
        # rows 0-1 take every other pixel, rows 2-3 every fourth: a dashed line paints each row
        for yy, (x0, gap) in enumerate([(0, 1), (1, 1), (2, 3), (3, 3)]):
            dither += (f'<path d="M{x0} {y0 + yy + 0.5:g}H{w}" stroke="{NIGHT_SKY[i - 1]}" '
                       f'stroke-dasharray="1 {gap}"/>')
    return sky.svg() + dither


def night_city(w, h, colour, lit, seed):
    """One layer of the game's night city: towers, a few antennas and warm windows. It stops at `w`, so
    two copies side by side tile without a seam."""
    rnd = seeded(seed)
    out = Rects()
    px = 0
    while px < w:
        bw = 14 + int(rnd() * 18)
        bh = 18 + int(rnd() * (h - 22))
        out.add(px, h - bh, min(bw, w - px), bh, colour)
        if rnd() < 0.3 and px + bw // 2 < w:
            out.add(px + bw // 2, h - bh - 6, 1, 6, colour)
        for yy in range(h - bh + 4, h - 4, 5):
            for xx in range(px + 3, px + bw - 3, 4):
                if rnd() < lit:
                    lamp = "#ffec27" if rnd() < 0.7 else "#ffa300"
                    if xx + 2 <= w:
                        out.add(xx, yy, 2, 2, lamp)
        px += bw + 2
    return out.svg()


def moon_art():
    """The game's moon: a disc with two grey craters (24 x 24)."""
    cv = Canvas(24, 24)
    disc(cv, 12, 12, 10, "#fff1e8")
    disc(cv, 15, 9, 3, "#c2c3c7")
    disc(cv, 8, 15, 2, "#c2c3c7")
    return cv.svg()


def logo_art(text, unit):
    """The game's logo lettering (logoText in docs/index.html): every glyph pixel is `unit` game pixels,
    banded yellow to orange, on an ink rim that runs three pixels deep underneath.
    Returns the art, the letters alone (for the shine to clip to), the width and the height, in game pixels."""
    fill = {}
    for i, ch in enumerate(text):
        for ry, row in enumerate(FONT[ch][:7] if ch != " " else []):
            band = LOGO_BANDS[min(len(LOGO_BANDS) - 1, int(ry / 7 * len(LOGO_BANDS)))]
            for rx, c in enumerate(row):
                if c == "#":
                    for yy in range(unit):
                        for xx in range(unit):
                            fill[((i * 6 + rx) * unit + xx + 1, ry * unit + yy + 1)] = band
    rim = {(x + dx, y + dy) for (x, y) in fill for dx, dy in LOGO_RIM}
    by_band = {}
    for p, c in fill.items():
        by_band.setdefault(c, []).append(p)
    art = f'<path fill="{INK}" d="{pixels_path(rim)}"/>' + "".join(
        f'<path fill="{c}" d="{pixels_path(ps)}"/>' for c, ps in by_band.items())
    return art, pixels_path(fill), (len(text) * 6 - 1) * unit + 2, 7 * unit + 4


def title_card(x, y, w, h):
    """The title card: the game puts its title on a dark card; here it is the README's own panel, so the
    hero and the sections below it are made of the same stuff."""
    return frame(x, y, w, h, PANEL, EDGE, shadow="#000000")


def shadowed(T, runs, x, y, anchor="start"):
    """Coloured runs of pixel text on an ink drop shadow, like the game's HUD."""
    n = sum(len(s) for s, _ in runs)
    if anchor == "middle":
        x -= T.width("x" * n, 2) / 2
    out, pos = [T("".join(s for s, _ in runs), x + 2, y + 2, INK, 2)], 0
    for s, colour in runs:
        if s.strip():
            out.append(T(s, x + pos * 12, y, colour, 2))
        pos += len(s)
    return "".join(out)


# ---- motion: CSS keyframes that jump between whole pixels
LOOP = 6.0  # one bug walks in and gets stomped every LOOP seconds


def keyframes(name, stops):
    """@keyframes from (time 0..1, declarations, steps to the next stop) stops. Every interval jumps in
    whole steps, so moving art stays on the pixel grid."""
    body = "".join(f"{t * 100:.3f}%{{{decl};animation-timing-function:steps({max(1, n)},end)}}"
                   for t, decl, n in stops)
    return f"@keyframes {name}{{{body}}}"


def frame_cycle(name, sequence, frame):
    """Keyframes that show sprite `frame` in each slot of `sequence` where it appears."""
    n = len(sequence)
    return keyframes(name, [(k / n, f"opacity:{1 if sequence[k] == frame else 0}", 1) for k in range(n)])


def window(name, t0, t1, inside=1):
    """Opacity `inside` between t0 and t1 seconds of the loop, the other value outside."""
    out = 1 - inside
    stops = [(t0 / LOOP, f"opacity:{inside}", 1)] if t0 <= 0 else [(0, f"opacity:{out}", 1), (t0 / LOOP, f"opacity:{inside}", 1)]
    if t1 < LOOP:
        stops.append((t1 / LOOP, f"opacity:{out}", 1))
    return keyframes(name, stops)


def hop_curve(t_contact, rise=16, contact_y=-11, bounce=4, a=256.0):
    """The stomp: a jump `rise` pixels high that comes down on the bug at t_contact (feet at contact_y),
    bounces `bounce` pixels off it and lands. Returns (take-off, landing, [(time, y)]) with y in whole
    game pixels, sampled at 30 fps."""
    v_up, v_b = 2 * math.sqrt(a * rise), 2 * math.sqrt(a * bounce)
    t0 = t_contact - math.sqrt(rise / a) - math.sqrt((rise + contact_y) / a)
    t_land = t_contact + (v_b + math.sqrt(v_b * v_b - 4 * a * contact_y)) / (2 * a)
    pts, last = [], 0
    for start, end, y_at in [(t0, t_contact, lambda s: -v_up * s + a * s * s),
                             (t_contact, t_land, lambda s: contact_y - v_b * s + a * s * s)]:
        t = start
        while t < end - 1e-9:
            y = min(0, js_round(y_at(t - start)))
            if y != last or t == t_contact:
                pts.append((t, y))
                last = y
            t += 1 / 30
    pts.append((t_land, 0))
    return t0, t_land, pts


# the boot-up, once per page load: the screen switches on like an old TV, then the logo drops in
TV = 0.8      # length of the switch-on animations
TV_ON = 0.42  # the picture is fully open
DROP_GAP = 0.07


def drop_curve(fall, t_fall=0.36, bounce=3, t_bounce=0.16):
    """A logo letter falling `fall` game pixels under gravity, then one small bounce. Returns (length,
    [(time, y)]) with y in whole game pixels, sampled at 30 fps and ending at rest."""
    pts, last = [], None
    for start, length, y_at in [(0.0, t_fall, lambda s: -fall * (1 - s * s)),
                                (t_fall, t_bounce, lambda s: -bounce * 4 * s * (1 - s))]:
        t = 0.0
        while t < length - 1e-9:
            y = js_round(y_at(t / length))
            if y != last:
                pts.append((start + t, y))
                last = y
            t += 1 / 30
    pts.append((t_fall + t_bounce, 0))
    return t_fall + t_bounce, pts


def typing(T, lines, x, y, color, cursor_color, W, anchor="start", idp="c", begin=0.0):
    """Lines typed one after another, each held for a moment, starting `begin` seconds in; the first one
    shows when nothing animates."""
    per_char, hold, gap = 0.06, 2.2, 0.3
    spans, t = [], 0.0
    for line in lines:
        typed = len(line) * per_char
        spans.append((t, typed, line))
        t += typed + hold + gap
    total = t
    defs, body = [], []
    for i, (start, typed, line) in enumerate(spans):
        tw = T.width(line, 2)
        x0 = x - tw / 2 if anchor == "middle" else x
        n = len(line)
        wv, kt = ["0"], ["0"]
        for k in range(1, n + 1):
            wv.append(f"{k * 12:g}")
            kt.append(f"{(start + k * per_char) / total:.5f}")
        end = start + typed + hold
        wv += [f"{n * 12:g}", "0", "0"]
        kt += [f"{end / total:.5f}", f"{(end + 0.001) / total:.5f}", "1"]
        defs.append(f'<clipPath id="{idp}{i}"><rect x="{x0 - 2:g}" y="{y - 4}" width="{(tw + 4) if i == 0 else 0:g}" height="26">'
                    f'<animate attributeName="width" calcMode="discrete" values="{";".join(wv)}" keyTimes="{";".join(kt)}" '
                    f'dur="{total:.3f}s" begin="{begin:.2f}s" repeatCount="indefinite"/></rect></clipPath>')
        cur_x = [f"{x0 + k * 12:g}" for k in range(0, n + 1)]
        cursor = (f'<rect y="{y - 1}" width="10" height="16" fill="{cursor_color}" opacity="0">'
                  f'<animate attributeName="x" calcMode="discrete" values="{";".join([cur_x[0]] + cur_x + [cur_x[-1], cur_x[-1]])}" '
                  f'keyTimes="{";".join(["0"] + [f"{(start + k * per_char) / total:.5f}" for k in range(0, n + 1)] + [f"{end / total:.5f}", "1"])}" '
                  f'dur="{total:.3f}s" begin="{begin:.2f}s" repeatCount="indefinite"/>'
                  f'<animate attributeName="opacity" calcMode="discrete" values="0;1;0" keyTimes="0;{start / total:.5f};{end / total:.5f}" '
                  f'dur="{total:.3f}s" begin="{begin:.2f}s" repeatCount="indefinite"/></rect>')
        prompt = T(line[:1], x0, y, cursor_color, 2)
        rest = T(line[1:], x0 + 12, y, color, 2)
        body.append(f'<g clip-path="url(#{idp}{i})">{prompt}{rest}</g>{cursor}')
    return "".join(defs), "".join(body)


def title_screen(narrow):
    """The hero: PUSH TO PROD's title screen with my name as the logo, in the game's night world."""
    T = Text("g")
    W = NARROW if narrow else WIDE
    lines = HERO_LINES_NARROW if narrow else HERO_LINES
    play = PLAY[narrow]
    check_text(LOGO, HERO_ROLE, play, *(s for s, _ in HI_SCORE), *lines)
    mid = (W - 6) // 2                 # middle of the panel (its drop shadow sits to the right)
    gw = -(-(W - 14) // GP)            # world width in game pixels; the panel clips the last one
    css, defs, top = [], [], []

    # ---- the card: logo, role, the typed lines and the call to play
    if not narrow:
        logo_lines = [LOGO]
        unit, card_x, card_y, card_w = 3, 84, 40, W - 6 - 2 * 84
        y = 56
    else:
        logo_lines = LOGO.split(" ")
        unit, card_x, card_y, card_w = 2, 16, 40, W - 6 - 2 * 16
        y = 54
    shine_w = max(len(w) for w in logo_lines) * 6 * unit + 2 + 7 * unit + 4
    shine = "".join(f"M{-r} {r}h3v1h-3z" for r in range(7 * unit + 4))
    # Once the picture is on, the letters drop in one at a time, bottom line first, so a falling letter
    # never passes over one that has landed. Each starts just above the picture, so it waits out of sight.
    order = [(i, j) for i in reversed(range(len(logo_lines))) for j, ch in enumerate(logo_lines[i]) if ch != " "]
    drop_at = {key: TV_ON + 0.13 + n * DROP_GAP for n, key in enumerate(order)}
    logo_svg = ""
    for i, word in enumerate(logo_lines):
        _, letters, lw, lh = logo_art(word, unit)
        lx = mid - lw * GP // 2
        defs.append(f'<clipPath id="lc{i}"><path d="{letters}"/></clipPath>')
        drop_len, curve = drop_curve(-(-(y + lh * GP) // GP))
        css.append(keyframes(f"drop{i}", [(t / drop_len, f"transform:translateY({v}px)", 1) for t, v in curve])
                   + f".drop{i}{{animation:drop{i} {drop_len:.2f}s 1 both}}")
        glyphs = "".join(f'<g class="drop{i} a" style="animation-delay:{drop_at[(i, j)]:.2f}s">'
                         f'<g transform="translate({j * 6 * unit} 0)">{logo_art(ch, unit)[0]}</g></g>'
                         for j, ch in enumerate(word) if ch != " ")
        logo_svg += (f'<g transform="translate({lx} {y}) scale({GP})">{glyphs}<g clip-path="url(#lc{i})">'
                     f'<g class="shine a"><path fill="#fff1e8" fill-opacity=".85" d="{shine}"/></g></g></g>')
        y += lh * GP + 8
    landed = max(drop_at.values()) + drop_len
    css.append(keyframes("shine", [(0, "transform:translateX(-4px)", shine_w + 4),
                                   (0.2, f"transform:translateX({shine_w}px)", 1)])
               + f".shine{{animation:shine 5s infinite backwards;animation-delay:{landed + 0.3:.2f}s}}")
    y += 12
    role_lines = [HERO_ROLE] if not narrow else ["FULL-STACK SOFTWARE", "DEVELOPER"]
    role_svg = ""
    for part in role_lines:
        role_svg += shadowed(T, [(part, GAME_BLUE)], mid, y, "middle")
        y += 24
    role_svg = f'<g class="hide a" style="animation-duration:{landed - 0.05:.2f}s">{role_svg}</g>'
    y += 6
    for line in lines:  # each typed line, cursor included, keeps clear of the card's edges
        x0 = mid - T.width(line, 2) / 2
        assert x0 - card_x >= 8 and card_x + card_w - (x0 + len(line) * 12 + 10) >= 8, f"too wide for the card: {line}"
    tdefs, tbody = typing(T, lines, mid, y, CREAM, GREEN, W, anchor="middle", begin=landed)
    tbody = f'<g class="hide a" style="animation-duration:{landed:.2f}s">{tbody}</g>'
    y += 32
    play_svg = (f'<g class="hide a" style="animation-duration:{landed + 0.15:.2f}s">'
                f'<g class="blink">{shadowed(T, [(play, YELLOW)], mid, y, "middle")}</g></g>')
    y += 14 + 16
    card_h = y - card_y
    card = title_card(card_x, card_y, card_w, card_h)

    # ---- the world, in game pixels below the card
    clear = card_y + card_h + 18 * GP            # room above the hero's head for the stomp
    hero_top = (clear - 4) // GP
    ground = hero_top + 16
    gh = ground + 16
    H = 4 + gh * GP + 10
    world = f'<g transform="translate(4 4) scale({GP})">'
    world += night_sky(gw + 1, ground)
    # stars, kept out from behind the card
    rnd = seeded(13)
    stars, tw = Rects(), []
    for _ in range(48 if not narrow else 22):
        sx, sy = int(rnd() * gw), int(rnd() * (ground - 30))
        px_x, px_y = 4 + sx * GP, 4 + sy * GP
        if card_x - 8 <= px_x <= card_x + card_w + 4 and card_y - 8 <= px_y <= card_y + card_h + 4:
            continue
        if abs(px_x - mid) < 170 and px_y < 38:
            continue
        if rnd() < 0.3:
            tw.append(f'<rect x="{sx}" y="{sy}" width="1" height="1" fill="#fff1e8" class="tw a" '
                      f'style="animation-duration:{2.5 + rnd() * 3:.1f}s;animation-delay:-{rnd() * 3:.1f}s"/>')
        else:
            stars.add(sx, sy, 1, 1, "#fff1e8" if rnd() < 0.6 else "#83769c")
    world += stars.svg() + "".join(tw)
    if not narrow:
        # the moon hangs in the top corner, half behind the card
        moon_x = gw - 27
        world += f'<g transform="translate({moon_x} 2)">{moon_art()}</g>'
    # two layers of city, each tiled twice and scrolled at its own pace for parallax
    for name, w, h, colour, lit, seed in [("far", 256, 64, "#152448", 0.22, 3), ("near", 256, 40, "#0c1022", 0.12, 9)]:
        defs.append(f'<g id="{name}">{night_city(w, h, colour, lit, seed)}</g>')
        world += (f'<g transform="translate(0 {ground - h})"><g class="{name} a">'
                  f'<use href="#{name}"/><use href="#{name}" x="{w}"/></g></g>')
    # three bits spinning ahead of the hero, as on the game's title strip
    for f, rows in enumerate(BIT):
        defs.append(f'<g id="bit{f}">{layer(rows, BIT_KEY, 0, 2)}</g>')
    bits_x = [mid // GP - 40 + i * 18 for i in range(3)] if not narrow else [gw // 2 - 14 + i * 16 for i in range(3)]
    for i, bx in enumerate(bits_x):
        for f in range(4):
            world += (f'<use href="#bit{f}" x="{bx}" y="{ground - 28}" opacity="{1 if f == 0 else 0}" '
                      f'class="bit{f} a" style="animation-delay:-{i * 0.7 / 6:.3f}s"/>')
    # the ground strip, one tile wider than the world so it can scroll by a tile and loop
    tile = Canvas(16, 16)
    tile.sprite(0, 0, GROUND_TOP, NIGHT_TILE)
    defs.append(f'<g id="tile">{tile.svg()}</g>')
    world += (f'<g transform="translate(0 {ground})"><g class="gnd a">'
              + "".join(f'<use href="#tile" x="{x}"/>' for x in range(0, gw + 17, 16)) + "</g></g>")

    # ---- the stomp: a bug walks in from the right, the hero jumps on it, it flattens and slides away
    hero_x = 24 if not narrow else 6
    bug_from, bug_base = gw + 2, (gw * 3) // 4
    t_hit = 5.1
    t0, t_land, arc = hop_curve(t_hit)
    t_gone = t_hit + 0.45
    slide = js_round(0.45 * 16 / 0.6)
    walk = bug_from - hero_x
    css.append(keyframes("bugx", [(0, f"transform:translateX({bug_from - bug_base}px)", walk),
                                  (t_hit / LOOP, f"transform:translateX({hero_x - bug_base}px)", slide),
                                  (t_gone / LOOP, f"transform:translateX({hero_x - slide - bug_base}px)", 1)]))
    css.append(window("bugwalk", 0, t_hit))
    css.append(window("bugflat", t_hit, t_gone))
    css.append(keyframes("hop", [(0, "transform:translateY(0)", 1)]
                         + [(t / LOOP, f"transform:translateY({y}px)", 1) for t, y in arc]))
    css.append(window("onfeet", t0, t_land, inside=0))
    css.append(window("inair", t0, t_land))
    css.append(keyframes("pop", [(0, "transform:translateY(0)", 1), (t_hit / LOOP, "transform:translateY(0)", 8),
                                 ((t_hit + 0.6) / LOOP, "transform:translateY(-32px)", 1)]))
    css.append(window("popshow", t_hit, t_hit + 0.6))
    for f in range(2):
        defs.append(f'<g id="bug{f}">{layer(BUG[f], BUG_KEY)}</g>')
    bug = (f'<g transform="translate({bug_base} {ground - 16})"><g class="bugx a">'
           f'<g class="bugwalk a"><use href="#bug0" class="bw0 a"/><use href="#bug1" class="bw1 a" opacity="0"/></g>'
           f'<g class="bugflat a" opacity="0">{layer(BUG[2], BUG_KEY)}</g></g></g>')
    for f, rows in enumerate(RUN):
        defs.append(f'<g id="run{f}">{layer(rows, HERO_KEY)}</g>')
    hero = (f'<g transform="translate({hero_x} {ground - 16})"><g class="hop a">'
            f'<g class="onfeet a">' + "".join(f'<use href="#run{f}" class="run{f} a" opacity="{1 if f == 0 else 0}"/>'
                                              for f in range(3))
            + f'</g><g class="inair a" opacity="0">{layer(JUMP, HERO_KEY)}</g></g></g>')
    world += bug + hero + "</g>"
    pop_x, pop_y = 4 + (hero_x + 30) * GP, 4 + (ground - 13) * GP  # beside the hero, where the bug was
    top.append(f'<g class="popshow a" opacity="0"><g class="pop a">{shadowed(T, [("+100", CREAM)], pop_x, pop_y, "middle")}</g></g>')

    # ---- assemble
    css += [
        f"@keyframes far{{to{{transform:translateX(-256px)}}}}.far{{animation:far 32s steps(256) infinite}}",
        f"@keyframes near{{to{{transform:translateX(-256px)}}}}.near{{animation:near 17.4s steps(256) infinite}}",
        f"@keyframes gnd{{to{{transform:translateX(-16px)}}}}.gnd{{animation:gnd .6s steps(16) infinite}}",
        frame_cycle("run0", [0, 1, 2], 0), frame_cycle("run1", [0, 1, 2], 1), frame_cycle("run2", [0, 1, 2], 2),
        ".run0{animation:run0 .4s infinite}.run1{animation:run1 .4s infinite}.run2{animation:run2 .4s infinite}",
        frame_cycle("bw0", [0, 1], 0), frame_cycle("bw1", [0, 1], 1),
        ".bw0{animation:bw0 .34s infinite}.bw1{animation:bw1 .34s infinite}",
        *(frame_cycle(f"bit{f}", BIT_SPIN, f) for f in range(4)),
        "".join(f".bit{f}{{animation:bit{f} .7s infinite}}" for f in range(4)),
        "".join(f".{n}{{animation:{n} {LOOP:g}s infinite}}"
                for n in ("bugx", "bugwalk", "bugflat", "hop", "onfeet", "inair", "pop", "popshow")),
        keyframes("blink", [(0, "opacity:1", 1), (0.5, "opacity:0", 1)]) + ".blink{animation:blink 1s infinite}",
        keyframes("tw", [(0, "fill:#fff1e8", 1), (0.85, "fill:#83769c", 1)]) + ".tw{animation:tw 3s infinite}",
    ]
    # ---- the switch-on: black screen, a bright line that widens, the picture opening out of it, a flash.
    # Every piece rests in its finished state, so with motion turned off the picture is simply there.
    inside = f"M6 4h{W - 18}v2h2v{H - 18}h-2v2h-{W - 18}v-2h-2v-{H - 18}h2z"
    cx, cy = W / 2 - 3, H / 2 - 4
    css += [
        keyframes("crt", [(0, "opacity:0;transform:scale(1,.005)", 1), (0.27 / TV, "opacity:1;transform:scale(1,.005)", 6),
                          (TV_ON / TV, "transform:scale(1,1)", 1)]),
        keyframes("tvline", [(0, "opacity:0;transform:scale(.02,1)", 1), (0.12 / TV, "opacity:1;transform:scale(.02,1)", 6),
                             (0.27 / TV, "opacity:1;transform:scale(1,1)", 1), (TV_ON / TV, "opacity:0;transform:scale(1,1)", 1)]),
        keyframes("tvoff", [(0, "opacity:1", 1), (TV_ON / TV, "opacity:0", 1)]),
        keyframes("flash", [(0, "opacity:0", 1), (TV_ON / TV, "opacity:.5", 4), ((TV_ON + 0.2) / TV, "opacity:0", 1)]),
        f".crt,.tvline{{transform-origin:{cx:g}px {cy:g}px}}"
        + "".join(f".{n}{{animation:{n} {TV:g}s 1 both}}" for n in ("crt", "tvline", "tvoff", "flash")),
        "@keyframes hide{0%,to{opacity:0}}.hide{animation:hide 1s 1}",
        "@media (prefers-reduced-motion:reduce){.a,.blink{animation:none!important}}",
    ]
    clip = f'<clipPath id="inside"><path d="{inside}"/></clipPath>'
    screen = (world + card + logo_svg
              + role_svg + tbody + play_svg + "".join(top)
              + f'<g transform="translate(0 {16})">{shadowed(T, HI_SCORE, mid, 0, "middle")}</g>')
    body = (panel(W, H) + f'<path class="tvoff a" d="{inside}" fill="#000000" opacity="0"/>'
            + f'<g class="crt a"><g clip-path="url(#inside)">{screen}</g></g>'
            + f'<g class="tvline a" opacity="0"><rect x="6" y="{cy - 6:g}" width="{W - 18}" height="12" fill="{CREAM}" opacity=".2"/>'
              f'<rect x="6" y="{cy - 2:g}" width="{W - 18}" height="4" fill="{CREAM}"/></g>'
            + f'<path class="flash a" d="{inside}" fill="{CREAM}" opacity="0"/>')
    alt = (f"Mohit Pal. {HERO_ROLE.title()}. The title screen of my game PUSH TO PROD: my name as the logo over a "
           f"night city, a high score of 20M+ visits a month, and lines that type out: "
           + " · ".join(l[2:] for l in lines) + ". Click to play.")
    style = f"<style>{''.join(css)}</style>"
    return doc(W, H, body, style + clip + "".join(defs) + T.defs() + tdefs, alt,
               "Pixel art: the screen switches on like an old TV and the letters of my name drop in. Then the "
               "developer from my game runs along glowing night grass under a scrolling city, jumps on a bug and "
               "squashes it, while gold bits spin above the ground.")


# ---------------------------------------------------------------- section icons (14x14)
def icon_parts():
    k = INK
    return {
        "about": ({"k": k, "b": "#c2c3c7", "B": "#83769c", "s": "#0c1022"}, [
            "..............", ".kkkkkkkkkkkk.", ".kbbbbbbbbbbk.", ".kbkkkkkkkkbk.", ".kbkssssssbbk.",
            ".kbkssssssbbk.", ".kbkssssssbbk.", ".kbkssssssbbk.", ".kbkssssssbbk.", ".kbkkkkkkkkbk.",
            ".kBBBBBBBBBBk.", ".kkkkkkkkkkkk.", "....kBBBBk....", "...kkkkkkkk..."],
            '<path fill="#00e436" d="M5 5h1v1h-1zM6 6h1v1h-1zM5 7h1v1h-1z"/><rect x="7" y="8" width="2" height="1" fill="#00e436">'
            + anim_discrete([1, 0], 1.2) + '</rect>'),
        "shipped": ({"k": k, "w": "#fff1e8", "s": "#c2c3c7", "r": "#ff004d", "b": "#29adff"}, [
            "......kk......", ".....kwwk.....", "....kwwwsk....", "....kwbbsk....", "....kwbbsk....",
            "....kwwwsk....", "....kwwwsk....", "...krwwwsrk...", "..krrwwwsrrk..", "..krkwwwskrk..",
            "..kk.kkkk.kk..", "..............", "..............", ".............."],
            '<g>' + anim_discrete([1, 0], 0.3) + '<path fill="#ffa300" d="M6 11h2v2h-2z"/><path fill="#ffec27" d="M6 11h2v1h-2z"/></g>'
            '<g opacity="0">' + anim_discrete([0, 1], 0.3) + '<path fill="#ffa300" d="M5 11h4v1h-4zM6 12h2v2h-2z"/><path fill="#ffec27" d="M6 11h2v1h-2z"/></g>'),
        "arcade": ({"k": k, "b": "#1d2b53", "y": "#ffec27", "g": "#00e436"}, [
            "..............", "..............", "..............", "..............", "..............",
            "..............", "......kk......", "......kk......", ".kkkkkkkkkkkk.", "kbbbbbbbbbbbbk",
            "kbbbbbbbbykgbk", "kbbbbbbbbbbbbk", ".kkkkkkkkkkkk.", ".............."],
            '<g><animateTransform attributeName="transform" type="rotate" values="-12 7 8;12 7 8;-12 7 8" dur="2.4s" repeatCount="indefinite"/>'
            '<path fill="#1b1325" d="M6 4h2v5h-2z"/><path fill="#1b1325" d="M5 1h4v1h-4zM4 2h6v3h-6zM5 5h4v1h-4z"/><path fill="#ff004d" d="M5 2h4v3h-4z"/><path fill="#fff1e8" d="M5 2h1v1h-1z"/></g>'),
        "stack": ({"k": k, "r": "#ff004d", "R": "#be1250", "s": "#c2c3c7", "y": "#ffec27"}, [
            "..............", "..............", ".....kkkk.....", "....ks..sk....", "....k....k....",
            ".kkkkkkkkkkkk.", ".krrrrrrrrrrk.", ".krrrryyrrrrk.", ".kkkkkkkkkkkk.", ".krrrrrrrrrrk.",
            ".kRRRRRRRRRRk.", ".kkkkkkkkkkkk.", "..............", ".............."], ""),
        "projects": ({"k": k, "b": "#065ab5", "B": "#1d2b53", "s": "#c2c3c7", "S": "#5f574f", "w": "#fff1e8", "r": "#ff004d"}, [
            "..............", ".kkkkkkkkkkk..", ".kbbsssssbbbk.", ".kbbsSSssbbbk.", ".kbbsSSssbbbk.",
            ".kbbbbbbbbbbk.", ".kbwwwwwwwwbk.", ".kbwrrrrrrwbk.", ".kbwwwwwwwwbk.", ".kbwrrrrwwwbk.",
            ".kBwwwwwwwwbk.", ".kkkkkkkkkkkk.", "..............", ".............."], ""),
        "activity": ({"k": k}, ["." * 14] * 14,
                     '<path fill="#1b1325" d="M1 12h12v1h-12z"/>'
                     + "".join(f'<rect x="{x}" y="{12 - h}" width="2" height="{h}" fill="{col}">'
                               f'<animate attributeName="height" values="{h};{h2};{h}" dur="{d}s" repeatCount="indefinite"/>'
                               f'<animate attributeName="y" values="{12 - h};{12 - h2};{12 - h}" dur="{d}s" repeatCount="indefinite"/></rect>'
                               for x, h, h2, col, d in [(2, 4, 6, "#238636", 2.4), (5, 7, 5, "#2ea043", 2.8),
                                                        (8, 5, 9, "#3fb950", 2.6), (11, 9, 7, "#7ee787", 3.2)])),
        "contact": ({"k": k, "w": "#fff1e8", "s": "#c2c3c7", "r": "#ff004d"}, [
            "..............", "..............", "..............", ".kkkkkkkkkkkk.", ".kskwwwwwwksk.",
            ".kwskwwwwkswk.", ".kwwskwwkswwk.", ".kwwwsrrswwwk.", ".kwwwrrrrwwwk.", ".kwwwwrrwwwwk.",
            ".kwwwwwwwwwwk.", ".kkkkkkkkkkkk.", "..............", ".............."], ""),
        # project icons
        "chat": ({"k": k, "w": "#fff1e8", "b": "#29adff", "B": "#065ab5"}, [
            "..............", ".kkkkkkkkkkk..", "kbbbbbbbbbbbk.", "kbwwbwwwbwwbk.", "kbbbbbbbbbbbk.",
            "kbwwwwbwwwbbk.", "kbbbbbbbbbbbk.", ".kkkBkkkkkkk..", "...kBk........", "...kk.........",
            "..............", "..............", "..............", ".............."], ""),
        "car": ({"k": k, "r": "#ff004d", "R": "#be1250", "w": "#c2e6ff", "s": "#5f574f", "y": "#ffec27"}, [
            "..............", "..............", "..............", "....kkkkk.....", "...krwwwrk....",
            "..krrwwwrrk...", ".krrrrrrrrrrk.", ".kyrrrrrrrrRk.", ".kRRRRRRRRRRk.", "..kssk..kssk..",
            "...kk....kk...", "..............", "..............", ".............."], ""),
        "page": ({"k": k, "w": "#fff1e8", "s": "#c2c3c7", "g": "#00e436", "G": "#008751"}, [
            "..............", "..kkkkkkkk....", "..kwwwwwwkk...", "..kwggggwwsk..", "..kwwwwwwwwk..",
            "..kwssssswwk..", "..kwwwwwwwwk..", "..kwsssssswk..", "..kwwwwwwwwk..", "..kwssssswwk..",
            "..kwwwwwwwwk..", "..kkkkkkkkkk..", "..............", ".............."], ""),
        "coin": ({"k": k, "y": "#ffec27", "Y": "#ffa300", "o": "#ab5236"}, [
            "..............", "....kkkkk.....", "...kyyyyyk....", "..kyyoooyyk...", "..kyyoyyyYk...",
            "..kyyoooyYk...", "..kyyyyoyYk...", "..kyyoooyYk...", "...kyyyyYk....", "....kkkkk.....",
            "..............", "..............", "..............", ".............."], ""),
    }


ICONS = icon_parts()


def icon(name, x, y, scale=2):
    key, rows, overlay = ICONS[name]
    return f'<g transform="translate({x} {y}) scale({scale})">{sprite_paths(rows, key)}{overlay}</g>'


# ---------------------------------------------------------------- section title bars
def title_bar(n, title, icon_name, narrow):
    T = Text("g")
    check_text(title)
    W = NARROW if narrow else WIDE
    scale = 2 if narrow else 3
    th = 7 * scale
    tab_h = 40 if not narrow else 34
    tab_w = 12 + 28 + 12 + T.width(title, scale) + 16
    body = frame(0, 0, tab_w, tab_h, NAVY, "#000000", shadow="#000000")
    body += f'<rect x="2" y="2" width="{tab_w - 4}" height="2" fill="{NAVY_HI}"/>'
    body += icon(icon_name, 12, (tab_h - 28) // 2)
    body += T(title, 52, (tab_h - th) // 2 + 1, CREAM, scale)
    num = f"{n:02d}"
    nw = T.width(num, 2) + 16
    nx = W - nw - 6
    rule_y = tab_h // 2 - 1
    if nx - (tab_w + 14) > 20:
        body += f'<rect x="{tab_w + 14}" y="{rule_y}" width="{nx - tab_w - 26}" height="2" fill="{EDGE}"/>'
    body += frame(nx, rule_y - 12, nw, 26, NAVY, "#000000", shadow="#000000")
    body += T(num, nx + 8, rule_y - 6, GREEN, 2)
    H = tab_h + 6
    return doc(W, H, body, T.defs(), title.title())


# ---------------------------------------------------------------- nav and buttons
def nav_button(label):
    T = Text("g")
    check_text(label)
    w = T.width(label, 2) + 24
    H = 30
    body = frame(0, 0, w, 26, NAVY, "#000000", shadow="#000000")
    body += f'<rect x="2" y="2" width="{w - 4}" height="2" fill="{NAVY_HI}"/>'
    body += T(label, 12, 7, CREAM, 2)
    return doc(w + 4, H, body, T.defs(), label.title())


def button(label, icon_svg, accent, glyph=None):
    T = Text("g")
    check_text(label, glyph or "")
    tw = T.width(label, 2)
    W, H = tw + 46, 30
    body = frame(0, 0, W - 4, H - 4, NAVY, "#000000", shadow="#000000")
    body += f'<rect x="4" y="4" width="18" height="18" fill="{accent}"/>'
    body += icon_svg or ""
    if glyph:
        body += T(glyph, 8, 6, INK, 2)
    body += T(label, 30, 9, CREAM, 2)
    return doc(W, H, body, T.defs(), label.title())


def buttons():
    ink = INK
    person = f'<path fill="{ink}" d="M11 7h4v1h1v3h-1v1h-4v-1h-1v-3h1zM9 14h8v1h1v3h-10v-3h1z"/>'
    code = f'<path fill="{ink}" d="M9 9h1v1h-1zM8 10h1v1h-1zM7 11h1v2h-1zM8 13h1v1h-1zM9 14h1v1h-1zM15 8h1v2h-1zM14 10h1v3h-1zM13 13h1v2h-1zM12 15h1v1h-1zM16 9h1v1h-1zM17 10h1v1h-1zM18 11h1v2h-1zM17 13h1v1h-1zM16 14h1v1h-1z"/>'
    play = f'<path fill="{ink}" d="M10 8h1v10h-1zM11 9h1v8h-1zM12 10h1v6h-1zM13 11h1v4h-1zM14 12h1v2h-1z"/>'
    mail = (f'<path fill="{ink}" d="M7 9h12v8h-12z"/><path fill="#fff1e8" d="M8 10h10v6h-10z"/>'
            f'<path fill="{ink}" d="M8 10h1v1h1v1h1v1h1v1h2v-1h1v-1h1v-1h1v-1h1v1h-1v1h-1v1h-1v1h-1v1h-2v-1h-1v-1h-1v-1h-1z"/>')
    save("btn-linkedin.svg", button("LINKEDIN", person, "#29adff"))
    save("btn-email.svg", button("EMAIL", mail, "#ff77a8"))
    save("btn-leetcode.svg", button("LEETCODE 340+", code, "#ffa300"))
    save("btn-play.svg", button("PLAY NOW", play, "#00e436"))
    save("btn-more.svg", button("MORE PROJECTS ON GITHUB", None, GREEN, "▶"))
    save("btn-3d.svg", button("OPEN IN 3D · PICK ANY DATES", None, GREEN, "▶"))
    save("btn-top.svg", button("BACK TO TOP", None, GREEN, "▲"))


# ---------------------------------------------------------------- the dev room (embedded in About)
def room_body():
    W, H = 80, 64
    c = Canvas(W, H)
    wall, wall2, base = "#1d2b53", "#22336a", "#151f3d"
    c.rect(0, 0, W, 56, wall)
    for y in range(3, 40, 6):
        for x in range((y // 6) % 2 * 3 + 1, W, 6):
            c.dot(x, y, wall2)
    c.rect(0, 40, W, 16, base)
    c.rect(0, 40, W, 1, "#2a3a70")
    c.rect(0, 56, W, 8, "#422136")
    for x in range(0, W, 13):
        c.rect(x, 57, 1, 7, "#2b1a24")
    c.rect(0, 56, W, 1, "#5a2c3e")
    c.rect(4, 5, 24, 21, INK)
    c.rect(5, 6, 22, 19, "#5f574f")
    c.rect(6, 7, 20, 17, "#0c1022")
    c.rect(6, 15, 20, 9, "#111d35")
    for x, y in [(8, 9), (12, 12), (18, 8), (9, 15), (23, 13)]:
        c.dot(x, y, "#c2c3c7")
    for dy in range(-3, 4):
        half = int(round((9 - dy * dy) ** 0.5))
        c.rect(21 - half, 10 + dy, half * 2 + 1, 1, "#fff1e8")
    c.dot(20, 9, "#c2c3c7")
    c.dot(22, 11, "#c2c3c7")
    for x, h in [(6, 5), (9, 7), (12, 4), (14, 8), (18, 6), (21, 9), (24, 5)]:
        c.rect(x, 24 - h, 3, h, "#0c1022")
    for x, y in [(7, 21), (10, 19), (10, 22), (15, 18), (16, 21), (19, 20), (22, 17), (22, 20), (25, 21)]:
        c.dot(x, y, "#ffec27")
    c.rect(15, 7, 2, 17, "#5f574f")
    c.rect(6, 15, 20, 1, "#5f574f")
    c.rect(3, 25, 26, 2, "#ab5236")
    c.rect(3, 27, 26, 1, "#742f29")
    c.rect(33, 6, 15, 15, "#c2c3c7")
    c.rect(34, 7, 13, 13, "#0c1022")
    c.dot(40, 5, "#ff004d")
    c.dot(40, 6, "#ff004d")
    c.sprite(35, 9, FONT[">"], {"#": "#00e436"})
    c.rect(41, 15, 4, 1, "#00e436")
    c.rect(52, 15, 26, 2, "#ab5236")
    c.rect(52, 17, 26, 1, "#742f29")
    c.rect(54, 18, 1, 2, "#742f29")
    c.rect(75, 18, 1, 2, "#742f29")
    for x, h, col in [(53, 8, "#ff004d"), (55, 7, "#29adff"), (57, 9, "#ffec27"), (59, 6, "#00e436"), (61, 8, "#ff77a8")]:
        c.rect(x, 15 - h, 2, h, col)
        c.rect(x, 15 - h, 2, 1, "#fff1e8")
    c.rect(64, 11, 6, 4, "#065ab5")
    c.rect(65, 11, 4, 1, "#c2c3c7")
    c.rect(65, 13, 4, 2, "#fff1e8")
    c.rect(72, 11, 4, 4, "#ab5236")
    c.rect(72, 11, 4, 1, "#d57a4b")
    for x, y in [(73, 8), (74, 7), (72, 9), (75, 9), (74, 10), (73, 10), (71, 8), (76, 8)]:
        c.dot(x, y, "#00e436")
    c.dot(74, 9, "#008751")
    c.dot(73, 9, "#008751")
    c.rect(30, 43, 50, 2, "#ab5236")
    c.rect(30, 43, 50, 1, "#d57a4b")
    c.rect(31, 45, 48, 11, "#742f29")
    c.rect(31, 45, 48, 1, "#422136")
    c.rect(60, 48, 16, 1, "#422136")
    c.rect(67, 50, 3, 1, "#ffa300")
    c.rect(35, 23, 24, 20, INK)
    c.rect(36, 24, 22, 18, "#c2c3c7")
    c.rect(36, 40, 22, 2, "#83769c")
    c.rect(56, 24, 2, 18, "#a7a9b5")
    c.rect(38, 26, 17, 13, INK)
    c.rect(39, 27, 15, 11, "#0c1022")
    c.dot(52, 40, "#00e436")
    c.rect(43, 42, 8, 1, "#83769c")
    c.rect(37, 43, 19, 2, "#c2c3c7")
    for x in range(38, 55, 2):
        c.dot(x, 43, "#83769c")
    c.rect(61, 37, 5, 6, "#fff1e8")
    c.rect(61, 37, 5, 1, "#742f29")
    c.rect(61, 39, 5, 1, "#ff004d")
    c.rect(66, 38, 1, 1, "#fff1e8")
    c.rect(67, 39, 1, 2, "#fff1e8")
    c.rect(66, 41, 1, 1, "#fff1e8")
    c.rect(70, 41, 6, 2, "#5f574f")
    for i in range(10):
        c.dot(72 - i // 3, 40 - i, "#5f574f")
    c.rect(63, 28, 8, 4, "#ffa300")
    c.rect(63, 28, 8, 1, "#ffec27")
    c.rect(64, 32, 6, 1, "#ab5236")
    c.rect(12, 31, 4, 16, "#3a3640")
    c.rect(12, 31, 4, 1, "#5f574f")
    c.rect(14, 46, 17, 2, "#5f574f")
    c.rect(21, 48, 2, 6, "#3a3640")
    c.rect(15, 54, 14, 2, "#3a3640")
    c.dot(15, 56, INK)
    c.dot(28, 56, INK)
    c.sprite(15, 28, HEAD, HERO_KEY)
    torso = ["...kcccwwccck...", "..kccccccccck...", "..kCccccccccck..", "..kCCCCCCCCCck..",
             "..kjjjjjjjjjjjk.", "...kkkkkkkkkkkk."]
    c.sprite(15, 38, torso, HERO_KEY)
    c.rect(29, 44, 2, 7, "#1d2b53")
    c.rect(28, 51, 4, 2, "#fff1e8")
    base_svg = c.svg()
    lines = [
        [(0, 3, "#ff77a8"), (4, 5, "#29adff")],
        [(2, 4, "#fff1e8"), (7, 5, "#00e436")],
        [(2, 6, "#ffec27"), (9, 3, "#fff1e8")],
        [(2, 3, "#ff77a8"), (6, 7, "#00e436")],
        [(0, 2, "#fff1e8")],
        [(0, 4, "#29adff"), (5, 6, "#ffa300")],
    ]
    states = []
    total = sum(len(l) for l in lines)
    for k in range(total + 4):
        segs, n = [], 0
        for li, line in enumerate(lines):
            for (x, w, col) in line:
                if n < k:
                    segs.append(f'<rect x="{40 + x}" y="{28 + li * 2}" width="{w}" height="1" fill="{col}"/>')
                n += 1
        states.append("".join(segs))
    frame_dur = 0.32
    screen = []
    for i, st in enumerate(states):
        vals = [1 if j == i else 0 for j in range(len(states))]
        base = 1 if i == len(states) - 1 else 0
        screen.append(f'<g opacity="{base}">{anim_discrete(vals, frame_dur * len(states))}{st}</g>')
    cursor = f'<rect x="40" y="38" width="2" height="1" fill="#00e436">{anim_discrete([1, 0], 1)}</rect>'
    hands = (f'<g>{anim_discrete([1, 0], 0.4)}<rect x="31" y="41" width="6" height="2" fill="#29adff"/><rect x="37" y="42" width="2" height="1" fill="#d58c5d"/></g>'
             f'<g opacity="0">{anim_discrete([0, 1], 0.4)}<rect x="31" y="41" width="5" height="2" fill="#29adff"/><rect x="36" y="41" width="2" height="2" fill="#d58c5d"/></g>')
    steam = ""
    for x, dl in [(62, 0), (64, 0.8), (63, 1.6)]:
        steam += (f'<rect x="{x}" y="35" width="1" height="2" fill="#c2c3c7" opacity="0">'
                  f'<animate attributeName="y" values="35;29" dur="2.4s" begin="-{dl}s" repeatCount="indefinite"/>'
                  f'<animate attributeName="opacity" values="0;.8;0" dur="2.4s" begin="-{dl}s" repeatCount="indefinite"/></rect>')
    twinkle = ""
    for i, (x, y) in enumerate([(8, 9), (12, 12), (18, 8), (23, 13)]):
        twinkle += f'<rect x="{x}" y="{y}" width="1" height="1" fill="#fff1e8">{anim_discrete([1, 1, 0, 1], 2 + i * 0.6, begin=i * 0.5)}</rect>'
    cat = Canvas(W, H)
    cat_key = {"k": INK, "o": "#ffa300", "O": "#ab5236", "p": "#ff77a8"}
    cat.sprite(41, 17, ["..k...k.......", ".kok.kok......", ".kooookookk...", "kooOoooOoook..",
                        "kpoooOooooOok.", ".kkkkkkkkkkkk."], cat_key)
    tail_a = layer(["k.", "ok", "ok", "ok", ".k"], cat_key, 52, 19)
    tail_b = layer(["..k", ".ok", "ok.", "ok.", "k.."], cat_key, 52, 19)
    tail = f'<g>{anim_discrete([1, 0], 1.6)}{tail_a}</g><g opacity="0">{anim_discrete([0, 1], 1.6)}{tail_b}</g>'
    zzz = (f'<g fill="#c2c3c7" opacity="0"><animate attributeName="opacity" values="0;1;0" dur="2.8s" repeatCount="indefinite"/>'
           f'<animateTransform attributeName="transform" type="translate" values="0 0;2 -4" dur="2.8s" repeatCount="indefinite"/>'
           f'<path d="M45 14h3v1h-1v1h-1v1h2v1h-3v-1h1v-1h1v-1h-2z"/></g>')
    light = ('<path d="M64 33L58 43h20L70 33z" fill="#ffec27" opacity=".1">'
             '<animate attributeName="opacity" values=".1;.13;.1" dur="3s" repeatCount="indefinite"/></path>')
    return base_svg + light + "".join(screen) + cursor + hands + steam + twinkle + cat.svg() + tail + zzz


# ---------------------------------------------------------------- About
class Session:
    """A terminal session that plays once: commands type out, their output prints line by line,
    then a fresh prompt blinks. Everything sits in its final place, so the finished screen is what
    shows wherever animation doesn't run."""

    def __init__(self, T, idp):
        self.T, self.idp, self.n = T, idp, 0
        self.t = 0.8
        self.defs, self.body = [], []

    @staticmethod
    def appear(t, content):
        d = t + 0.01
        return (f'<g><animate attributeName="opacity" calcMode="discrete" values="0;1" keyTimes="0;{t / d:.4f}" '
                f'dur="{d:.2f}s" fill="freeze"/>{content}</g>')

    def command(self, cmd, x, y, per_char=0.1, pause=0.3):
        T = self.T
        check_text(cmd)
        start = self.t
        self.body.append(self.appear(start, T(">", x, y, GREEN, 2)) if start > 0.8 else T(">", x, y, GREEN, 2))
        tx = x + 24
        n = len(cmd)
        t0 = start + pause
        D = t0 + n * per_char
        widths = ["0"] + [f"{k * 12}" for k in range(1, n + 1)]
        times = ["0"] + [f"{(t0 + k * per_char) / D:.4f}" for k in range(1, n + 1)]
        cid = f"{self.idp}{self.n}"
        self.n += 1
        self.defs.append(f'<clipPath id="{cid}"><rect x="{tx - 1}" y="{y - 4}" width="{n * 12 + 2}" height="26">'
                         f'<animate attributeName="width" calcMode="discrete" values="{";".join(widths)}" keyTimes="{";".join(times)}" '
                         f'dur="{D:.2f}s" fill="freeze"/></rect></clipPath>')
        self.body.append(f'<g clip-path="url(#{cid})">{T(cmd, tx, y, CREAM, 2)}</g>')
        # the cursor rides along while typing, then steps aside for the output
        xs = [f"{tx + k * 12}" for k in range(0, n + 1)]
        end = D + 0.25
        self.body.append(
            f'<rect x="{tx}" y="{y - 1}" width="10" height="16" fill="{GREEN}" opacity="0">'
            f'<animate attributeName="x" calcMode="discrete" values="{";".join(xs)}" keyTimes="{";".join(times)}" dur="{D:.2f}s" fill="freeze"/>'
            f'<animate attributeName="opacity" calcMode="discrete" values="0;1;0" keyTimes="0;{(start if start > 0.8 else 0) / (end + 0.01):.4f};{end / (end + 0.01):.4f}" '
            f'dur="{end + 0.01:.2f}s" fill="freeze"/></rect>')
        self.t = end + 0.1

    def output(self, content, step=0.1):
        self.body.append(self.appear(self.t, content))
        self.t += step

    def prompt(self, x, y):
        T = self.T
        self.body.append(self.appear(self.t, T(">", x, y, GREEN, 2)))
        self.body.append(f'<rect x="{x + 24}" y="{y - 1}" width="10" height="16" fill="{GREEN}" opacity="0">'
                         f'<animate attributeName="opacity" calcMode="discrete" values="1;0" dur="1.1s" begin="{self.t:.2f}s" repeatCount="indefinite"/></rect>')


def para_lines(T, text, x, y, width, base=CREAM, hl=YELLOW, lh=26):
    check_text(text.replace("**", ""))
    return [(draw_segs(T, segs, x, y + i * lh, base, hl), y + i * lh) for i, segs in enumerate(wrap(text, width))]


def about(narrow):
    T = Text("g")
    S = Session(T, "tw")
    if not narrow:
        W = WIDE
        room = f'<g transform="translate(26 26) scale(4)">{room_body()}</g>'
        x = 26 + 320 + 30
        S.command("whoami", x, 30, per_char=0.11)
        for svg, _ in para_lines(T, ABOUT_TEXT, x, 68, (WIDE - 34 - x) // 12):
            S.output(svg)
        S.t += 0.35
        y = 26 + 256 + 26
        S.command("cat profile.txt", 30, y, per_char=0.07)
        y += 36
        for label, value in ABOUT_FACTS:
            check_text(label, value)
            S.output(T(label, 30, y, GREEN, 2) + T(value, 30 + 132, y, CREAM, 2), step=0.13)
            y += 30
        S.t += 0.15
        S.prompt(30, y)
        H = y + 18 + 18
    else:
        W = NARROW
        room = f'<g transform="translate(18 18) scale(4)">{room_body()}</g>'
        y = 18 + 256 + 24
        S.command("whoami", 20, y, per_char=0.11)
        y += 36
        lines = para_lines(T, ABOUT_TEXT, 20, y, 26, lh=24)
        for svg, _ in lines:
            S.output(svg, step=0.08)
        y += len(lines) * 24 + 16
        S.t += 0.35
        S.command("cat profile.txt", 20, y, per_char=0.07)
        y += 36
        for label, value in ABOUT_FACTS:
            check_text(label, value)
            block = T(label, 20, y, GREEN, 2)
            y += 24
            for svg, ly in para_lines(T, value, 20, y, 26, lh=24):
                block += svg
                y = ly + 24
            S.output(block, step=0.13)
            y += 10
        S.t += 0.15
        S.prompt(20, y)
        H = y + 18 + 18
    alt = ("About me. Full-stack software developer. " + ABOUT_TEXT.replace("**", "") + " "
           + " ".join(f"{l.title()}: {v}." for l, v in ABOUT_FACTS))
    body = panel(W, H) + room + "".join(S.body) + shine(W, H, 12)
    return doc(W, H, body, T.defs() + SHINE + "".join(S.defs), alt,
               "Pixel art: me coding at night on a chunky retro monitor while a cat naps on top of it. "
               "Next to it a terminal runs whoami and cat profile.txt.")


# ---------------------------------------------------------------- experience
def experience(narrow):
    T = Text("g")
    W = NARROW if narrow else WIDE
    x0, x1 = (20, W - 30) if narrow else (30, W - 36)
    width = (x1 - x0) // 12
    y = 26
    body = ""
    if not narrow:
        body += T(JOB["company"], x0, y, CREAM, 3)
        body += T(JOB["when"], x1, y + 4, GREEN, 2, "end")
        y += 21 + 16
        body += T(JOB["role"], x0, y, MUTED, 2)
        y += 30
    else:
        body += T("4 WAY", x0, y, CREAM, 3) + T("TECHNOLOGIES", x0, y + 30, CREAM, 3)
        y += 30 + 21 + 14
        body += T(JOB["when"], x0, y, GREEN, 2)
        y += 24
        b, y = paragraph(T, JOB["role"], x0, y, width, MUTED, MUTED, lh=24)
        body += b
        y += 6
    for blk in JOB["blocks"]:
        check_text(blk["name"], blk["sub"], *blk["badges"], *blk["bullets"])
        body += f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="2" fill="{EDGE}"/>'
        y += 20
        if not narrow:
            bw = sum(chip_width(T, b) for b in blk["badges"]) + 8 * (len(blk["badges"]) - 1)
            cx = x1 - bw
            for b in blk["badges"]:
                s, w = chip(T, b, cx, y - 4, YELLOW)
                body += s
                cx += w + 8
            body += T(blk["name"], x0, y + 1, GREEN, 2)
            y += 32
            b, y = paragraph(T, blk["sub"], x0, y, width, MUTED, MUTED)
        else:
            b, y = paragraph(T, blk["name"], x0, y, width, GREEN, GREEN, lh=24)
            body += b
            s, y = chips(T, blk["badges"], x0, y + 4, x1, YELLOW)
            body += s
            y += 14
            b, y = paragraph(T, blk["sub"], x0, y, width, MUTED, MUTED, lh=24)
        body += b
        y += 8
        for item in (blk["short"] if narrow else blk["bullets"]):
            body += T("•", x0 + 4, y, GREEN, 2)
            b, y = paragraph(T, item, x0 + 28, y, width - 2, CREAM, YELLOW, lh=24 if narrow else 26)
            body += b
            y += 4 if narrow else 2
        y += 12
    body += f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="2" fill="{EDGE}"/>'
    y += 20
    b, y = paragraph(T, JOB["footer"], x0, y, width, MUTED, MUTED, lh=24)
    body += b
    H = y + 14
    alt = (f"What I've shipped. Software Developer at 4 Way Technologies, Delhi, Aug 2024 to now. "
           + " ".join(f"{blk['name'].title()} ({', '.join(blk['badges'])}): {blk['sub']}. " + " ".join(i + "." for i in blk["bullets"])
                      for blk in JOB["blocks"]) + " " + JOB["footer"])
    return doc(W, H, panel(W, H) + body + shine(W, H, 13), T.defs() + SHINE, alt)


# ---------------------------------------------------------------- arcade blurb
def arcade_info(narrow):
    T = Text("g")
    check_text(ARCADE_TITLE)
    W = NARROW if narrow else WIDE
    x0, x1 = (20, W - 30) if narrow else (30, W - 36)
    width = (x1 - x0) // 12
    y = 26
    body = T(ARCADE_TITLE, x0, y, YELLOW, 3)
    y += 21 + 18
    b, y = paragraph(T, ARCADE_TEXT, x0, y, width, CREAM, YELLOW, lh=24 if narrow else 26)
    body += b
    y += 8
    b, y = paragraph(T, ARCADE_NOTE, x0, y, width, MUTED, MUTED, lh=24)
    body += b
    H = y + 14
    alt = f"{ARCADE_TITLE}: {ARCADE_TEXT} {ARCADE_NOTE}"
    return doc(W, H, panel(W, H) + body + shine(W, H, 14), T.defs() + SHINE, alt)


# ---------------------------------------------------------------- tech stack
def stack_svg(narrow):
    T = Text("s")
    W = NARROW if narrow else WIDE
    pad, chip_h, gap = (14, 24, 6) if narrow else (22, 24, 8)
    label_w = 0 if narrow else 170
    x_max = W - pad
    rows_svg, y = [], 18 if narrow else 22
    for label, items in STACK:
        check_text(label, *items)
        rows_svg.append(T(label, pad, y + (2 if narrow else 6), GREEN, 2))
        if narrow:
            y += 26
        x = pad + label_w
        line_y = y
        for item in items:
            w = chip_width(T, item)
            if x + w > x_max and x > pad + label_w:
                x = pad + label_w
                line_y += chip_h + gap
            s, _ = chip(T, item, x, line_y)
            rows_svg.append(s)
            x += w + gap
        y = line_y + chip_h + (16 if narrow else 18)
    H = y + 6
    body = panel(W, H) + "".join(rows_svg) + shine(W, H, 10)
    alt = "; ".join(f"{label.title()}: {', '.join(items)}" for label, items in STACK)
    return doc(W, H, body, T.defs() + SHINE, f"Tech stack. {alt}")


# ---------------------------------------------------------------- project cards
def project(name, title, icon_name, desc, tech, narrow):
    T = Text("g")
    check_text(title, desc, *tech)
    W = NARROW if narrow else WIDE
    x0, x1 = (20, W - 30) if narrow else (30, W - 36)
    width = (x1 - x0) // 12
    body = icon(icon_name, x0 - 2, 20)
    tscale = 3 if (not narrow or T.width(title, 3) <= x1 - x0 - 40) else 2
    body += T(title, x0 + 40, 24 if tscale == 3 else 27, CREAM, tscale)
    if not narrow:
        body += T("VIEW CODE ▶", x1, 28, GREEN, 2, "end")
        b, y = paragraph(T, desc, x0 + 40, 62, width - 3, MUTED, MUTED)
        body += b
        s, y = chips(T, tech, x0 + 40, y + 6, x1)
    else:
        b, y = paragraph(T, desc, x0, 62, width, MUTED, MUTED, lh=24)
        body += b
        s, y = chips(T, tech, x0, y + 8, x1)
        body += T("VIEW CODE ▶", x1, y + 16, GREEN, 2, "end")
        y += 16 + 14
    body += s
    H = y + 22
    alt = f"{title.title()}: {desc}. Built with {', '.join(tech)}. Opens the code on GitHub."
    return doc(W, H, panel(W, H) + body, T.defs(), alt)


# ---------------------------------------------------------------- contact: the game's high-score table
def scores_alt():
    """The table in words, for the picture's title and the README's alt text."""
    rows = "; ".join(f"{r.lower()}, {said}" for r, _, _, said in HIGH_SCORES + [NEXT_UP])
    return f"High scores: {rows}{'' if rows[-1] in '.?!' else '.'} {CONTACT_TEXT} {CONTACT_NOTE}"


def contact(narrow):
    """The last screen of the page, a bookend to the title screen: the game's high-score table filled with
    real numbers. The colours chase down the rows as on an arcade cabinet, and the open fifth place blinks.
    The README links the whole picture to my email."""
    T = Text("g")
    W = NARROW if narrow else WIDE
    mid = (W - 6) // 2
    rows = HIGH_SCORES + [NEXT_UP]
    check_text(*(s for row in rows for s in row[:3]), CONTACT_TEXT, CONTACT_NOTE)
    css, defs = [], []

    # the heading, in the logo lettering of the title screen, with the same shine
    unit = 1 if narrow else 2
    art, letters, lw, lh = logo_art(SCORES_TITLE, unit)
    y = 24 if narrow else 30
    defs.append(f'<clipPath id="hc"><path d="{letters}"/></clipPath>')
    sweep = "".join(f"M{-r} {r}h3v1h-3z" for r in range(lh))
    head = (f'<g transform="translate({mid - lw * GP // 2} {y}) scale({GP})">{art}<g clip-path="url(#hc)">'
            f'<g class="shine a"><path fill="{CREAM}" fill-opacity=".85" d="{sweep}"/></g></g></g>')
    css.append(keyframes("shine", [(0, "transform:translateX(-4px)", lw + 4), (0.2, f"transform:translateX({lw}px)", 1)])
               + ".shine{animation:shine 5s 1s infinite backwards}")
    y += lh * GP + (20 if narrow else 28)

    # the table: rank, score lined up on its last digit, and what it counts
    scale, pitch, gap = (2, 26, 16) if narrow else (3, 38, 36)
    rank_w = max(T.width(row[0], scale) for row in rows)
    score_w = max(T.width(row[1], scale) for row in rows)
    what_w = max(T.width(row[2], scale) for row in rows)
    x_rank = mid - (rank_w + gap + score_w + gap + what_w) // 2
    x_score = x_rank + rank_w + gap + score_w
    x_what = x_score + gap
    assert x_rank >= 16 and x_what + what_w <= W - 22, "the score table is too wide for the panel"
    n, step = len(SCORE_COLOURS), 0.5
    css.append(keyframes("cyc", [(s / n, f"fill:{SCORE_COLOURS[-s % n]}", 1) for s in range(n)])
               + f".cyc{{animation:cyc {n * step:g}s infinite}}")
    css.append(keyframes("blink", [(0, "opacity:1", 1), (0.65, "opacity:0", 1)]) + ".blink{animation:blink 1.2s infinite}")
    table = ""
    for k, (rank, score, what, _) in enumerate(rows):
        def line(fill, d=0):
            return (T(rank, x_rank + d, y + d, fill, scale) + T(score, x_score + d, y + d, fill, scale, "end")
                    + T(what, x_what + d, y + d, fill, scale))
        shadow = line(INK, scale)  # one font pixel down and right, like the game's HUD
        if k < len(HIGH_SCORES):
            # every row starts on its own colour and steps down the list; standing still, it keeps that one
            table += (shadow + f'<g class="cyc a" fill="{SCORE_COLOURS[k]}" '
                      f'style="animation-delay:-{(n - k) % n * step:g}s">{line(None)}</g>')
        else:
            table += f'<g class="blink a">{shadow}{line(CREAM)}</g>'
        y += pitch
    y += 14 if narrow else 22

    # the invitation under the table
    width = (W - 40) // 12 if narrow else 46
    text, y = paragraph(T, CONTACT_TEXT, mid, y, width, CREAM, YELLOW, lh=24 if narrow else 26, anchor="middle")
    y += 6
    note = ""
    for part in CONTACT_NOTE.split(" · ") if narrow else [CONTACT_NOTE]:  # on a phone, one line each
        b, y = paragraph(T, part, mid, y, width, GREEN, GREEN, lh=24, anchor="middle")
        note += b
    H = y + 16

    stars = ""
    if not narrow:
        rnd, field = seeded(7), Rects()
        for _ in range(60):
            sx, sy = 4 * int(rnd() * (W - 30) / 4) + 12, 4 * int(rnd() * (H - 40) / 4) + 12
            if x_rank - 48 < sx < x_what + what_w + 40 or rnd() < 0.55:
                continue  # keep clear of the words, and sparse
            field.add(sx, sy, 4, 4, CREAM if rnd() < 0.5 else "#83769c")
        stars = field.svg()

    css.append("@media (prefers-reduced-motion:reduce){.a{animation:none!important}}")
    alt = scores_alt()
    return doc(W, H, panel(W, H) + stars + head + table + text + note,
               f"<style>{''.join(css)}</style>" + "".join(defs) + T.defs(), alt,
               "Pixel art: an arcade high-score table in the lettering of my game's title screen. Its colours "
               "chase down the rows, and the empty fifth place blinks.")


# ---------------------------------------------------------------- everything
def main():
    for narrow in (False, True):
        sfx = "-narrow" if narrow else ""
        save(f"hero{sfx}.svg", title_screen(narrow))
        save(f"about{sfx}.svg", about(narrow))
        save(f"experience{sfx}.svg", experience(narrow))
        save(f"arcade{sfx}.svg", arcade_info(narrow))
        save(f"stack{sfx}.svg", stack_svg(narrow))
        save(f"contact{sfx}.svg", contact(narrow))
        for n, (key, title, ic) in enumerate(SECTIONS, 1):
            save(f"title-{key}{sfx}.svg", title_bar(n, title, ic, narrow))
        for name, title, ic, desc, tech in PROJECTS:
            save(f"project-{name}{sfx}.svg", project(name, title, ic, desc, tech, narrow))
    for key, label in NAV:
        save(f"nav-{key}.svg", nav_button(label))
    buttons()
    print("wrote", len(os.listdir(OUT)), "files to", os.path.relpath(OUT, ROOT))


if __name__ == "__main__":
    main()
