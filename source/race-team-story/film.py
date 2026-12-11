import cairocffi as cairo, math, subprocess, sys, os

W, H, FPS = 1280, 720, 30
BG = (0.957, 0.937, 0.902)
INK = (0.122, 0.141, 0.188)
MUTED = (0.45, 0.46, 0.50)
RED = (0.894, 0.341, 0.180)
TEAL = (0.165, 0.616, 0.561)
AMBER = (0.949, 0.647, 0.255)
BLUE = (0.235, 0.384, 0.624)
PAPER = (1, 1, 1)
FONT = "Inter"

def clamp(x, a=0, b=1): return max(a, min(b, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def back(x):
    x = clamp(x); c = 1.7
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def seg(t, a, b): return ease((t - a) / (b - a))

def rgb(c, ctx, a=1): ctx.set_source_rgba(*c, a)

def text(ctx, s, x, y, size, c=INK, bold=False, align="left", a=1, italic=False):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_ITALIC if italic else cairo.FONT_SLANT_NORMAL,
                         cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    ext = ctx.text_extents(s); adv = ext[4]
    if align == "center": x -= adv / 2
    elif align == "right": x -= adv
    rgb(c, ctx, a); ctx.move_to(x, y); ctx.show_text(s)
    return adv

def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    ctx.close_path()

def person(ctx, x, y, s=1, c=INK, a=1):
    rgb(c, ctx, a)
    ctx.arc(x, y - 58 * s, 16 * s, 0, 2 * math.pi); ctx.fill()
    rrect(ctx, x - 22 * s, y - 38 * s, 44 * s, 52 * s, 16 * s); ctx.fill()

def check(ctx, x, y, s, c=TEAL, a=1):
    rgb(c, ctx, a); ctx.set_line_width(4 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(x - 9 * s, y); ctx.line_to(x - 2 * s, y + 7 * s); ctx.line_to(x + 10 * s, y - 8 * s); ctx.stroke()

def car(ctx, x, y, s=1, c=RED, a=1, spin=0):
    # simple generic side-view race car, x,y = centre of ground line
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rgb(c, ctx, a)
    ctx.move_to(-120, -18); ctx.line_to(-110, -42); ctx.line_to(-40, -46); ctx.line_to(-15, -62)
    ctx.line_to(20, -62); ctx.line_to(40, -44); ctx.line_to(125, -32); ctx.line_to(130, -18); ctx.close_path(); ctx.fill()
    ctx.rectangle(-135, -70, 18, 34); ctx.fill()          # rear wing
    ctx.rectangle(118, -26, 26, 8); ctx.fill()            # front wing
    rgb(INK, ctx, a); ctx.arc(2, -60, 9, math.pi, 2 * math.pi); ctx.fill()  # helmet
    for wx in (-82, 84):
        rgb(INK, ctx, a); ctx.arc(wx, -18, 22, 0, 2 * math.pi); ctx.fill()
        rgb(BG, ctx, a); ctx.arc(wx, -18, 8, 0, 2 * math.pi); ctx.fill()
        rgb(INK, ctx, a); ctx.set_line_width(3)
        ctx.move_to(wx + 8 * math.cos(spin), -18 + 8 * math.sin(spin)); ctx.line_to(wx, -18); ctx.stroke()
    ctx.restore()

def caption(ctx, label, line, t, D, line2=None):
    a = seg(t, 0.2, 0.8)
    text(ctx, label.upper(), 80, 600, 15, MUTED, bold=True, a=a)
    text(ctx, line, 80, 640, 30, INK, bold=True, a=a)
    if line2: text(ctx, line2, 80, 678, 22, MUTED, a=seg(t, 0.6, 1.2))

STATIONS = ["Factory", "Strategy", "Race car", "Pit stop", "Race"]
SUB = ["design", "handover", "generate + check", "decide", "operate"]
def track_bar(ctx, active, t):
    x0, x1, y = 160, 1120, 64
    rgb(MUTED, ctx, 0.35); ctx.set_line_width(3); ctx.move_to(x0, y); ctx.line_to(x1, y); ctx.stroke()
    step = (x1 - x0) / 4
    rgb(INK, ctx); ctx.set_line_width(3)
    ctx.move_to(x0, y); ctx.line_to(x0 + step * (active - 1 + seg(t, 0, 0.8)) if active > 0 else x0, y); ctx.stroke()
    for i, n in enumerate(STATIONS):
        cx = x0 + step * i
        on = i == active; done = i < active
        rgb(RED if on else (INK if done else BG), ctx); ctx.arc(cx, y, 11 if on else 8, 0, 2 * math.pi); ctx.fill()
        rgb(INK if (on or done) else MUTED, ctx); ctx.set_line_width(2.5); ctx.arc(cx, y, 11 if on else 8, 0, 2 * math.pi); ctx.stroke()
        text(ctx, n, cx, y + 34, 16, INK if on else MUTED, bold=on, align="center")
        text(ctx, SUB[i], cx, y + 54, 13, RED if on else MUTED, align="center", a=1 if on else 0.7)

# ---------------- scenes ----------------
def s_title(ctx, t, D):
    text(ctx, "Who is really in control?", W / 2, 340, 64, INK, bold=True, align="center", a=seg(t, 0.2, 1.0))
    text(ctx, "A short story about people and machines in delivery", W / 2, 400, 26, MUTED, align="center", a=seg(t, 0.9, 1.7))
    rgb(RED, ctx, seg(t, 1.2, 2)); ctx.rectangle(W / 2 - 40, 440, 80 * seg(t, 1.2, 2.2), 5); ctx.fill()

def s_approver(ctx, t, D):
    # desk
    rgb(INK, ctx); ctx.rectangle(360, 470, 560, 14); ctx.fill()
    ctx.rectangle(390, 484, 12, 70); ctx.fill(); ctx.rectangle(878, 484, 12, 70); ctx.fill()
    shrink = 1 - 0.15 * seg(t, 4, 7)
    person(ctx, 470, 470, 1.6 * shrink + 0.0, INK)
    # pile of output
    n = int(34 * seg(t, 0.6, 6.0))
    for i in range(n):
        y = 462 - i * 11
        off = math.sin(i * 1.7) * 8
        rgb(PAPER, ctx); ctx.rectangle(640 + off, y - 9, 170, 10); ctx.fill()
        rgb(INK, ctx, 0.5); ctx.set_line_width(1.2); ctx.rectangle(640 + off, y - 9, 170, 10); ctx.stroke()
    # counters
    lines = int(12000 * seg(t, 0.6, 6.0))
    text(ctx, "AI-generated lines", 980, 150, 15, MUTED, bold=True)
    text(ctx, f"{lines:,}", 980, 196, 44, INK, bold=True)
    text(ctx, "understood by the approver", 980, 250, 15, MUTED, bold=True)
    text(ctx, "?", 980, 296, 44, RED, bold=True)
    # stamp
    if t > 6.4:
        k = back((t - 6.4) / 0.35); sc = 2.2 - 1.2 * k
        ctx.save(); ctx.translate(725, 270); ctx.rotate(-0.18); ctx.scale(sc, sc)
        a = clamp((t - 6.4) / 0.15)
        rgb(RED, ctx, a); ctx.set_line_width(6); rrect(ctx, -130, -38, 260, 76, 10); ctx.stroke()
        text(ctx, "APPROVED", 0, 16, 44, RED, bold=True, align="center", a=a)
        ctx.restore()
    caption(ctx, "The problem · The Approver", "One person signs off on output they never shaped.", t, D,
            "Speed went up. Understanding didn't.")

def s_problem(ctx, t, D):
    text(ctx, "The machine is fast.", W / 2, 300, 52, INK, bold=True, align="center", a=seg(t, 0.2, 0.9))
    text(ctx, "That isn't the problem.", W / 2, 362, 52, MUTED, bold=True, align="center", a=seg(t, 1.0, 1.7))
    text(ctx, "The problem is where the people are.", W / 2, 460, 34, RED, bold=True, align="center", a=seg(t, 2.4, 3.1))

def s_team(ctx, t, D):
    text(ctx, "What if delivery ran like a race team?", W / 2, 230, 48, INK, bold=True, align="center", a=seg(t, 0.2, 0.9))
    x = -200 + (W / 2 + 200) * ease((t - 0.8) / 1.6)
    rgb(INK, ctx, 0.15); ctx.rectangle(0, 470, W, 4); ctx.fill()
    car(ctx, x, 470, 1.3, RED, spin=t * 20)
    text(ctx, "Not one driver. A whole team, each owning a part.", W / 2, 560, 26, MUTED, align="center", a=seg(t, 2.4, 3.0))

def s_factory(ctx, t, D):
    track_bar(ctx, 0, t)
    # blueprint drawn progressively
    rgb(BLUE, ctx, 0.08); rrect(ctx, 330, 170, 620, 330, 14); ctx.fill()
    rgb(BLUE, ctx, 0.25); ctx.set_line_width(1)
    for gx in range(350, 950, 30): ctx.move_to(gx, 180); ctx.line_to(gx, 490)
    for gy in range(190, 500, 30): ctx.move_to(340, gy); ctx.line_to(940, gy)
    ctx.stroke()
    p = seg(t, 0.4, 3.2)
    ctx.save(); ctx.rectangle(330, 170, 620 * p, 330); ctx.clip()
    car(ctx, 640, 400, 1.5, BLUE, a=0.9)
    ctx.restore()
    for i, (px, c) in enumerate(((250, INK), (1030, INK), (640, INK))):
        a = seg(t, 0.8 + i * 0.5, 1.4 + i * 0.5)
        py = 560 if i < 2 else 170
        if i == 2: continue
        person(ctx, px, 470, 1.3, c, a)
    # decision tags
    for i, (lbl, tx, ty) in enumerate((("decision", 470, 230), ("decision", 760, 250), ("decision", 600, 470))):
        a = seg(t, 2.2 + i * 0.4, 2.6 + i * 0.4)
        rgb(AMBER, ctx, a); rrect(ctx, tx - 50, ty - 18, 100, 28, 14); ctx.fill()
        text(ctx, lbl, tx, ty + 1, 14, INK, bold=True, align="center", a=a)
    caption(ctx, "1 · The factory — inception & design", "People shape the car before it ever races.", t, D,
            "Decisions are made, visibly, by those who will own them.")

def s_strategy(ctx, t, D):
    track_bar(ctx, 1, t)
    # strategy board
    rgb(PAPER, ctx); rrect(ctx, 380, 150, 520, 360, 16); ctx.fill()
    rgb(INK, ctx); ctx.set_line_width(3); rrect(ctx, 380, 150, 520, 360, 16); ctx.stroke()
    text(ctx, "RACE PLAN", 410, 190, 16, MUTED, bold=True)
    # oval track draws itself
    p = seg(t, 0.3, 2.2)
    ctx.new_path(); ctx.save(); ctx.translate(640, 335); ctx.scale(1.0, 0.55)
    rgb(INK, ctx); ctx.set_line_width(6)
    ctx.arc(0, 0, 190, -math.pi / 2, -math.pi / 2 + 2 * math.pi * p); ctx.restore(); ctx.stroke()
    pts = [(640, 230, "spec"), (830, 335, "contract"), (640, 440, "gate")]
    for i, (x, y, l) in enumerate(pts):
        a = seg(t, 1.8 + i * 0.4, 2.2 + i * 0.4)
        rgb(RED, ctx, a); ctx.arc(x, y, 10, 0, 2 * math.pi); ctx.fill()
        text(ctx, l, x + 16 if x > 700 else x, y - 18 if x <= 700 else y + 5, 16, INK, bold=True,
             align="left" if x > 700 else "center", a=a)
    person(ctx, 290, 470, 1.3, INK, seg(t, 0.2, 0.8))
    caption(ctx, "2 · Strategy — the handover", "The plan is set before the race starts.", t, D,
            "A clear spec the machine can follow, and people still recognise.")

def s_race(ctx, t, D):
    track_bar(ctx, 2, t)
    # scrolling track
    rgb(INK, ctx, 0.12); ctx.rectangle(0, 330, W, 90); ctx.fill()
    off = (t * 900) % 120
    rgb(PAPER, ctx)
    for i in range(-1, 13):
        ctx.rectangle(i * 120 - off, 372, 60, 6); ctx.fill()
    bob = math.sin(t * 30) * 1.5
    car(ctx, 520, 408 + bob, 1.0, RED, spin=t * 40)
    for i in range(4):
        rgb(INK, ctx, 0.25); ctx.set_line_width(3)
        ctx.move_to(360 - i * 30, 360 + i * 12); ctx.line_to(300 - i * 30 - (t * 50 % 30), 360 + i * 12); ctx.stroke()
    # telemetry panel
    checks = ["tests", "validators", "policy", "contracts"]
    for i, c in enumerate(checks):
        x = 300 + i * 180
        rgb(PAPER, ctx); rrect(ctx, x, 460, 160, 70, 10); ctx.fill()
        rgb(INK, ctx, 0.25); ctx.set_line_width(1.5); rrect(ctx, x, 460, 160, 70, 10); ctx.stroke()
        text(ctx, c, x + 20, 502, 18, INK, bold=True)
        ph = (t * 1.3 + i * 0.37) % 1
        check(ctx, x + 132, 494, 1.1, TEAL, 0.35 + 0.65 * (1 if ph < 0.6 else 0.3))
    text(ctx, "TELEMETRY · EVERY LAP", 300, 450, 13, MUTED, bold=True)
    laps = int(t * 6)
    text(ctx, f"lap {laps:>3}", 980, 170, 30, INK, bold=True)
    text(ctx, "all green", 980, 205, 18, TEAL, bold=True)
    caption(ctx, "3 · The race car — generate & check", "The machine runs fast. Machines check every lap.", t, D,
            "Most problems are caught by telemetry, not by people.")

def s_pit(ctx, t, D):
    track_bar(ctx, 3, t)
    # radio bubble
    a = seg(t, 0.2, 0.7)
    rgb(INK, ctx, a); rrect(ctx, 300, 140, 680, 80, 18); ctx.fill()
    ctx.move_to(420, 220); ctx.line_to(400, 250); ctx.line_to(460, 220); ctx.fill()
    text(ctx, "“Box, box — this change breaks a contract.”", 640, 190, 26, PAPER, bold=True, align="center", a=a)
    # car arrives and stops
    x = 1500 - (1500 - 640) * ease((t - 0.8) / 1.4)
    rgb(INK, ctx, 0.12); ctx.rectangle(0, 420, W, 6); ctx.fill()
    car(ctx, x, 420, 1.3, RED, spin=x / 20)
    # crew: three people, one per part
    for i, (px, lbl) in enumerate(((500, "own"), (640, "own"), (780, "own"))):
        k = seg(t, 2.3 + i * 0.2, 2.7 + i * 0.2)
        person(ctx, px, 540, 1.0, TEAL, k)
        if k > 0.5: check(ctx, px + 28, 470, 1.0, TEAL, seg(t, 3.4 + i * 0.25, 3.7 + i * 0.25))
    stop = clamp((t - 2.3) / 2.0) * 2.4
    text(ctx, f"{stop:0.1f} s", 1060, 320, 40, INK, bold=True, a=seg(t, 2.2, 2.5))
    text(ctx, "few decisions · prepared · owned", 1060, 350, 15, MUTED, bold=True, align="center", a=seg(t, 4.2, 4.8)) if False else None
    caption(ctx, "4 · The pit stop — humans decide", "People step in only for the few decisions that matter.", t, D,
            "Short, prepared, and each person owns their part.")

def s_ops(ctx, t, D):
    track_bar(ctx, 4, t)
    cx, cy, rx, ry = 560, 330, 300, 140
    rgb(INK, ctx, 0.15); ctx.set_line_width(26)
    ctx.new_path(); ctx.save(); ctx.translate(cx, cy); ctx.scale(1, ry / rx); ctx.arc(0, 0, rx, 0, 2 * math.pi); ctx.restore(); ctx.stroke()
    ang = t * 2.0
    for k in range(6):
        a2 = ang - k * 0.08
        rgb(RED, ctx, 1 - k * 0.16); ctx.arc(cx + rx * math.cos(a2), cy + ry * math.sin(a2), 13 - k, 0, 2 * math.pi); ctx.fill()
    # health panel
    rgb(PAPER, ctx); rrect(ctx, 930, 220, 250, 210, 14); ctx.fill()
    rgb(INK, ctx, 0.25); ctx.set_line_width(1.5); rrect(ctx, 930, 220, 250, 210, 14); ctx.stroke()
    text(ctx, "RUNNING", 955, 255, 14, MUTED, bold=True)
    for i, (l, c) in enumerate((("flows", TEAL), ("latency", TEAL), ("errors", AMBER))):
        rgb(c, ctx); ctx.arc(965, 295 + i * 40, 8, 0, 2 * math.pi); ctx.fill()
        text(ctx, l, 985, 301 + i * 40, 20, INK, bold=True)
    text(ctx, f"lap {int(t * 2.0 / (2 * math.pi) * 10) + 120}", cx, cy + 10, 30, INK, bold=True, align="center")
    caption(ctx, "5 · The race — operations", "In the end, it has to run. Lap after lap.", t, D,
            "What was shaped at the factory is what pays off here.")

def s_compare(ctx, t, D):
    rgb(INK, ctx, 0.15); ctx.rectangle(W / 2 - 1, 120, 2, 420); ctx.fill()
    al, ar = seg(t, 0.2, 0.8), seg(t, 1.2, 1.8)
    text(ctx, "REVIEWED AT THE END", 320, 160, 18, MUTED, bold=True, align="center", a=al)
    text(ctx, "DESIGNED IN FROM THE START", 960, 160, 18, RED, bold=True, align="center", a=ar)
    rows = [("people deciding", "1", "4"), ("lines generated", "12,000", "12,000"), ("decisions understood", "?", "4 / 4")]
    for i, (lbl, l, r) in enumerate(rows):
        y = 250 + i * 100
        text(ctx, lbl, 320, y, 16, MUTED, align="center", a=al)
        text(ctx, l, 320, y + 46, 42, INK, bold=True, align="center", a=al)
        text(ctx, lbl, 960, y, 16, MUTED, align="center", a=ar)
        text(ctx, r, 960, y + 46, 42, TEAL if i == 2 else INK, bold=True, align="center", a=seg(t, 1.4 + i * 0.4, 2.0 + i * 0.4))
    text(ctx, "Same speed. Different control.", W / 2, 610, 30, INK, bold=True, align="center", a=seg(t, 3.2, 3.8))

def s_end(ctx, t, D):
    text(ctx, "Control is designed in from the start,", W / 2, 320, 46, INK, bold=True, align="center", a=seg(t, 0.2, 0.9))
    text(ctx, "not reviewed in at the end.", W / 2, 390, 46, RED, bold=True, align="center", a=seg(t, 1.2, 1.9))
    text(ctx, "The Integration Manager · concept draft", W / 2, 480, 20, MUTED, align="center", a=seg(t, 2.4, 3.0))

SCENES = [(s_title, 4), (s_approver, 9.5), (s_problem, 5), (s_team, 5), (s_factory, 6.5), (s_strategy, 6.5),
          (s_race, 7), (s_pit, 7), (s_ops, 6.5), (s_compare, 6.5), (s_end, 5.5)]

def frame(fn, t, D):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    rgb(BG, ctx); ctx.paint()
    fn(ctx, t, D)
    f = min(clamp(t / 0.35), clamp((D - t) / 0.35))
    if f < 1: rgb(BG, ctx, 1 - f); ctx.paint()
    return surf

def render_scene(i, out):
    fn, D = SCENES[i]
    tmp = out + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                          "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for n in range(int(D * FPS)):
        s = frame(fn, n / FPS, D); s.flush(); p.stdin.write(bytes(s.get_data()))
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, out)

if __name__ == "__main__":
    if sys.argv[1] == "still":
        i, t = int(sys.argv[2]), float(sys.argv[3])
        frame(SCENES[i][0], t, SCENES[i][1]).write_to_png(sys.argv[4])
    else:
        for i in range(len(SCENES)): render_scene(i, f"scene{i:02d}.mp4")
