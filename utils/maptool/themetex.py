"""The mine's texture theme: derives the placeholder textures onto the palette and checks the rule.

    python themetex.py derive          write every slot in SLOTS to the generated folder
    python themetex.py rename          copy each texture in RENAMES to its prefixed name
    python themetex.py rename --drop   ... and delete the old file (once no map uses the old name)
    python themetex.py check           brightness and mean colour of every theme texture, flagged
                                       if outside its band
    python themetex.py maps FILE...    rewrite the old names to the new in .map and .jmf files

docs/TEXTURE_THEME.md is the theme: the palette, the band, the slots. This script writes only into
E:\\CustomAssets\\textures\\wad\\generated\\, the one folder of the hand-made tier an agent may write;
wadpack.py packs it into topmod.wad.

A placeholder is a valve texture recoloured: its brightness pattern kept (times `contrast` about the
mean), its colour pulled to the slot's hue, a little of the source's own colour kept (`keep`) so it
does not go flat, then scaled so its mean brightness is the slot's target. Brightness is the mean of
0.3 R + 0.59 G + 0.11 B over the full-size mip.
"""

import os
import re
import struct
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wadpack  # noqa: E402

VALVE = r"D:\GameLibrary\steam\steamapps\common\Half-Life\valve\halflife.wad"
OUT = r"E:\CustomAssets\textures\wad\generated"

BASE = (28, 55)            # the base band; the rule of 2026-12-02
EXCEPTIONS = {"mn_railhead", "{mn_mesh"}

# name: (source in halflife.wad, hue (R, G, B), target brightness, contrast, keep)
SLOTS = {
    "-0mn_floor":     ("-0OUT_GRVL1", (61, 45, 41), 50, 0.8, 0.15),
    "-1mn_floor":     ("-1OUT_GRVL1", (61, 45, 41), 50, 0.8, 0.15),
    "-2mn_floor":     ("-2OUT_GRVL1", (61, 45, 41), 50, 0.8, 0.15),
    "-0mn_ground":    ("-0TNNL_RCK1", (57, 42, 38), 46, 1.0, 0.3),
    "-1mn_ground":    ("-1TNNL_RCK1", (57, 42, 38), 46, 1.0, 0.3),
    "-2mn_ground":    ("-2TNNL_RCK1", (57, 42, 38), 46, 1.0, 0.3),
    "mn_ballast":     ("OUT_GRAVEL", (46, 40, 35), 40, 1.1, 0.1),
    "mn_ballast_old": ("OUT_GRAVEL", (58, 44, 36), 45, 0.9, 0.1),
    "mn_sleeper":     ("TRRM_WOOD", (38, 28, 21), 32, 1.0, 0.0),
    "mn_sleeper_old": ("TRRM_WOOD", (54, 46, 40), 45, 1.3, 0.0),
    "mn_railhead":    ("STEEL", (112, 107, 101), 105, 0.5, 0.0),
    "mn_railhd_old":  ("C2A3RUSTDOOR1", (64, 45, 34), 50, 0.8, 0.2),
    "mn_railside":    ("C2A3RUSTDOOR1", (58, 40, 30), 45, 0.9, 0.2),
    "mn_railsd_old":  ("C2A3RUSTDOOR1", (72, 45, 28), 50, 1.1, 0.3),
    "mn_timber":      ("OUT_WD", (62, 48, 37), 50, 1.0, 0.1),
    # Was 63 and a touch cold (2026-11-22); warmed into the band on 2026-12-02, still a step over the
    # sets' 38 so the joints read.
    "mn_clamp":       ("STEEL", (56, 51, 46), 52, 1.0, 0.0),
}

# Textures already in the theme, renamed to their family's prefix (2026-12-02).
RENAMES = {
    "steelset": "mn_steel", "steelclamp": "mn_clamp", "faultrock": "mn_fault", "{minemesh": "{mn_mesh",
    "{truss_dark": "{mn_truss_dk", "{truss_black": "{mn_truss_bk", "{truss_blackest": "{mn_truss_xbk",
}
for _c in ("blu", "drd", "grn", "lbl", "pur"):
    for _f in "abc":
        for _n in "012":
            RENAMES["+%s%s_comp9%s" % (_n, _c, _f)] = "+%slb_%s_cmp9%s" % (_n, _c, _f)
    for _f in "de":
        RENAMES["%s_comp9%s" % (_c, _f)] = "lb_%s_cmp9%s" % (_c, _f)

BANDS = {name: (t - 6, t + 6) for name, (_s, _h, t, _c, _k) in SLOTS.items()}


def brightness(im):
    px = list(im.convert("RGB").get_flattened_data())
    n = float(len(px))
    r = sum(p[0] for p in px) / n
    g = sum(p[1] for p in px) / n
    b = sum(p[2] for p in px) / n
    return 0.3 * r + 0.59 * g + 0.11 * b, (int(r), int(g), int(b))


