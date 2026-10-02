"""Draws mines1's three tiers as decided in the room pass of 2026-10-02, over the walls of the
current export. One PNG per tier into maps/."""
import sys
sys.path.insert(0, "utils/maptool")
from mapplan import parse
from PIL import Image, ImageDraw, ImageFont

ENTS = parse("maps/mines1.map")
WORLD = ENTS[0][1]
F = "C:/Windows/Fonts/"
font = ImageFont.truetype(F + "arial.ttf", 15)
fsmall = ImageFont.truetype(F + "arial.ttf", 12)
fbold = ImageFont.truetype(F + "arialbd.ttf", 15)
ftitle = ImageFont.truetype(F + "arialbd.ttf", 26)

STYLE = {  # fill, outline
    "keep":  ((236, 226, 200), (140, 120, 80)),
    "new":   ((198, 232, 190), (40, 120, 40)),
    "moved": ((190, 214, 240), (40, 90, 160)),
    "cut":   ((248, 214, 210), (190, 50, 40)),
    "open":  ((235, 235, 235), (120, 120, 120)),
}
LEGEND = [("keep", "stays, polished"), ("new", "new or reshaped"), ("moved", "moved here"),
          ("open", "kept, to revisit / open")]

# label, (x0, y0, x1, y1), status, note
FLOOR = [
    ("GARAGE", (-800, -1280, 1184, -656), "keep", "a gate per road in the fence"),
    ("STAIRWELL", (-1632, 288, -1376, 1024), "keep", "doors, lights, slopes (6)"),
    ("LAMP ROOM", (-1100, 1024, -700, 1280), "new", "tag board; hatch south; meal corner gone"),
    ("SUMP + PUMP", (-1576, -128, -1440, 128), "new", "Valve's pump (3)"),
    ("CAGE", (-1024, -128, -864, 128), "keep", "polish (10)"),
    ("BIN", (180, 480, 276, 560), "new", "(4)"),
    ("PROCESSING DOOR", (96, 1248, 160, 1280), "new", "locked (5)"),
    ("MEDICAL BAY", (384, 640, 1024, 1280), "moved", "in the old hall; charger, couches"),
    ("GUARD POST", (1184, 216, 1424, 464), "new", "air_guard at the counter"),
    ("AIR DOORS", (1184, -128, 1600, 160), "new", "inner: suit_on; outer once inner shut"),
    ("TRANSIT", (1600, -128, 2016, 160), "keep", "rock, matches shaft1"),
    ("HAULAGE", (1184, -576, 1880, -224), "new", "mesh gate; empty wagons (9)"),
    ("MAGAZINE", (-1184, -1184, -864, -868), "new", "St Barbara above the passage"),
    ("repair pit", (-720, -1250, -500, -860), "new", "wagon half over the pit"),
    ("charging", (-300, -1250, -60, -860), "new", "charger moved here"),
    ("drill bay (2)", (400, -1220, 900, -770), "new", "jumbo, air + water"),
    ("lift up", (928, -1280, 1056, -1152), "new", "to the bit shop"),
]
TIER1 = [
    ("STAIRWELL", (-1632, 288, -1376, 1024), "keep", ""),
    ("THE DRY (1)", (-1120, 864, 352, 1280), "moved", "lockers, empty suit holders, toilets, showers"),
    ("LAB", (384, 864, 1024, 1280), "new", "opened; the hoist here; container to hoist"),
    ("ELECTRICAL", (1376, 384, 1632, 640), "keep", "air main out"),
    ("BIT SHOP", (512, -1376, 1056, -864), "moved", "grinder, forge, steels, welding"),
    ("lift down", (928, -1280, 1056, -1152), "new", "to the garage"),
    ("OLD WAY", (-1088, -1344, -832, -864), "new", "dark, timbered; planks inside the gate"),
    ("FAN ROOM", (-1888, -256, -1376, 256), "open", "ventilation to revisit"),
    ("BRIDGE", (48, -640, 128, 640), "new", "truss legs, grating"),
]
TIER2 = [
    ("STAIRWELL", (-1632, 288, -1376, 1024), "keep", ""),
    ("CRIB ROOM", (-1040, 1056, -576, 1312), "moved", "tables, urn; the meal corner's miners"),
    ("BLOWER ROOM", (544, 1056, 1056, 1312), "new", "the hoist's pipe and blower"),
    ("CORE STORE", (-736, -1312, -416, -1056), "moved", "core trays, the seam"),
    ("SURVEY OFFICE", (-400, -1312, -80, -1056), "moved", "plan chest, theodolite"),
    ("SHIFT BOSS", (-64, -1312, 256, -1056), "moved", "foreman, white helmet"),
    ("WATER STATION", (-1888, -128, -1600, 128), "new", "rising main in; to tanks + surface"),
    ("tank", (-1504, 128, -1376, 256), "keep", "fire point"),
    ("tank", (-1520, -328, -1392, -200), "keep", ""),
    ("BRIDGE", (-1344, -352, 1056, -288), "keep", ""),
]

