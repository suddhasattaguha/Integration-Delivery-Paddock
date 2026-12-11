import sys, json, math, os, subprocess
sys.path.insert(0, "/home/claude/film")
from film import *  # helpers, palette, car, person, text, rrect, check, seg, ease, back, clamp

durs = json.load(open("vo_durs.json"))
LEAD = 0.8
D = [durs[0] + LEAD + 1.4, durs[1] + LEAD + 1.4, durs[2] + LEAD + 1.4,
     durs[3] + LEAD + 1.4, durs[4] + LEAD + 1.4, durs[5] + LEAD + 3.2]
GREY = (0.78, 0.77, 0.74)

def dashed_box(ctx, x, y, w, h, a=1, c=MUTED):
    ctx.save(); ctx.set_dash([8, 6]); rgb(c, ctx, a); ctx.set_line_width(2.5)
    rrect(ctx, x, y, w, h, 12); ctx.stroke(); ctx.restore()

def ghost(ctx, x, y, s, a):
    ctx.save(); ctx.set_dash([5, 5]); rgb(MUTED, ctx, a); ctx.set_line_width(2)
    ctx.new_path(); ctx.arc(x, y - 58 * s, 16 * s, 0, 2 * math.pi); ctx.stroke()
    rrect(ctx, x - 22 * s, y - 38 * s, 44 * s, 52 * s, 16 * s); ctx.stroke(); ctx.restore()

def s0(ctx, t, D):
    words = [("Agents.", 2.9), ("Speed.", 3.6), ("Lower cost.", 4.3)]
    text(ctx, "THE DREAM", W / 2, 200, 16, MUTED, bold=True, align="center", a=seg(t, 0.3, 0.9))
    for i, (w_, ts) in enumerate(words):
        k = back((t - ts) / 0.4) if t > ts else 0
        text(ctx, w_, 300 + i * 340, 330, 56 * (0.6 + 0.4 * k) if k else 1, RED if i == 1 else INK, bold=True,
             align="center", a=clamp((t - ts) / 0.2))
    x = -250 + (W + 500) * ease((t - 5.0) / 1.6) ** 1.6
    rgb(INK, ctx, 0.15); ctx.rectangle(0, 500, W, 4); ctx.fill()
    car(ctx, x, 500, 1.2, RED, spin=t * 30)
    for i in range(5):
        if t > 5.2:
            rgb(INK, ctx, 0.2); ctx.set_line_width(3)
            ctx.move_to(x - 170 - i * 28, 460 + i * 9); ctx.line_to(x - 260 - i * 50, 460 + i * 9); ctx.stroke()

def s1(ctx, t, D):
    # road with fast car
    rgb(INK, ctx, 0.12); ctx.rectangle(0, 470, W, 80); ctx.fill()
    off = (t * 1000) % 120
    rgb(PAPER, ctx)
    for i in range(-1, 13): ctx.rectangle(i * 120 - off, 508, 60, 5); ctx.fill()
    car(ctx, 640 + math.sin(t * 2) * 30, 545, 0.9, RED, spin=t * 40)
    # three empty stations
    st = [("Factory", "who designed it?", 220, 0.8 + 2.7), ("Strategy wall", "who set the strategy?", 640, 0.8 + 4.0),
          ("Pit", "who is in the pit?", 1060, 0.8 + 5.3)]
    for name, q, cx, ts in st:
        a = seg(t, ts - 0.3, ts + 0.2)
        dashed_box(ctx, cx - 150, 140, 300, 230, a)
        text(ctx, name, cx, 178, 22, INK, bold=True, align="center", a=a)
        ghost(ctx, cx, 330, 1.2, a)
        text(ctx, "?", cx + 60, 290, 54, RED, bold=True, a=seg(t, ts, ts + 0.3))
        text(ctx, q, cx, 410, 18, MUTED, align="center", a=seg(t, ts, ts + 0.4))
    text(ctx, "fast", 640, 610, 18, RED, bold=True, align="center", a=seg(t, 0.8, 1.6))