def valve(name):
    for lname, w, h, offs, _d, _p, lump in wadpack.read(VALVE):
        if lname.lower() == name.lower():
            palpos = offs[3] + (w // 8) * (h // 8)
            im = Image.frombytes("P", (w, h), lump[offs[0]:offs[0] + w * h])
            im.putpalette(list(lump[palpos + 2:palpos + 2 + 768]))
            return im.convert("RGB")
    sys.exit("themetex: %s is not in %s" % (name, VALVE))


def recolour(src, hue, target, contrast, keep):
    px = list(src.get_flattened_data())
    lum = [0.3 * r + 0.59 * g + 0.11 * b for r, g, b in px]
    mean = sum(lum) / len(lum) or 1.0
    hl = 0.3 * hue[0] + 0.59 * hue[1] + 0.11 * hue[2]
    out = []
    for (r, g, b), l in zip(px, lum):
        d = max(0.0, 1.0 + (l / mean - 1.0) * contrast)
        tint = [c / hl * d for c in hue]
        own = [c / mean for c in (r, g, b)]
        out.append([(1 - keep) * t + keep * o for t, o in zip(tint, own)])
    # Scale to the target, twice, since clipping at 255 pulls the mean down.
    scale = float(target)
    for _ in range(3):
        img = [tuple(max(0, min(255, int(round(c * scale)))) for c in p) for p in out]
        got = sum(0.3 * p[0] + 0.59 * p[1] + 0.11 * p[2] for p in img) / len(img)
        scale *= target / (got or 1.0)
    im = Image.new("RGB", src.size)
    im.putdata(img)
    return im


def derive():
    os.makedirs(OUT, exist_ok=True)
    for name, (source, hue, target, contrast, keep) in SLOTS.items():
        im = recolour(valve(source), hue, target, contrast, keep)
        im.save(os.path.join(OUT, name + ".png"))
        b, rgb = brightness(im)
        print("  %-16s from %-14s %4dx%-4d brightness %3.0f  %s" % (name, source, im.size[0], im.size[1], b, rgb))


def rename(drop):
    for old, new in RENAMES.items():
        src, dst = os.path.join(OUT, old + ".png"), os.path.join(OUT, new + ".png")
        if not os.path.exists(src):
            if os.path.exists(dst):
                continue
            sys.exit("themetex: neither %s nor %s in %s" % (old, new, OUT))
        if len(new) > 15:
            sys.exit("themetex: %s is over 15 characters" % new)
        if not os.path.exists(dst):       # never over a new name already there: it may be re-derived
            Image.open(src).save(dst)
        if drop:
            os.remove(src)
        print("  %-16s -> %s%s" % (old, new, " (old removed)" if drop else ""))


def check():
    bad = 0
    for f in sorted(os.listdir(OUT)):
        name = os.path.splitext(f)[0]
        if "mn_" not in name or not f.endswith(".png"):
            continue
        im = Image.open(os.path.join(OUT, f)).convert("RGBA")
        if name.startswith("{"):
            im = Image.new("RGB", im.size)  # masked: judged by eye, not by a mean over its holes
            print("  %-16s masked, not measured" % name)
            continue
        b, rgb = brightness(im)
        lo, hi = BANDS.get(name, BASE)
        flag = ""
        if name in EXCEPTIONS:
            flag = "exception"
        elif not lo <= b <= hi or not BASE[0] <= b <= BASE[1]:
            flag, bad = "OUT OF BAND %d..%d" % (max(lo, BASE[0]), min(hi, BASE[1])), bad + 1
        cold = rgb[2] > rgb[0] + 3      # bluer than red: neutral grey passes
        if cold and name not in EXCEPTIONS:
            flag, bad = (flag + " COLD").strip(), bad + 1
        print("  %-16s brightness %3.0f  %-15s %s" % (name, b, rgb, flag))
    print("%d flagged" % bad)
    return bad


def rewrite_jmf(p):
    """J.A.C.K.'s .jmf keeps each face's texture in a fixed field of 64 bytes, the name then zeros: a
    new name of 15 characters or fewer is written over the old in place, the rest zeroed."""
    data = bytearray(open(p, "rb").read())
    n = 0
    for old, new in sorted(RENAMES.items(), key=lambda kv: -len(kv[0])):
        pat = re.compile(rb"(?<=\x00)" + re.escape(old.encode()) + rb"\x00", re.I)
        for m in list(pat.finditer(bytes(data))):
            start = m.start()
            if any(data[start + len(old):start + 64]) or len(new) >= 64:
                continue                      # not a zero-padded 64-byte field: leave it alone
            data[start:start + 64] = new.encode().ljust(64, b"\0")
            n += 1
    if n:
        open(p, "wb").write(bytes(data))
    print("  %s: %d faces renamed" % (p, n))


def rewrite_maps(paths):
    jmfs = [p for p in paths if p.lower().endswith(".jmf")]
    for p in jmfs:
        rewrite_jmf(p)
    paths = [p for p in paths if p not in jmfs]
    pat = re.compile(r"(?<![\w{+\-])(%s)(?=\s)" % "|".join(re.escape(o) for o in
                     sorted(RENAMES, key=len, reverse=True)), re.I)
    lower = {o.lower(): n for o, n in RENAMES.items()}
    for p in paths:
        text = open(p, encoding="latin1").read()
        n = [0]

        def sub(m):
            n[0] += 1
            return lower[m.group(1).lower()]
        new = pat.sub(sub, text)
        if n[0]:
            open(p, "w", encoding="latin1", newline="").write(new)
        print("  %s: %d faces renamed" % (p, n[0]))


def main(argv):
    if not argv or argv[0] not in ("derive", "rename", "check", "maps"):
        sys.exit(__doc__.split("\n\n")[1])
    if argv[0] == "derive":
        derive()
    elif argv[0] == "rename":
        rename("--drop" in argv)
    elif argv[0] == "check":
        sys.exit(1 if check() else 0)
    else:
        rewrite_maps(argv[1:])


if __name__ == "__main__":
    main(sys.argv[1:])