CUTZ = {"floor": 40, "tier1": 552, "tier2": 1064}
# The export's walls of rooms that are cut, left off the plans: a brush wholly inside one is not drawn.
MASK = {
    "floor": [(-1064, 984, -840, 1160)],                          # the meal corner
    "tier1": [(1344, -352, 1920, 352), (1100, -1260, 1300, -944)],   # the workshop, the toilet
    "tier2": [(-545, 1050, 545, 1350), (-132, 1020, 4, 1350), (-264, -1024, 8, -832),       # two north rooms, the cabin
              (1056, -1100, 1700, 1400)],                            # the east side
}


def tracks(d, P):
    tr = {}
    for k, bs in ENTS[1:]:
        if k.get("classname") == "path_track" and "origin" in k:
            tr[k.get("targetname")] = (k, [float(v) for v in k["origin"].split()])
    for name, (k, o) in tr.items():
        for t in (k.get("target"),):
            if t in tr:
                o2 = tr[t][1]
                d.line([P(o[0], o[1]), P(o2[0], o2[1])], fill=(110, 100, 90), width=3)


def plan(tier, rooms, extra, out, title):
    x0, x1, y0, y1 = -2000, 2120, -1460, 1560
    s = 0.42
    W, H = int((x1 - x0) * s) + 330, int((y1 - y0) * s) + 70
    im = Image.new("RGB", (W, H), (250, 249, 246))
    d = ImageDraw.Draw(im, "RGBA")
    oy = 60

    def P(x, y):
        return (int((x - x0) * s), int((y1 - y) * s) + oy)

    for g in range(-2048, 2304, 256):
        d.line([P(g, y0), P(g, y1)], fill=(232, 230, 225))
        d.text((P(g, y1)[0] + 2, oy - 14), str(g), font=fsmall, fill=(160, 155, 145))
    for g in range(-1280, 1792, 256):
        d.line([P(x0, g), P(x1, g)], fill=(232, 230, 225))
        d.text((2, P(x0, g)[1] + 1), str(g), font=fsmall, fill=(160, 155, 145))

    cut = CUTZ[tier]
    for b in WORLD:
        slab = (b[5] - b[2]) <= 32 and (b[3] - b[0]) > 64 and (b[4] - b[1]) > 64
        masked = any(m[0] <= b[0] and b[3] <= m[2] and m[1] <= b[1] and b[4] <= m[3] for m in MASK[tier])
        if b[2] <= cut < b[5] and not slab and not masked:
            d.rectangle([P(b[0], b[4]), P(b[3], b[1])], fill=(196, 192, 184), outline=(150, 145, 136))

    if tier == "floor":
        d.rectangle([P(188, 1484), P(252, 560)], outline=(90, 90, 90), width=2)
        d.text((P(262, 900)), "belt north, out to processing", font=fsmall, fill=(60, 60, 60))

    labels = []
    for label, (a, b, c, e), st, note in rooms:
        fill, line = STYLE[st]
        r = [P(a, e), P(c, b)]
        d.rectangle(r, fill=fill + (200,), outline=line, width=2)
        if st == "cut":
            for k in range(r[0][0] - (r[1][1] - r[0][1]), r[1][0], 10):
                d.line([(max(k, r[0][0]), r[0][1] + max(0, r[0][0] - k)),
                        (min(k + (r[1][1] - r[0][1]), r[1][0]), r[1][1] - max(0, k + (r[1][1] - r[0][1]) - r[1][0]))],
                       fill=line + (120,), width=1)
        labels.append((r, label, note))

    if tier == "floor":
        tracks(d, P)

    def tag(x, y, lines):
        w = max(d.textlength(t, font=f) for t, f in lines) + 8
        h = 4 + 16 * len(lines)
        d.rectangle([x - 4, y - 2, x - 4 + w, y - 2 + h], fill=(250, 249, 246, 215))
        for i, (t, f) in enumerate(lines):
            d.text((x, y + 16 * i), t, font=f, fill=(30, 30, 30) if f is fbold else (60, 60, 60))

    for r, label, note in labels:
        cx = (r[0][0] + r[1][0]) / 2
        cy = (r[0][1] + r[1][1]) / 2
        lines = [(label, fbold)] + [(n.strip(), fsmall) for n in note.split(";") if n.strip()]
        w = max(d.textlength(t, font=f) for t, f in lines) + 8
        h = 16 * len(lines)
        if r[1][0] - r[0][0] > w and r[1][1] - r[0][1] > h + 4:
            tag(cx - w / 2 + 4, cy - h / 2, lines)
        else:  # too small: label beside it
            tag(r[1][0] + 8, r[0][1], lines)

    for kind, pts, text, at in extra:
        if kind == "pipe":
            d.line([P(*p) for p in pts], fill=(40, 110, 200), width=5)
        elif kind == "air":
            pp = [P(*p) for p in pts]
            for i in range(len(pp) - 1):
                (ax, ay), (bx, by) = pp[i], pp[i + 1]
                n = max(1, int(((bx - ax) ** 2 + (by - ay) ** 2) ** .5 // 12))
                for j in range(0, n, 2):
                    d.line([(ax + (bx - ax) * j / n, ay + (by - ay) * j / n),
                            (ax + (bx - ax) * (j + 1) / n, ay + (by - ay) * (j + 1) / n)], fill=(220, 120, 30), width=4)
        elif kind == "dot":
            for p in pts:
                q = P(*p)
                d.rectangle([q[0] - 6, q[1] - 6, q[0] + 6, q[1] + 6], fill=(60, 60, 60), outline=(20, 20, 20))
        elif kind == "mark":
            for p in pts:
                q = P(*p)
                d.ellipse([q[0] - 7, q[1] - 7, q[0] + 7, q[1] + 7], fill=(200, 60, 40))
        elif kind == "edge":
            pp = [P(*p) for p in pts]
            (ax, ay), (bx, by) = pp
            n = max(1, int(abs(by - ay) // 10))
            for j in range(0, n, 2):
                d.line([(ax, ay + (by - ay) * j / n), (bx, ay + (by - ay) * (j + 1) / n)], fill=(150, 40, 30), width=4)
        elif kind == "note":
            pass
        if text:
            d.text(P(*at), text, font=font, fill=(25, 25, 25))

    d.text((12, 12), title, font=ftitle, fill=(25, 25, 25))
    lx = W - 310
    ly = oy + 10
    d.text((lx, ly), "Key", font=fbold, fill=(25, 25, 25))
    ly += 26
    for st, txt in LEGEND:
        fill, line = STYLE[st]
        d.rectangle([lx, ly, lx + 28, ly + 18], fill=fill, outline=line, width=2)
        d.text((lx + 38, ly + 1), txt, font=font, fill=(25, 25, 25))
        ly += 28
    d.rectangle([lx, ly, lx + 28, ly + 18], fill=(196, 192, 184), outline=(150, 145, 136))
    d.text((lx + 38, ly + 1), "walls in today's export", font=font, fill=(25, 25, 25))
    ly += 28
    for col, txt in (((40, 110, 200), "water: rising main"), ((220, 120, 30), "compressed air main"),
                     ((110, 100, 90), "track (floor)")):
        d.line([lx, ly + 9, lx + 28, ly + 9], fill=col, width=5)
        d.text((lx + 38, ly + 1), txt, font=font, fill=(25, 25, 25))
        ly += 28
    d.text((lx, ly + 8), "(n) = item n of Left to do", font=fsmall, fill=(80, 80, 80))
    d.text((lx, ly + 26), "Room pass of 2026-10-02,", font=fsmall, fill=(80, 80, 80))
    d.text((lx, ly + 42), "over the export of 2026-10-02 01:03", font=fsmall, fill=(80, 80, 80))
    d.text((lx, ly + 58), "Nothing here is built yet.", font=fsmall, fill=(80, 80, 80))
    im.save(out)
    print(out, im.size)


plan("floor", FLOOR, [
    ("pipe", [(-1560, 128), (-1620, 160), (-1620, 260)], "rising main up the west wall", (-1990, 300)),
    ("dot", [(-1300, 0), (-700, 400), (-1200, -450), (-400, 700), (300, 200), (700, -300)],
     "grates → sump", (-1290, -40)),
    ("air", [(1110, 560), (1110, -600), (1000, -700), (900, -770)], "air main from the electrical room", (700, -600)),
    ("mark", [(-176, -400)], "train control: where? (open)", (-150, -330)),
], "maps/mines1.plan_rooms_floor.png", "mines1 floor (z 0): the room pass, 2026-10-02")

plan("tier1", TIER1, [
    ("pipe", [(-1620, -100), (-1620, 260)], "rising main, up through the fan room", (-1990, 300)),
    ("air", [(1376, 512), (1250, 512), (1250, -800)], "air main down to the garage", (1270, -760)),
    ("mark", [(-1300, 0)], "smokers", (-1290, 30)),
    ("note", [], "ledge: yellow pipe rail, grating, lamps every 256, signs", (-1100, -760)),
], "maps/mines1.plan_rooms_tier1.png", "mines1 tier 1 (z 512): the room pass, 2026-10-02")

plan("tier2", TIER2, [
    ("pipe", [(-1620, 260), (-1620, 128), (-1700, 0)], "rising main in", (-1990, 300)),
    ("pipe", [(-1600, 0), (-1450, 180)], "", (0, 0)),
    ("pipe", [(-1600, -40), (-1460, -230)], "", (0, 0)),
    ("note", [], "fire main along the rim", (-1500, -500)),
    ("edge", [(1056, 1024), (1056, -1024)], "tier 2 ends here: the ceiling comes down over the east side", (1076, 40)),
], "maps/mines1.plan_rooms_tier2.png", "mines1 tier 2 (z 1024): the room pass, 2026-10-02")