def s2(ctx, t, D):
    text(ctx, "GENERATED INTEGRATION WORK", W / 2, 120, 16, MUTED, bold=True, align="center", a=seg(t, 0.2, 0.8))
    speed = 60 + 900 * seg(t, 6.4, 8.6)
    pos = 60 * t + 0.5 * 900 * max(0, t - 6.4) ** 2 / 2.2 if t < 8.6 else 60 * t + 900 * 1.1 + 960 * (t - 8.6)
    tw, gap = 150, 18
    labels = ["source → target", "pattern", "mapping", "adapter", "routing", "retry 3×", "format"]
    hi = seg(t, 0.8 + 4.6, 0.8 + 5.4) * (1 - seg(t, 6.6, 8.0))
    for row in range(3):
        y = 190 + row * 110
        for i in range(-2, 12):
            idx = i + int((pos + row * 70) // (tw + gap))
            x = i * (tw + gap) - ((pos + row * 70) % (tw + gap))
            judg = (idx * 7 + row * 3) % 17 == 0
            col = AMBER if judg else PAPER
            a = 1
            rgb(col, ctx, a); rrect(ctx, x, y, tw, 80, 10); ctx.fill()
            rgb(INK, ctx, 0.2); ctx.set_line_width(1.5); rrect(ctx, x, y, tw, 80, 10); ctx.stroke()
            lbl = "judgement" if judg else labels[(idx + row) % len(labels)]
            text(ctx, lbl, x + tw / 2, y + 47, 16, INK, bold=judg, align="center")
            if judg and hi > 0:
                rgb(RED, ctx, hi); ctx.set_line_width(4); rrect(ctx, x - 6, y - 6, tw + 12, 92, 14); ctx.stroke()
    # blur veil when buried
    v = seg(t, 7.2, 9.0)
    if v: rgb(BG, ctx, 0.55 * v); ctx.rectangle(0, 170, W, 340); ctx.fill()
    a1, a2 = seg(t, 0.8 + 1.2, 0.8 + 2.0), seg(t, 0.8 + 4.4, 0.8 + 5.0)
    text(ctx, "Most of it is routine.", 80, 600, 30, INK, bold=True, a=a1 * (1 - a2))
    text(ctx, "A few decisions need judgement.", 80, 600, 30, INK, bold=True, a=a2 * (1 - v))
    text(ctx, "At this speed, they get buried.", 80, 600, 30, RED, bold=True, a=v)

def s3(ctx, t, D):
    q = 1 - seg(t, 5.8, 6.4)
    text(ctx, "When it's built,", W / 2, 300, 50, INK, bold=True, align="center", a=seg(t, 1.6, 2.2) * q)
    text(ctx, "who runs it?", W / 2, 362, 50, INK, bold=True, align="center", a=seg(t, 2.4, 3.0) * q)
    text(ctx, "And who answers for it?", W / 2, 440, 38, RED, bold=True, align="center", a=seg(t, 3.6, 4.2) * q)
    # Picture A
    aA = seg(t, 6.6, 7.2)
    if aA:
        cx = 330
        rgb(INK, ctx, aA); rrect(ctx, cx - 190, 150, 380, 220, 12); ctx.fill()
        for r in range(6):
            for c in range(12):
                on = (math.sin(t * 6 + r * 1.3 + c * 0.7) > 0.2)
                col = [TEAL, AMBER, RED][(r * 5 + c * 3 + int(t * 2)) % 3] if on else (0.3, 0.32, 0.36)
                rgb(col, ctx, aA); ctx.arc(cx - 160 + c * 29, 180 + r * 32, 8, 0, 2 * math.pi); ctx.fill()
        person(ctx, cx, 470, 1.3, INK, aA)
        text(ctx, "A · The Switchboard", cx, 540, 24, INK, bold=True, align="center", a=aA)
        text(ctx, "one person, watching the lights", cx, 572, 17, MUTED, align="center", a=aA)
    aB = seg(t, 9.6, 10.2)
    if aB:
        cx = 950
        for j, px in enumerate((850, 950, 1050)):
            n = 12 + j * 3
            for i in range(n):
                rgb(PAPER, ctx, aB); ctx.rectangle(px - 40 + math.sin(i * 2.1 + j) * 4, 400 - i * 11, 80, 9); ctx.fill()
                rgb(INK, ctx, 0.4 * aB); ctx.set_line_width(1); ctx.rectangle(px - 40 + math.sin(i * 2.1 + j) * 4, 400 - i * 11, 80, 9); ctx.stroke()
            person(ctx, px, 480, 1.0, INK, aB)
            ph = (t * 1.8 + j * 0.33) % 1
            if ph < 0.25:
                ctx.save(); ctx.translate(px, 400 - n * 11 - 26); ctx.rotate(-0.2)
                rgb(RED, ctx, aB); ctx.set_line_width(3); rrect(ctx, -34, -14, 68, 28, 5); ctx.stroke()
                text(ctx, "OK", 0, 7, 18, RED, bold=True, align="center", a=aB); ctx.restore()
        text(ctx, "B · The Stressed Few", cx, 540, 24, INK, bold=True, align="center", a=aB)
        text(ctx, "stamping what they never shaped", cx, 572, 17, MUTED, align="center", a=aB)
    if aA: text(ctx, "THE MIRROR", W / 2, 110, 16, MUTED, bold=True, align="center", a=aA)

def s4(ctx, t, D):
    text(ctx, "OPERATIONS · SOME DAY", W / 2, 110, 16, MUTED, bold=True, align="center", a=seg(t, 0.2, 0.8))
    nodes = [("System A", 170), ("Platform", 470), ("Broker", 770), ("System B", 1070)]
    fail = seg(t, 1.6, 1.9)
    for i, (n, x) in enumerate(nodes):
        rgb(PAPER, ctx); rrect(ctx, x - 90, 190, 180, 70, 12); ctx.fill()
        rgb(INK, ctx); ctx.set_line_width(2.5); rrect(ctx, x - 90, 190, 180, 70, 12); ctx.stroke()
        text(ctx, n, x, 232, 20, INK, bold=True, align="center")
        if i < 3:
            red = i == 1 and fail > 0
            rgb(RED if red else TEAL, ctx); ctx.set_line_width(5)
            ctx.move_to(x + 92, 225); ctx.line_to(x + 208, 225); ctx.stroke()
            if red and int(t * 3) % 2 == 0:
                text(ctx, "×", x + 150, 214, 40, RED, bold=True, align="center")
    # dialogue
    def bubble(y, s, fill, fg, a, right=False):
        if a <= 0: return
        ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(22)
        w_ = ctx.text_extents(s)[4] + 56
        x = W - 140 - w_ if right else 140
        rgb(fill, ctx, a); rrect(ctx, x, y, w_, 60, 30); ctx.fill()
        text(ctx, s, x + 28, y + 38, 22, fg, bold=True, a=a)
    bubble(320, "AI: “This flow maps orders to invoices and retries three times.”", PAPER, INK, seg(t, 0.8 + 2.4, 0.8 + 2.8))
    bubble(400, "“But why was it built this way?”", INK, PAPER, seg(t, 0.8 + 4.0, 0.8 + 4.4), right=True)
    bubble(480, "…", PAPER, MUTED, seg(t, 0.8 + 5.2, 0.8 + 5.5) * (1 - seg(t, 0.8 + 6.0, 0.8 + 6.2)))
    text(ctx, "Nobody decided.", W / 2, 620, 44, RED, bold=True, align="center", a=seg(t, 0.8 + 6.3, 0.8 + 6.8))

def s5(ctx, t, D):
    # glimpse of the race team: four stations, all staffed
    g = seg(t, 0.6, 1.2) * (1 - seg(t, 5.0, 5.6))
    if g:
        names = ["Factory", "Strategy", "Race car", "Pit stop"]
        for i, n in enumerate(names):
            cx = 250 + i * 260
            rgb(PAPER, ctx, g); rrect(ctx, cx - 105, 180, 210, 190, 14); ctx.fill()
            text(ctx, n, cx, 214, 18, INK, bold=True, align="center", a=g)
            if i == 2: car(ctx, cx, 340, 0.48, RED, a=g, spin=t * 30)
            else:
                k = seg(t, 1.0 + i * 0.3, 1.4 + i * 0.3)
                person(ctx, cx, 345, 1.1, TEAL, g * k)
        text(ctx, "The question isn't how fast you go.", W / 2, 460, 34, INK, bold=True, align="center", a=seg(t, 0.8, 1.4) * g)
        text(ctx, "It's where control sits.", W / 2, 510, 34, RED, bold=True, align="center", a=seg(t, 2.4, 3.0) * g)
    text(ctx, "Control is designed in from the start,", W / 2, 320, 46, INK, bold=True, align="center", a=seg(t, 5.6, 6.2))
    text(ctx, "not reviewed in at the end.", W / 2, 390, 46, RED, bold=True, align="center", a=seg(t, 7.6, 8.2))
    text(ctx, "Where does control sit in your landscape?", W / 2, 480, 22, MUTED, align="center", a=seg(t, 9.5, 10.2))

SC = list(zip([s0, s1, s2, s3, s4, s5], D))

def render(i, out):
    fn, d = SC[i]
    tmp = out + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                          "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for n in range(int(round(d * FPS))):
        s = frame(fn, n / FPS, d); s.flush(); p.stdin.write(bytes(s.get_data()))
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, out)

if __name__ == "__main__":
    if sys.argv[1] == "still":
        i, t = int(sys.argv[2]), float(sys.argv[3]); frame(SC[i][0], t, SC[i][1]).write_to_png(sys.argv[4])
    else:
        json.dump(D, open("scene_durs.json", "w"))
        for i in range(len(SC)): render(i, f"a{i}.mp4")
