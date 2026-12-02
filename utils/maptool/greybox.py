"""Generates a greybox .map from a room spec, and draws its plan before any .map exists.

    python greybox.py SPEC.rooms.txt [OUT.map] [--plan OUT.png] [--cuts Z[,Z...]] [--band LO,HI]

The layout is a document (docs/MAP_WORKFLOW.md, "The loop for a new map"). Every interior volume
is air; the rock is every room's 32-thick shell less all the air, so two volumes that touch are
open to each other and nothing else seals the map. A doorway is a small room that touches two
big ones. Everything is axis-aligned boxes. With --plan and no OUT.map only the plan is drawn;
the .map is written once the plan is agreed. Once J.A.C.K. has saved the .map the spec is the
record of the intent and this script is not re-run on it.

**Solid brushes never share volume** (the rule of 2026-11-21; sharing a face is fine). The rock
is built so by construction: each shell's slabs are laid without overlapping one another, each
slab is cut by every room's air and by the rock already laid, and neighbours are merged back
into long runs, about six brushes a room (the slab construction before it overlapped every
shared wall and made about thirteen). Then every solid brush -- rock, `solid`, `stairs`, `sets`,
and brush entities except triggers, ladders, illusionaries and water -- is checked pairwise; any
overlap is an ERROR and the .map is not written. WARNINGs, which do not stop it: rooms not
reachable from the room holding info_player_start through openings the player fits (32 wide,
36 tall crouched; a hole in a floor 32 x 32), a touch between rooms too small to pass, and boxes
off the 16 grid.

The spec, one item per line, `#` comments, key=value options after the numbers (quote a value
with spaces: prompt_title="Arena door"). Coordinates are map units, x east, y north, z up, and
absolute -- or `@ROOM dx dy dz`, offsets from that room's minimum corner, for anything placed
inside a room. The header:

    map NAME                      the map's name (worldspawn message unless `message` is given)
    message TEXT
    wad A;B;C                     WAD paths for worldspawn; default valve's four
    wall TEX / floor TEX / ceil TEX   the default textures of every wall, floor and ceiling face
    brief TEXT                    the map's purpose; continuation lines start with whitespace
    entrance TEXT / exit TEXT
    gate NAME hard                every gate gets a line, per the roadmap's rule
    gate NAME soft: intended X, alternative Y

The geometry and the entities:

    room NAME x0 y0 z0 x1 y1 z1 [tex=T]        an interior volume; tex= is one texture all round (a duct)
         [profile=arch [along=x|y] [round=128] [rough=16] [facets=4] [spring=0.6 of the height]]
                                               a drift's blasted section, lined inside the box as one
                                               func_detail: an arch of `facets` wedges from `spring` up,
                                               and per `round` a wall inset each side and a roof drop of
                                               0..`rough` in 8s, so the drift steps round to round. A side
                                               road's mouth is kept clear; the ends stay open in the arch
    ramp x0 y0 z0 x1 y1 z1 dir=+x [tex=T]      a sloped floor, one wedge from z0 rising to z1 along dir
    solid x0 y0 z0 x1 y1 z1 [tex=T]            a world brush inside a room, never subtracted:
                                               a ledge, a pillar, a wall of cover, a crate that must not break
    stairs x0 y0 z0 x1 y1 z1 dir=+x [tread=32] [rise=16] [tex=T]
                                               stepped solids climbing along dir (+x -x +y -y), the first
                                               tread `rise` above z0, the last reaching z1
    sets x0 y0 z0 x1 y1 z1 along=x [every=128] [post=16] [tex=T]
                                               support sets down a drift: two posts and a cap beam, `post`
                                               thick, one set every `every` units along the axis, the first
                                               half a step in. The box is the drift's interior
    brushent CLASS x0 y0 z0 x1 y1 z1 tex=T [key=value ...]
                                               any brush entity: func_door, func_button, func_breakable,
                                               func_deposit, func_station, trigger_once, trigger_autosave
    door x0 y0 z0 x1 y1 z1 [tex=T] [key=value ...]
                                               a func_door with the generators' defaults: rises (angles
                                               "0 -1 0"), speed 100, lip 8, movesnd 2, stopsnd 1, wait 4,
                                               or wait -1 when a targetname is given. A wait -1 door
                                               opens once and never answers again unless spawnflags has
                                               32 (Toggle): a lift, a cage, anything that must come back
                                               on the next trigger, needs it (mines1's lifts, 2026-09-22)
    point CLASS x y z [key=value ...]          any point entity
    pickup CLASS x y z [key=value ...]         a point entity, and counted as a pickup in the summary
    encounter CLASS x y z [key=value ...]      a point entity, and counted as an encounter
    light x y z [R G B BRIGHT] [style=N]       default 255 255 255 200
    node x y z                                 an info_node; monsters need them

Wall thickness is 32. Textures are names in the WADs listed; CSG stops on one it cannot find.
"""

import io
import os
import shlex
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mapplan  # noqa: E402

T = 32  # wall thickness

DEFAULT_WADS = ";".join(
    "/apps/steam/steamapps/common/Half-Life/valve/" + w
    for w in ("halflife.wad", "liquids.wad", "xeno.wad", "decals.wad")
)
DEFAULT_TEX = {"wall": "-0CRETE4_WALL01", "floor": "LAB1_FLOOR1", "ceil": "LAB1_FLOOR3"}
DOOR_DEFAULTS = [("angles", "0 -1 0"), ("speed", "100"), ("lip", "8"), ("movesnd", "2"), ("stopsnd", "1")]
# A func_detail is detail only with zhlt_detaillevel 1: without it VHLT compiles the brushes as world,
# and they cut the leaves VIS works on (VIS at 252 s on a five-room strip, 2026-11-23). These are the
# keys J.A.C.K. writes for a new func_detail.
DETAIL = [("classname", "func_detail"), ("zhlt_detaillevel", "1"), ("zhlt_clipnodedetaillevel", "1"),
          ("zhlt_chopdown", "0"), ("zhlt_chopup", "0"), ("zhlt_coplanarpriority", "0")]
HEADER_TEXT = ("map", "message", "wad", "wall", "floor", "ceil", "brief", "entrance", "exit", "gate")


class Box:
    __slots__ = ("x0", "y0", "z0", "x1", "y1", "z1", "tex", "src")

    def __init__(self, x0, y0, z0, x1, y1, z1, tex=None, src=None):
        self.x0, self.y0, self.z0 = x0, y0, z0
        self.x1, self.y1, self.z1 = x1, y1, z1
        self.tex = tex  # None = wall/floor/ceiling by face, str = one texture all round
        self.src = src  # what made it, for messages: "line 12", "rock of room HALL"

    def c(self):
        return [self.x0, self.y0, self.z0, self.x1, self.y1, self.z1]

    def __str__(self):
        return "(%d %d %d)-(%d %d %d)" % tuple(self.c())

    def intersects(self, o):
        return (self.x0 < o.x1 and o.x0 < self.x1 and
                self.y0 < o.y1 and o.y0 < self.y1 and
                self.z0 < o.z1 and o.z0 < self.z1)

    def minus(self, o):
        """Axis-aligned subtraction: the parts of self not inside o, as up to six boxes."""
        if not self.intersects(o):
            return [self]
        out = []
        ix0, ix1 = max(self.x0, o.x0), min(self.x1, o.x1)
        iy0, iy1 = max(self.y0, o.y0), min(self.y1, o.y1)
        iz0, iz1 = max(self.z0, o.z0), min(self.z1, o.z1)
        if self.x0 < ix0:
            out.append(Box(self.x0, self.y0, self.z0, ix0, self.y1, self.z1, self.tex, self.src))
        if ix1 < self.x1:
            out.append(Box(ix1, self.y0, self.z0, self.x1, self.y1, self.z1, self.tex, self.src))
        if self.y0 < iy0:
            out.append(Box(ix0, self.y0, self.z0, ix1, iy0, self.z1, self.tex, self.src))
        if iy1 < self.y1:
            out.append(Box(ix0, iy1, self.z0, ix1, self.y1, self.z1, self.tex, self.src))
        if self.z0 < iz0:
            out.append(Box(ix0, iy0, self.z0, ix1, iy1, iz0, self.tex, self.src))
        if iz1 < self.z1:
            out.append(Box(ix0, iy0, iz1, ix1, iy1, self.z1, self.tex, self.src))
        return out


def _pt(axis, s, u, z):
    """A point from a prism's coordinates: s along its axis (0 = x, 1 = y), u the other horizontal."""
    return (s, u, z) if axis == 0 else (u, s, z)


class Prism:
    """A convex polygon in the plane across a horizontal axis, extruded along it from s0 to s1: an
    arch wedge, a ramp. The polygon is (u, z) pairs, u being the other horizontal coordinate."""

    def __init__(self, axis, s0, s1, poly, tex=None, src=None):
        area = sum(poly[i][0] * poly[(i + 1) % len(poly)][1] - poly[(i + 1) % len(poly)][0] * poly[i][1]
                   for i in range(len(poly))) / 2.0
        self.poly = list(poly) if area > 0 else list(reversed(poly))   # counter-clockwise in (u, z)
        self.area = abs(area)
        self.axis, self.s0, self.s1, self.tex, self.src = axis, s0, s1, tex, src
        us, zs = [p[0] for p in poly], [p[1] for p in poly]
        lo, hi = _pt(axis, s0, min(us), min(zs)), _pt(axis, s1, max(us), max(zs))
        self.x0, self.y0, self.z0 = lo
        self.x1, self.y1, self.z1 = hi

    def c(self):
        return [self.x0, self.y0, self.z0, self.x1, self.y1, self.z1]

    def __str__(self):
        return "prism(%d %d %d)-(%d %d %d)" % tuple(self.c())

    def faces(self):
        """(three points, outward normal) per face."""
        a, n = self.axis, len(self.poly)
        ax = (1, 0, 0) if a == 0 else (0, 1, 0)
        u0, z0 = self.poly[0]
        u1, z1 = self.poly[1]
        u2, z2 = self.poly[2]
        out = [((_pt(a, self.s0, u0, z0), _pt(a, self.s0, u1, z1), _pt(a, self.s0, u2, z2)),
                tuple(-v for v in ax)),
               ((_pt(a, self.s1, u0, z0), _pt(a, self.s1, u1, z1), _pt(a, self.s1, u2, z2)), ax)]
        for i in range(n):
            (pu, pz), (qu, qz) = self.poly[i], self.poly[(i + 1) % n]
            nu, nz = qz - pz, -(qu - pu)          # outward for a counter-clockwise polygon
            out.append(((_pt(a, self.s0, pu, pz), _pt(a, self.s0, qu, qz), _pt(a, self.s1, pu, pz)),
                        _pt(a, 0, nu, nz)))
        return out


class Hull:
    """A convex brush given by its faces, each (three integer points, outward normal): what is left
    of a prism once other planes cut it, as a vault's corner piece is. Vertices are worked out from
    the planes; a plane that touches no corner is dropped."""

    def __init__(self, faces, tex=None, src=None):
        planes = []
        for pts, n in faces:
            p1, p2, p3 = pts
            m = _cross(_sub(p3, p1), _sub(p2, p1))
            if _dot(m, n) < 0:
                m = tuple(-v for v in m)
            length = _dot(m, m) ** 0.5
            if length < 1e-9:
                continue
            unit = tuple(v / length for v in m)
            planes.append((pts, unit, _dot(unit, p1)))
        verts = []
        for i in range(len(planes)):
            for j in range(i + 1, len(planes)):
                for k in range(j + 1, len(planes)):
                    v = _solve3(planes[i][1], planes[i][2], planes[j][1], planes[j][2],
                                planes[k][1], planes[k][2])
                    if v is None or any(_dot(n, v) > d + 1e-4 for _p, n, d in planes):
                        continue
                    if all(sum((a - b) ** 2 for a, b in zip(v, w)) > 1e-6 for w in verts):
                        verts.append(v)
        self.verts = verts
        self.planes = [(p, n, d) for p, n, d in planes
                       if sum(1 for v in verts if abs(_dot(n, v) - d) < 1e-3) >= 3]
        # Keep one plane per orientation: two sources can give the same plane.
        seen, uniq = [], []
        for p, n, d in self.planes:
            if any(_dot(n, m) > 1 - 1e-9 and abs(d - e) < 1e-3 for m, e in seen):
                continue
            seen.append((n, d))
            uniq.append((p, n, d))
        self.planes = uniq
        self.tex, self.src = tex, src
        if verts:
            self.x0, self.y0, self.z0 = (min(v[i] for v in verts) for i in range(3))
            self.x1, self.y1, self.z1 = (max(v[i] for v in verts) for i in range(3))

    def solid(self):
        if len(self.verts) < 4 or len(self.planes) < 4:
            return False
        return min(self.x1 - self.x0, self.y1 - self.y0, self.z1 - self.z0) >= 1

    def c(self):
        return [self.x0, self.y0, self.z0, self.x1, self.y1, self.z1]

    def __str__(self):
        return "hull(%d %d %d)-(%d %d %d)" % tuple(self.c())

    def faces(self):
        return [(p, n) for p, n, _d in self.planes]


class Tet:
    """A tetrahedron of a bore's rock skin: the first three points are the face the player sees, the
    fourth the apex behind it in the rock. Every face is a triangle, so J.A.C.K.'s vertex tool can move
    any corner without bending a face. The three faces behind are NULL: the compiler drops them."""

    def __init__(self, pts, src=None, back="NULL"):
        self.verts = [tuple(p) for p in pts]
        self.tex, self.src, self.back = None, src, back
        self.x0, self.y0, self.z0 = (min(v[i] for v in self.verts) for i in range(3))
        self.x1, self.y1, self.z1 = (max(v[i] for v in self.verts) for i in range(3))
        self.face_tex = [None, back, back, back]

    def volume6(self):
        a, b, c, d = self.verts
        return abs(_dot(_cross(_sub(b, a), _sub(c, a)), _sub(d, a)))

    def c(self):
        return [self.x0, self.y0, self.z0, self.x1, self.y1, self.z1]

    def __str__(self):
        return "tet(%d %d %d)-(%d %d %d)" % tuple(self.c())

    def faces(self):
        out = []
        for tri in ((0, 1, 2), (0, 1, 3), (1, 2, 3), (0, 2, 3)):
            p1, p2, p3 = (self.verts[i] for i in tri)
            other = self.verts[6 - sum(tri)]
            n = _cross(_sub(p2, p1), _sub(p3, p1))
            if _dot(n, _sub(other, p1)) > 0:
                n = tuple(-v for v in n)
            out.append(((p1, p2, p3), n))
        return out


def _solve3(n1, d1, n2, d2, n3, d3):
    det = _dot(n1, _cross(n2, n3))
    if abs(det) < 1e-9:
        return None
    a = tuple(d1 * v for v in _cross(n2, n3))
    b = tuple(d2 * v for v in _cross(n3, n1))
    c = tuple(d3 * v for v in _cross(n1, n2))
    return tuple((a[i] + b[i] + c[i]) / det for i in range(3))


def _sub(p, q):
    return (p[0] - q[0], p[1] - q[1], p[2] - q[2])


def _cross(p, q):
    return (p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2], p[0] * q[1] - p[1] * q[0])


def _dot(p, q):
    return p[0] * q[0] + p[1] * q[1] + p[2] * q[2]


def _hull(b):
    """(vertices, face normals, edge directions) of a Box or a Prism, for the separating-axis test."""
    if isinstance(b, Tet):
        v = b.verts
        return v, [n for _p, n in b.faces()], [_sub(v[i], v[j]) for i in range(4) for j in range(i + 1, 4)]
    if isinstance(b, Hull):
        normals = [n for _p, n in b.faces()]
        edges = [_cross(p, q) for i, p in enumerate(normals) for q in normals[i + 1:]]
        return b.verts, normals, edges
    if isinstance(b, Prism):
        a = b.axis
        verts = [_pt(a, s, u, z) for s in (b.s0, b.s1) for u, z in b.poly]
        normals = [n for _p, n in b.faces()]
        n = len(b.poly)
        edges = [_pt(a, 1, 0, 0)] + [_pt(a, 0, b.poly[(i + 1) % n][0] - b.poly[i][0],
                                         b.poly[(i + 1) % n][1] - b.poly[i][1]) for i in range(n)]
        return verts, normals, edges
    verts = [(x, y, z) for x in (b.x0, b.x1) for y in (b.y0, b.y1) for z in (b.z0, b.z1)]
    axes = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    return verts, axes, axes


def _bbox_overlap(a, b):
    return (a.x0 < b.x1 and b.x0 < a.x1 and a.y0 < b.y1 and b.y0 < a.y1 and a.z0 < b.z1 and b.z0 < a.z1)


def solid_overlap(a, b):
    """True if two convex brushes share volume; touching is not overlapping."""
    if not _bbox_overlap(a, b):
        return False
    if isinstance(a, Box) and isinstance(b, Box):
        return True
    va, na, ea = _hull(a)
    vb, nb, eb = _hull(b)
    axes = list(na) + list(nb) + [_cross(p, q) for p in ea for q in eb]
    for ax in axes:
        if abs(ax[0]) + abs(ax[1]) + abs(ax[2]) < 1e-9:
            continue
        pa = [_dot(v, ax) for v in va]
        pb = [_dot(v, ax) for v in vb]
        scale = 1e-6 * (abs(ax[0]) + abs(ax[1]) + abs(ax[2]))
        if max(pa) <= min(pb) + scale or max(pb) <= min(pa) + scale:
            return False
    return True


def face(p1, p2, p3, tex, u, v):
    return "( %d %d %d ) ( %d %d %d ) ( %d %d %d ) %s [ %d %d %d 0 ] [ %d %d %d 0 ] 0 1 1" % (
        *p1, *p2, *p3, tex, *u, *v)


def prism_brush(b, tex):
    lines = []
    per_face = getattr(b, "face_tex", None)
    for i, ((p1, p2, p3), n) in enumerate(b.faces()):
        # Valve 220 reads a face's normal as (p3 - p1) x (p2 - p1); turn the points to make it outward.
        if _dot(_cross(_sub(p3, p1), _sub(p2, p1)), n) < 0:
            p2, p3 = p3, p2
        length = (n[0] ** 2 + n[1] ** 2 + n[2] ** 2) ** 0.5
        nz = n[2] / length
        if per_face and per_face[i]:
            t = per_face[i]
        elif b.tex:
            t = b.tex
        else:
            t = tex["floor"] if nz > 0.7 else tex["ceil"] if nz < -0.3 else tex["wall"]
        if abs(n[2]) >= max(abs(n[0]), abs(n[1])):
            uv = ((1, 0, 0), (0, -1, 0))
        elif abs(n[0]) >= abs(n[1]):
            uv = ((0, 1, 0), (0, 0, -1))
        else:
            uv = ((1, 0, 0), (0, 0, -1))
        lines.append(face(p1, p2, p3, t, *uv))
    return "{\n" + "\n".join(lines) + "\n}\n"


def brush(b, tex):
    if isinstance(b, (Prism, Hull, Tet)):
        return prism_brush(b, tex)
    x0, y0, z0, x1, y1, z1 = b.x0, b.y0, b.z0, b.x1, b.y1, b.z1
    if b.tex:
        wall = floor = ceil = b.tex
    else:
        wall, floor, ceil = tex["wall"], tex["floor"], tex["ceil"]
    X = ((0, 1, 0), (0, 0, -1))
    Y = ((1, 0, 0), (0, 0, -1))
    Z = ((1, 0, 0), (0, -1, 0))
    faces = [
        face((x0, y0, z1), (x0, y0, z0), (x0, y1, z1), wall, *X),   # -x
        face((x1, y1, z1), (x1, y1, z0), (x1, y0, z1), wall, *X),   # +x
        face((x0, y1, z1), (x0, y1, z0), (x1, y1, z1), wall, *Y),   # +y
        face((x1, y0, z1), (x1, y0, z0), (x0, y0, z1), wall, *Y),   # -y
        face((x1, y0, z1), (x0, y0, z1), (x1, y1, z1), floor, *Z),  # +z (top of a solid: a floor)
        face((x0, y1, z0), (x0, y0, z0), (x1, y1, z0), ceil, *Z),   # -z (underside: a ceiling)
    ]
    return "{\n" + "\n".join(faces) + "\n}\n"


def entity(keys, brushes, tex):
    s = "{\n"
    for k, v in keys:
        s += '"%s" "%s"\n' % (k, v)
    for b in brushes:
        s += brush(b, tex)
    return s + "}\n"


def shell(v, name):
    """A room's six slabs, cut so they share no volume: the floor and ceiling take the corners,
    the west and east walls run the full depth, the south and north walls fit between them."""
    t, s = v.tex, "rock of room " + name
    return [
        Box(v.x0 - T, v.y0 - T, v.z0 - T, v.x1 + T, v.y1 + T, v.z0, t, s),   # floor
        Box(v.x0 - T, v.y0 - T, v.z1, v.x1 + T, v.y1 + T, v.z1 + T, t, s),   # ceiling
        Box(v.x0 - T, v.y0 - T, v.z0, v.x0, v.y1 + T, v.z1, t, s),           # west
        Box(v.x1, v.y0 - T, v.z0, v.x1 + T, v.y1 + T, v.z1, t, s),           # east
        Box(v.x0, v.y0 - T, v.z0, v.x1, v.y0, v.z1, t, s),                   # south
        Box(v.x0, v.y1, v.z0, v.x1, v.y1 + T, v.z1, t, s),                   # north
    ]


def rock(rooms):
    """The world's solid: every room's shell, less every room's air and less the rock already
    laid, so no two pieces share volume; then neighbours merged back into long runs."""
    out = []
    for name, v in rooms.items():
        for slab in shell(v, name):
            pieces = [slab]
            for cut in list(rooms.values()) + out:
                pieces = [p for piece in pieces for p in piece.minus(cut)]
                if not pieces:
                    break
            out.extend(pieces)
    return merge(out)


def merge(boxes):
    """Joins boxes of one texture that meet face to face over the whole face, until none do."""
    while True:
        n = len(boxes)
        for a in range(3):
            boxes = _merge_axis(boxes, a)
        if len(boxes) == n:
            return boxes


def _merge_axis(boxes, a):
    others = [i for i in range(6) if i % 3 != a]
    by_low = {}
    for b in boxes:
        c = b.c()
        by_low[(b.tex, tuple(c[i] for i in others), c[a])] = b
    dead, out = set(), []
    for b in sorted(boxes, key=lambda b: b.c()[a]):
        if id(b) in dead:
            continue
        c = b.c()
        face = tuple(c[i] for i in others)
        while True:
            n = by_low.get((b.tex, face, c[a + 3]))
            if n is None or n is b or id(n) in dead:
                break
            dead.add(id(n))
            c[a + 3] = n.c()[a + 3]
        out.append(Box(*c, tex=b.tex, src=b.src))
    return out


# Brush entities a player walks through: they may share volume with anything.
NONSOLID = ("trigger_", "func_ladder", "func_illusionary", "func_water", "func_friction")


def overlaps(boxes):
    """Every pair of boxes sharing volume. Sharing a face is fine."""
    bad, active = [], []
    for b in sorted(boxes, key=lambda b: b.x0):
        active = [a for a in active if a.x1 > b.x0]
        bad.extend((a, b) for a in active if solid_overlap(a, b))
        active.append(b)
    return bad


def opening(a, b):
    """The passage between two rooms: None if they do not meet over an area, "open" if their air
    overlaps, else the two sides of the shared face, the height last on a wall."""
    ext = [min(a.x1, b.x1) - max(a.x0, b.x0), min(a.y1, b.y1) - max(a.y0, b.y0),
           min(a.z1, b.z1) - max(a.z0, b.z0)]
    if min(ext) < 0 or sorted(ext)[1] == 0:
        return None
    if min(ext) > 0:
        return "open"
    if ext[2] == 0:
        return (ext[0], ext[1])
    return (ext[0] or ext[1], ext[2])


def passable(o):
    # Player hull 32 x 32, 72 standing and 36 crouched; a hole in a floor needs 32 x 32.
    return o == "open" or (min(o[0], o[1]) >= 32 and o[1] >= 36)


def check(spec, world):
    """(errors, warnings). An error stops the .map being written."""
    errors, warnings = [], []
    solid = list(world) + list(spec.solids)
    for cls, _keys, brushes in spec.ents:
        if not cls.startswith(NONSOLID):
            solid.extend(brushes)
    for a, b in overlaps(solid):
        errors.append("overlap: %s %s and %s %s" % (a.src, a, b.src, b))

    names = [n for n in spec.rooms if n not in spec.ditches]
    links = {n: set() for n in names}
    for i, n in enumerate(names):
        for m in names[i + 1:]:
            o = opening(spec.rooms[n], spec.rooms[m])
            if o is None:
                continue
            if passable(o):
                links[n].add(m)
                links[m].add(n)
            else:
                warnings.append("rooms %s and %s meet through an opening of %d x %d, too small "
                                "for the player" % (n, m, o[0], o[1]))
    start = names[0] if names else None
    for cls, keys, _ in spec.ents:
        if cls == "info_player_start":
            x, y, z = (int(v) for v in dict(keys)["origin"].split())
            for n in names:
                r = spec.rooms[n]
                if r.x0 <= x <= r.x1 and r.y0 <= y <= r.y1 and r.z0 <= z <= r.z1:
                    start = n
                    break
            break
    if start:
        seen, todo = {start}, [start]
        while todo:
            for m in links[todo.pop()]:
                if m not in seen:
                    seen.add(m)
                    todo.append(m)
        lost = [n for n in names if n not in seen]
        if lost:
            warnings.append("not reachable from %s: %s" % (start, ", ".join(lost)))

    # The layout only: a ramp's 8-high steps and a 4-thick mesh are off the grid on purpose.
    off = [b for b in spec.rooms.values() if any(v % 16 for v in b.c())]
    if off:
        warnings.append("%d rooms off the 16 grid, first: %s %s" % (len(off), off[0].src, off[0]))
    return errors, warnings


def stairs(b, direction, tread, rise, tex):
    """Steps climbing along `direction` from z0 to z1 across the box's length in that axis."""
    steps = []
    along_x = direction[1] == "x"
    length = (b.x1 - b.x0) if along_x else (b.y1 - b.y0)
    n = max(1, int(length // tread))
    height = b.z1 - b.z0
    for i in range(n):
        top = min(b.z1, b.z0 + rise * (i + 1)) if rise * n >= height else b.z0 + height * (i + 1) / n
        lo, hi = i * tread, (i + 1) * tread
        if direction[0] == "-":
            lo, hi = length - hi, length - lo
        if along_x:
            steps.append(Box(b.x0 + lo, b.y0, b.z0, b.x0 + hi, b.y1, int(top), tex))
        else:
            steps.append(Box(b.x0, b.y0 + lo, b.z0, b.x1, b.y0 + hi, int(top), tex))
    return steps


def sets(b, along, every, post, tex):
    """Support sets along a drift: two posts and a cap, every `every` units."""
    out = []
    h = post // 2
    length = (b.x1 - b.x0) if along == "x" else (b.y1 - b.y0)
    p = every // 2
    while p + h <= length:
        if along == "x":
            x = b.x0 + p
            out.append(Box(x - h, b.y0, b.z0, x + h, b.y0 + post, b.z1 - post, tex))
            out.append(Box(x - h, b.y1 - post, b.z0, x + h, b.y1, b.z1 - post, tex))
            out.append(Box(x - h, b.y0, b.z1 - post, x + h, b.y1, b.z1, tex))
        else:
            y = b.y0 + p
            out.append(Box(b.x0, y - h, b.z0, b.x0 + post, y + h, b.z1 - post, tex))
            out.append(Box(b.x1 - post, y - h, b.z0, b.x1, y + h, b.z1 - post, tex))
            out.append(Box(b.x0, y - h, b.z1 - post, b.x1, y + h, b.z1, tex))
        p += every
    return out


def ramp(b, direction, tex):
    """A sloped floor: a wedge rising along `direction` from z0 at one end to z1 at the other."""
    along_x = direction[1] == "x"
    axis = 1 if along_x else 0                     # extruded across the climb
    lo, hi = (b.x0, b.x1) if along_x else (b.y0, b.y1)
    s0, s1 = (b.y0, b.y1) if along_x else (b.x0, b.x1)
    top = hi if direction[0] == "+" else lo
    return Prism(axis, s0, s1, [(lo, b.z0), (hi, b.z0), (top, b.z1)], tex)


def _meet(p1, d1, p2, d2):
    """Where two 2D lines, each a point and a direction, cross."""
    den = d1[0] * d2[1] - d1[1] * d2[0]
    if abs(den) < 1e-9:
        return p2
    t = ((p2[0] - p1[0]) * d2[1] - (p2[1] - p1[1]) * d2[0]) / den
    return (p1[0] + t * d1[0], p1[1] + t * d1[1])


# The mine's theme (docs/TEXTURE_THEME.md): the supports' and the track's textures by era.
STEEL, CLAMP, FAULT, MESH, TIMBER = "mn_steel", "mn_clamp", "mn_fault", "{mn_mesh", "mn_timber"
TRACK_TEX = {
    "modern": {"ballast": "mn_ballast", "sleeper": "mn_sleeper", "head": "mn_railhead", "side": "mn_railside"},
    "old": {"ballast": "mn_ballast_old", "sleeper": "mn_sleeper_old", "head": "mn_railhd_old",
            "side": "mn_railsd_old"},
}
ERAS = tuple(TRACK_TEX)
DITCHWATER = "!WATERSILO"


def _floor_hull(foot, tops, z0, src):
    """A convex piece standing on the floor z0: a footprint triangle of (x, y), the top through the
    three points of `tops` (x, y, z), upright sides. Moving a top corner straight up or down keeps
    every face flat. None if it has no volume."""
    faces = [(tuple((p[0], p[1], z0) for p in foot), (0, 0, -1))]
    t1, t2, t3 = tops
    n = _cross(_sub(t2, t1), _sub(t3, t1))
    if n[2] < 0:
        n = tuple(-v for v in n)
    faces.append(((t1, t2, t3), n))
    cx, cy = sum(p[0] for p in foot) / 3.0, sum(p[1] for p in foot) / 3.0
    for i in range(3):
        p, q = foot[i], foot[(i + 1) % 3]
        nx, ny = q[1] - p[1], -(q[0] - p[0])
        if nx * (cx - p[0]) + ny * (cy - p[1]) > 0:
            nx, ny = -nx, -ny
        faces.append((((p[0], p[1], z0), (q[0], q[1], z0), (p[0], p[1], z0 + 64)), (nx, ny, 0)))
    h = Hull(faces, None, src)
    return h if h.solid() and h.z1 - h.z0 >= 2 else None


def toe(a, s_lo, s_hi, wall_u, inward, z0, rnd, src, width=24, hmin=4, hmax=16):
    """Spill along a wall's foot: a strip `width` wide from the wall at u = wall_u into the drift
    (inward = +1 or -1), its wall edge 4..16 high in 4s at corners every 32, its inner edge on the
    floor. The pieces stand on the floor with upright sides, so the vertex tool may lift or drop any
    top corner."""
    out = []
    n = max(1, int(round((s_hi - s_lo) / 32.0)))
    ss = [int(round(s_lo + k * (s_hi - s_lo) / float(n))) for k in range(n + 1)]
    hs = [rnd.choice(range(hmin, hmax + 1, 4)) for _ in ss]
    ui = wall_u + inward * width
    for k in range(n):
        W0, W1 = _pt(a, ss[k], wall_u, z0 + hs[k]), _pt(a, ss[k + 1], wall_u, z0 + hs[k + 1])
        I0, I1 = _pt(a, ss[k], ui, z0), _pt(a, ss[k + 1], ui, z0)
        for tops in ((W0, W1, I0), (W1, I1, I0)):
            piece = _floor_hull([(p[0], p[1]) for p in tops], tops, z0, src)
            if piece:
                out.append(piece)
    return out


def _add(p, q):
    return (p[0] + q[0], p[1] + q[1], p[2] + q[2])


def _unit(v):
    ln = _dot(v, v) ** 0.5
    return tuple(c / ln for c in v)


def track(name, pts, gauge, src, era="modern"):
    """A track down the centre line `pts`, floor points (x, y, z), each leg straight or 45 degrees in
    plan and free to climb or drop (a ramp): ballast 2 thick (solid), sleepers every 32 and two rails
    (head, web, foot: 11 high), every piece a convex brush cut at each joint by the plane halving the
    turn, so neighbours meet on one plane and nothing shares volume; and a path_track at every point
    for a train to follow. Returns (ballast, steel_and_timber, path_track keys)."""
    half = gauge // 2
    sl = half + 16                        # a sleeper reaches 16 past each rail
    bal = sl + 4
    legs = []
    for i in range(len(pts) - 1):
        P, Q = pts[i], pts[i + 1]
        d = _sub(Q, P)
        if (d[0] == 0 and d[1] == 0) or (d[0] and d[1] and abs(d[0]) != abs(d[1])):
            raise SystemExit("track %s: leg %d is not straight or 45 degrees in plan" % (name, i + 1))
        sg = lambda v: (v > 0) - (v < 0)
        nh = (-64 * sg(d[1]), 64 * sg(d[0]), 0)      # level, to the left of the way, kept short
        up = _cross(d, nh)
        if up[2] < 0:
            up = tuple(-v for v in up)
        legs.append((P, Q, d, nh, up))

    def cut(i):
        """The joint plane at pts[i]: three integer points, shared by both legs that meet there."""
        V = pts[i]
        if i == 0 or i == len(pts) - 1:
            P, Q, d, nh, up = legs[0] if i == 0 else legs[-1]
            return (V, _add(V, nh), _add(V, (0, 0, 64)))
        N = _add(_unit(legs[i - 1][2]), _unit(legs[i][2]))
        a = _unit((-N[1], N[0], 0)) if abs(N[0]) + abs(N[1]) > 1e-9 else (1, 0, 0)
        b = _unit(_cross(N, a))
        return (V, _add(V, tuple(int(round(c * 128)) for c in a)),
                _add(V, tuple(int(round(c * 128)) for c in b)))

    cuts = [cut(i) for i in range(len(pts))]

    def piece(k, o_lo, o_hi, h_lo, h_hi, lo_cut, hi_cut, tex):
        P, Q, d, nh, up = legs[k]
        hn = (nh[0] ** 2 + nh[1] ** 2) ** 0.5
        faces = []
        for o, sign in ((o_lo, -1), (o_hi, 1)):
            off = (int(round(nh[0] / hn * o)), int(round(nh[1] / hn * o)), 0)
            p0, q0 = _add(P, off), _add(Q, off)
            faces.append(((p0, q0, _add(p0, (0, 0, 64))), tuple(sign * v for v in nh)))
        for h, sign in ((h_lo, -1), (h_hi, 1)):
            p0 = _add(P, (0, 0, h))
            faces.append(((p0, _add(Q, (0, 0, h)), _add(p0, nh)), tuple(sign * v for v in up)))
        faces.append((lo_cut, tuple(-v for v in d)))
        faces.append((hi_cut, d))
        hl = Hull(faces, tex, src)
        return hl if hl.solid() else None

    def across(P, d, nh, f):
        p0 = _add(P, tuple(int(round(c * f)) for c in d))
        return (p0, _add(p0, nh), _add(p0, (0, 0, 64)))

    tx = TRACK_TEX[era]
    ballast, dressing = [], []
    for k, (P, Q, d, nh, up) in enumerate(legs):
        lo_cut, hi_cut = cuts[k], cuts[k + 1]
        ballast.append(piece(k, -bal, bal, 0, 2, lo_cut, hi_cut, tx["ballast"]))
        for side in (-half, half):
            dressing.append(piece(k, side - 4, side + 4, 5, 6, lo_cut, hi_cut, tx["side"]))   # foot
            dressing.append(piece(k, side - 1, side + 1, 6, 9, lo_cut, hi_cut, tx["side"]))   # web
            dressing.append(piece(k, side - 2, side + 2, 9, 11, lo_cut, hi_cut, tx["head"]))  # head
        length = (d[0] ** 2 + d[1] ** 2 + d[2] ** 2) ** 0.5
        p = 32.0                          # clear of the joints, where a turn's cut swings across
        while p + 8 <= length - 32:
            dressing.append(piece(k, -sl, sl, 2, 5, across(P, d, nh, p / length),
                                  across(P, d, nh, (p + 8) / length), tx["sleeper"]))
            p += 32
    points = []
    for i, (px, py, pz) in enumerate(pts):
        keys = [("classname", "path_track"), ("origin", "%d %d %d" % (px, py, pz + 11)),
                ("targetname", "%s_%02d" % (name, i))]
        if i + 1 < len(pts):
            keys.append(("target", "%s_%02d" % (name, i + 1)))
        points.append(keys)
    return [b for b in ballast if b], [b for b in dressing if b], points


def bolt_plates(a, rs, re, surface, lo, hi, wall_z, src):
    """Rock-bolt plates, 8 square and 3 proud, in rows every 64 along the drift: on each segment of
    the roof's `surface` (high side over to low) as many as fit at 64 apart, the odd rows staggered
    between the even rows' plates; and one on each wall at `wall_z` if it is given."""
    out = []
    row, k = rs + 28, 0
    while row + 8 <= re - 4:
        for i in range(len(surface) - 1):
            (pu, pz), (qu, qz) = surface[i], surface[i + 1]
            du, dz = qu - pu, qz - pz
            ln = (du * du + dz * dz) ** 0.5
            if ln < 24:
                continue
            n = max(1, int(ln // 64))
            ts = [(j + 0.5) / n for j in range(n)] if k % 2 == 0 or n == 1 else \
                 [(j + 1.0) / (n + 1) for j in range(n)]
            ux, uz, nx, nz = du / ln, dz / ln, -dz / ln, du / ln
            for tpos in ts:
                cu, cz = pu + du * tpos, pz + dz * tpos
                # One unit off the surface, so rounding the corners to whole units cannot sink a
                # plate into the rock it sits on.
                cu, cz = cu + nx, cz + nz
                quad = [(cu - 4 * ux, cz - 4 * uz), (cu + 4 * ux, cz + 4 * uz),
                        (cu + 4 * ux + 3 * nx, cz + 4 * uz + 3 * nz), (cu - 4 * ux + 3 * nx, cz - 4 * uz + 3 * nz)]
                quad = [(int(round(u)), int(round(z))) for u, z in quad]
                pr = Prism(a, row, row + 8, quad, CLAMP, src)
                if pr.area >= 8:
                    out.append(pr)
        if wall_z is not None:
            for u_lo, u_hi in ((hi - 3, hi), (lo, lo + 3)):
                out.append(Prism(a, row, row + 8, [(u_lo, wall_z - 4), (u_hi, wall_z - 4), (u_hi, wall_z + 4),
                                                   (u_lo, wall_z + 4)], CLAMP, src))
        row += 64
        k += 1
    return out


def _rock_z(outline, u):
    """The height of a round's rock outline over u: the lowest segment spanning it."""
    zs = []
    for (pu, pz), (qu, qz) in zip(outline, outline[1:]):
        if min(pu, qu) <= u <= max(pu, qu):
            zs.append(pz if pu == qu else pz + (qz - pz) * (u - pu) / float(qu - pu))
    return min(zs) if zs else max(z for _u, z in outline)


def _inner(curve, thick, lo, hi):
    """The curve moved `thick` inward (to its left, the curve running from the high side over to the
    low side), its two ends kept on the verticals `hi - thick` and `lo + thick`."""
    n = len(curve) - 1
    off = []
    for i in range(n):
        (pu, pz), (qu, qz) = curve[i], curve[i + 1]
        du, dz = qu - pu, qz - pz
        ln = (du * du + dz * dz) ** 0.5 or 1.0
        off.append(((pu - dz / ln * thick, pz + du / ln * thick), (du, dz), (-dz / ln, du / ln)))
    inner = [_meet(off[0][0], off[0][1], (hi - thick, 0), (0, 1))]
    for i in range(1, n):
        inner.append(_meet(off[i - 1][0], off[i - 1][1], off[i][0], off[i][1]))
    inner.append(_meet(off[n - 1][0], off[n - 1][1], (lo + thick, 0), (0, 1)))
    return [(int(round(u)), int(round(z))) for u, z in inner], [o[2] for o in off]


def steel_set(a, s, depth, lo, hi, base, curve, joints, src):
    """One steel set: a base plate under each leg, two legs, and the beam over along `curve` (its
    outer face, from the high-side leg's top over to the low side's), 8 thick and `depth` deep.
    Each facet listed in `joints` is a clamp: a plate 5 thick on the beam's inner face and two
    cheeks over its sides, reaching 4 past the beam each way along the drift."""
    thick = 8
    inner, normals = _inner(curve, thick, lo, hi)
    n = len(curve) - 1
    out = []

    def add(poly, s_lo, s_hi, tex):
        pr = Prism(a, s_lo, s_hi, poly, tex, src)
        if pr.area >= 8:
            out.append(pr)

    plate = base + 4
    for u_lo, u_hi in ((hi - thick - 6, hi + 6), (lo - 6, lo + thick + 6)):
        add([(u_lo, base), (u_hi, base), (u_hi, plate), (u_lo, plate)], s - 4, s + depth + 4, CLAMP)
    if plate < curve[0][1]:
        add([(hi - thick, plate), (hi, plate), curve[0], inner[0]], s, s + depth, STEEL)
        add([(lo, plate), (lo + thick, plate), inner[n], curve[n]], s, s + depth, STEEL)
    for i in range(n):
        beam = [curve[i], curve[i + 1], inner[i + 1], inner[i]]
        add(beam, s, s + depth, STEEL)
        if i in joints:
            nu, nz = normals[i]
            (au, az), (bu, bz) = inner[i], inner[i + 1]
            pad = [(au, az), (bu, bz), (int(round(bu + nu * 5)), int(round(bz + nz * 5))),
                   (int(round(au + nu * 5)), int(round(az + nz * 5)))]
            add(pad, s - 4, s + depth + 4, CLAMP)
            add(beam, s - 4, s, CLAMP)
            add(beam, s + depth, s + depth + 4, CLAMP)
    return out


def _shape(kind, ua, ub, top, zs, shoulder, facets):
    """A round's rock outline over the walls, from the high wall's top over to the low wall's, and
    where its fan switches corners: an ellipse for an arch; for flat, a quarter circle at each
    shoulder and the straight back between them."""
    import math
    if kind == "flat":
        r = shoulder
        k = 3
        right = [(int(round(ub - r + r * math.cos(math.pi / 2 * i / k))),
                  int(round(top - r + r * math.sin(math.pi / 2 * i / k)))) for i in range(k + 1)]
        left = [(int(round(ua + r + r * math.cos(math.pi / 2 + math.pi / 2 * i / k))),
                 int(round(top - r + r * math.sin(math.pi / 2 + math.pi / 2 * i / k)))) for i in range(k + 1)]
        return right + left, k
    return _arc(ua, ub, zs, top, facets), facets // 2


def _set_curve(kind, ua, ub, top, zs, shoulder, g):
    """The steel's outer face, `g` in from the rock: an 8-facet ellipse for an arch, the shoulders
    and the straight back for flat."""
    import math
    if kind == "flat":
        r = shoulder - g
        k = 3
        right = [(int(round(ub - shoulder + r * math.cos(math.pi / 2 * i / k))),
                  int(round(top - shoulder + r * math.sin(math.pi / 2 * i / k)))) for i in range(k + 1)]
        left = [(int(round(ua + shoulder + r * math.cos(math.pi / 2 + math.pi / 2 * i / k))),
                 int(round(top - shoulder + r * math.sin(math.pi / 2 + math.pi / 2 * i / k))))
                for i in range(k + 1)]
        return right + left, ()
    uc, half, rise = (ua + ub) / 2.0, (ub - ua) / 2.0 - g, top - zs - g
    curve = [(int(round(uc + half * math.cos(math.pi * i / 8))),
              int(round(zs + rise * math.sin(math.pi * i / 8)))) for i in range(9)]
    return curve, (0, 2, 5, 7)          # the yielding joints: low and high on each side


def profile(name, r, rooms, opts, floor=None, supports=()):
    """A drift's blasted cross-section, round by round, inside its box of air. `arch`: an ellipse over
    the walls; `flat`: rounded shoulders and a straight back. The rock is lined by wedges fanned from
    the two upper corners, and per round a wall inset each side and a roof drop, 0 to `rough` in 8s,
    so the drift steps from round to round. Pieces in front of a side opening are cut away (boxes)
    or left out (wedges). Returns (rock, steel): the steel sets, clamps, plates and lagging."""
    import random
    rnd = random.Random(name)
    kind = opts.get("_kind", "arch")
    along = opts.get("along") or ("x" if r.x1 - r.x0 >= r.y1 - r.y0 else "y")
    a = 0 if along == "x" else 1
    s0, s1 = (r.x0, r.x1) if a == 0 else (r.y0, r.y1)
    u0, u1 = (r.y0, r.y1) if a == 0 else (r.x0, r.x1)
    z0, z1 = r.z0, r.z1
    base = z0 if floor is None else floor           # the insets stand on a ramp's or stairs' top
    length, rough = int(opts.get("round", 128)), int(opts.get("rough", 16))
    facets = int(opts.get("facets", 4))
    spring = z0 + int(opts.get("spring", round((z1 - z0) * 0.6)))
    shoulder = int(opts.get("shoulder", 48))
    src = "profile of room " + name
    # A fault crossing the drift: through its rounds the rock always steps in and the roof drops,
    # and every face there is the darker, broken faultrock, so the steel has a reason on sight.
    faults = [(s0 + frm, s0 + to) for frm, to, _ev, _tex, fault in supports if fault]

    def box(s_lo, s_hi, ua, ub, za, zb, tex=None, source=src):
        lo, hi = _pt(a, s_lo, ua, za), _pt(a, s_hi, ub, zb)
        return Box(*lo, *hi, tex=tex, src=source)

    boxes, wedges, rounds = [], [], []
    s = s0
    while s < s1:
        e = min(s1, s + length)
        if s1 - e < length // 2:
            e = s1
        steps = list(range(0, rough + 1, 8)) or [0]
        il, ir, cd = rnd.choice(steps), rnd.choice(steps), rnd.choice(steps)
        ft = None
        if any(s < f1 and e > f0 for f0, f1 in faults):
            il, ir, cd, ft = max(il, 8), max(ir, 8), max(cd, 16), FAULT
        if il:
            boxes.append(box(s, e, u0, u0 + il, base, z1 - cd, ft))
        if ir:
            boxes.append(box(s, e, u1 - ir, u1, base, z1 - cd, ft))
        if cd:
            boxes.append(box(s, e, u0, u1, z1 - cd, z1, ft))
        ua, ub, top = u0 + il, u1 - ir, z1 - cd
        zs = min(spring, top - 16)
        sh = max(16, min(shoulder, (ub - ua) // 2 - 8, top - base - 16))
        outline, split = _shape(kind, ua, ub, top, zs, sh, facets)
        for corner, seg in (((ub, top), range(0, split)), ((ua, top), range(split, len(outline) - 1))):
            for i in seg:
                p = Prism(a, s, e, [outline[i], outline[i + 1], corner], ft, src)
                if p.area >= 8:
                    wedges.append(p)
        rounds.append((s, e, ua, ub, top, zs, sh, outline))
        s = e

    # The openings: a room meeting this one through a side or the roof keeps its mouth clear.
    zones, ends = [], set()
    for other_name, o in rooms.items():
        if other_name == name or opening(r, o) is None:
            continue
        os0, os1 = (o.x0, o.x1) if a == 0 else (o.y0, o.y1)
        if os1 <= s0 or os0 >= s1:
            ends.add("lo" if os1 <= s0 else "hi")
            continue                                # meets an end: the outline frames the way through
        zone = Box(*o.c())
        ou0, ou1 = (o.y0, o.y1) if a == 0 else (o.x0, o.x1)
        reach = rough + 1
        if ou1 <= u0:                               # on the low side: reach in past the insets
            if a == 0:
                zone.y1 = u0 + reach
            else:
                zone.x1 = u0 + reach
        elif ou0 >= u1:
            if a == 0:
                zone.y0 = u1 - reach
            else:
                zone.x0 = u1 - reach
        if o.z0 >= z1:                              # a hole in the roof: clear the column
            zone.z0 = z0
        boxes = [p for b in boxes for p in b.minus(zone)]
        wedges = [w for w in wedges if not solid_overlap(w, zone)]
        zones.append(zone)

    # The supports. Zones of bad ground are distances from the drift's low end; supports=mouths
    # adds the first three rounds at each end that meets another room, supports=all the whole drift.
    # Sets are spread evenly inside each round, about `every` apart, so none straddles two rounds,
    # and none stands in a side road's mouth.
    every = int(opts.get("every", 64))
    mouth = int(opts.get("mouth", 2)) * length
    ranges = list(supports)
    mode = opts.get("supports")
    if mode == "all":
        ranges.append((0, s1 - s0, every, None, 0))
    elif mode == "mouths":
        if "lo" in ends:
            ranges.append((0, mouth, every, None, 0))
        if "hi" in ends:
            ranges.append((s1 - s0 - mouth, s1 - s0, every, None, 0))
    depth = 16
    old = opts.get("era", "modern") == "old"
    if old and kind != "flat":
        raise SystemExit("room %s: era=old sets are timber on profile=flat only, for now" % name)
    steel, mesh, steeled = [], [], set()
    ssrc = "supports of room " + name
    for idx, (rs, re, ua, ub, top, zs, sh, _outline) in enumerate(rounds):
        spots = []
        for frm, to, ev, _tex, _fault in ranges:
            lo_s, hi_s = max(rs + 4, s0 + frm), min(re - 4, s0 + to)
            span = hi_s - lo_s
            if span < depth + 8:
                continue
            n = max(1, int(round(span / float(ev))))
            for k in range(n):
                pos = int(round(lo_s + (k + 0.5) * span / n - depth / 2.0))
                if pos - 4 >= rs and pos + depth + 4 <= re and all(abs(pos - q) >= depth + 8 for q in spots):
                    spots.append(pos)
        if not spots:
            continue
        steeled.add(idx)
        g = max(8, int(0.08 * max((ub - ua) / 2.0, top - zs)) + 2)
        pieces = []
        if old:
            # Timber: two posts and a cap, 12 square, the cap's top 2 under the rock where the posts
            # stand (the rock read off the round's own outline, so a corner never meets the lining).
            outline = rounds[idx][7]
            cap_top = int(min(_rock_z(outline, ua + g), _rock_z(outline, ub - g))) - 2
            for pos in sorted(spots):
                p0, p1 = pos + 2, pos + 14
                pieces += [box(p0, p1, ua + g, ua + g + 12, base, cap_top - 12, TIMBER, ssrc),
                           box(p0, p1, ub - g - 12, ub - g, base, cap_top - 12, TIMBER, ssrc),
                           box(p0, p1, ua + g, ub - g, cap_top - 12, cap_top, TIMBER, ssrc)]
            steel += [pc for pc in pieces if not any(solid_overlap(pc, zn) for zn in zones)]
            continue
        curve, joints = _set_curve(kind, ua, ub, top, zs, sh, g)
        lo_leg, hi_leg = ua + g, ub - g
        for pos in sorted(spots):
            pieces += steel_set(a, pos, depth, lo_leg, hi_leg, base, curve, joints, ssrc)
        if kind == "flat":
            # Lagging: bars along the drift across the straight back, lying on the sets.
            b0, b1 = ua + sh, ub - sh
            nbar = max(2, (b1 - b0) // 40)
            for k in range(nbar):
                c = int(round(b0 + (k + 0.5) * (b1 - b0) / nbar))
                pieces.append(box(rs, re, c - 4, c + 4, top - g, top, STEEL, ssrc))
        steel += [pc for pc in pieces if not any(solid_overlap(pc, zn) for zn in zones)]

    # Where there is no steel the rock is held by bolts: a square plate on each, in rows every 64
    # along the drift, staggered, over the roof and high on each wall. Fair ground -- the round on
    # each side of a steel zone -- also gets mesh under the roof, held up by the plates.
    bolts = []
    if opts.get("bolts", "1") != "0" and not old:      # bolts and mesh are the modern mine's
        bsrc = "bolts of room " + name
        for idx, (rs, re, ua, ub, top, zs, sh, outline) in enumerate(rounds):
            if idx in steeled:
                continue
            surface = outline
            if idx - 1 in steeled or idx + 1 in steeled:
                inner, _n = _inner(outline, 2, ua, ub)
                for i in range(len(outline) - 1):
                    pr = Prism(a, rs, re, [outline[i], outline[i + 1], inner[i + 1], inner[i]], MESH,
                               "mesh of room " + name)
                    if pr.area >= 8 and not any(solid_overlap(pr, zn) for zn in zones):
                        mesh.append(pr)
                surface = inner
            wall_z = surface[0][1] - 32
            plates = bolt_plates(a, rs, re, surface, ua, ub, wall_z if wall_z > base + 40 else None, bsrc)
            bolts += [pc for pc in plates if not any(solid_overlap(pc, zn) for zn in zones)]
    # Spill along the wall foot, cut back where it would meet a mouth or the steel.
    toes = []
    side = opts.get("toe")
    if side and floor is None:            # not on a ramp: the spill stands on a level floor
        tsrc = "toe of room " + name
        for rs, re, ua, ub, _top, _zs, _sh, _o in rounds:
            for wall_u, inward, key in ((ua, 1, "lo"), (ub, -1, "hi")):
                if side in (key, "both"):
                    toes += toe(a, rs, re, wall_u, inward, base, rnd, tsrc)
        toes = [t for t in toes if not any(solid_overlap(t, zn) for zn in zones)
                and not any(solid_overlap(t, st) for st in steel)]
    return boxes + wedges + toes, steel, mesh, bolts



def _arc(lo, hi, zs, top, facets):
    import math
    c, half, rise = (lo + hi) / 2.0, (hi - lo) / 2.0, top - zs
    return [(int(round(c + half * math.cos(math.pi * i / facets))),
             int(round(zs + rise * math.sin(math.pi * i / facets)))) for i in range(facets + 1)]


def _fans(axis, s0, s1, arc, lo, hi, top, src):
    """The solid between an arc and the box's two upper corners, fanned from each corner."""
    mid, out = (len(arc) - 1) // 2, []
    for corner, seg in (((hi, top), range(0, mid)), ((lo, top), range(mid, len(arc) - 1))):
        for i in seg:
            p = Prism(axis, s0, s1, [arc[i], arc[i + 1], corner], None, src)
            if p.area >= 8:
                out.append(p)
    return out


def vault(name, r, rooms, opts):
    """A junction's or a bend's roof: the air is where a barrel along x and a barrel along y are both
    open, so the roof comes down to all four walls. Springs by default at the highest roof of the
    rooms that meet it, so every drift's mouth fits under it. The north and south pieces run the
    whole length; the east and west pieces are cut to the inside of the north-south barrel, so no
    two pieces share volume."""
    meeting = [o.z1 for n, o in rooms.items()
               if n != name and opening(r, o) is not None and o.z1 <= r.z1]
    if "spring" in opts:
        zs = r.z0 + int(opts["spring"])
    else:
        zs = max(meeting) if meeting else r.z0 + round((r.z1 - r.z0) * 0.6)
    zs = max(r.z0 + 16, min(zs, r.z1 - 16))
    facets = int(opts.get("facets", 4))
    src = "vault of room " + name
    arc_x = _arc(r.y0, r.y1, zs, r.z1, facets)          # across the barrel that runs along x
    arc_y = _arc(r.x0, r.x1, zs, r.z1, facets)
    pieces = _fans(0, r.x0, r.x1, arc_x, r.y0, r.y1, r.z1, src)
    barrel_x = Prism(0, r.x0, r.x1, arc_x + [(r.y0, r.z0), (r.y1, r.z0)])
    for p in _fans(1, r.y0, r.y1, arc_y, r.x0, r.x1, r.z1, src):
        h = Hull(p.faces() + barrel_x.faces(), None, src)
        if h.solid():
            pieces.append(h)
    return pieces


def _ray_exit(p, d, lo, hi):
    """How far from p along d before leaving the box lo..hi (three axes)."""
    t = float("inf")
    for i in range(3):
        if d[i] > 1e-9:
            t = min(t, (hi[i] - p[i]) / d[i])
        elif d[i] < -1e-9:
            t = min(t, (lo[i] - p[i]) / d[i])
    return max(0.0, t)


def arch_skin(name, r, rooms, opts, faults=()):
    """A small drift's arch -- upright walls to `spring` (0.6 of the height), then an ellipse of
    `facets` (4) to the crown, as strip 3's -- inset `skin` from its box on the sides and the roof,
    the floor the box's own. (An eight-sided drilled bore was tried and dropped the same day, 2026-11-23:
    "too unrealistic".) The rock between the section and the box is a
    skin of tetrahedra on a grid of corners about `grid` apart, two to a cell: each shows one triangle
    and has its apex in the rock behind, so any corner can be dragged in or out by about the skin's
    thickness and every face stays flat. Gaps behind the skin are sealed by the box's rock. A mouth
    -- an end meeting another room -- gets a 16-deep collar filling box to section, solid, so the
    skin's back cannot be seen from outside; keep the collar's ring of corners where it is.
    `jitter` moves the other corners in or out by up to that much, in 4s, as a start on the rock.
    A fault -- (from, to) along the drift -- is broken ground: its corners move by up to `faultjitter`
    (twice the jitter, at least 8, at most skin - 8), mostly inward, and its faces are faultrock."""
    import math
    import random
    rnd = random.Random(name)
    along = opts.get("along") or ("x" if r.x1 - r.x0 >= r.y1 - r.y0 else "y")
    a = 0 if along == "x" else 1
    s0, s1 = (r.x0, r.x1) if a == 0 else (r.y0, r.y1)
    u0, u1 = (r.y0, r.y1) if a == 0 else (r.x0, r.x1)
    z0, z1 = r.z0, r.z1
    m, grid, jit = int(opts.get("skin", 24)), int(opts.get("grid", 64)), int(opts.get("jitter", 0))
    src = "arch skin of room " + name
    uc, hw, h = (u0 + u1) / 2.0, (u1 - u0) / 2.0 - m, z1 - z0 - m
    if hw < 24 or h < 80:
        raise SystemExit("room %s is too small for an arch with skin=%d" % (name, m))
    facets = int(opts.get("facets", 4))
    zs = z0 + int(opts.get("spring", round(h * 0.6)))
    arc = [(uc + hw * math.cos(math.pi * i / facets), zs + (z0 + h - zs) * math.sin(math.pi * i / facets))
           for i in range(facets + 1)]
    # From the right wall's foot up and over to the left wall's foot: counter-clockwise.
    corners = [(uc + hw, z0)] + arc + [(uc - hw, z0)]

    ring = [corners[0]]
    for i in range(len(corners) - 1):
        (pu, pz), (qu, qz) = corners[i], corners[i + 1]
        n = max(1, int(math.ceil(math.hypot(qu - pu, qz - pz) / grid)))
        ring += [(pu + (qu - pu) * k / n, pz + (qz - pz) * k / n) for k in range(1, n + 1)]
    ring = [(int(round(u)), int(round(z))) for u, z in ring]
    K = len(ring) - 1

    def enorm(j):                      # segment j's normal, out into the rock
        (pu, pz), (qu, qz) = ring[j], ring[j + 1]
        ln = math.hypot(qu - pu, qz - pz) or 1.0
        return ((qz - pz) / ln, -(qu - pu) / ln)

    vnorm = [None] + [((enorm(j - 1)[0] + enorm(j)[0]) / 2, (enorm(j - 1)[1] + enorm(j)[1]) / 2)
                      for j in range(1, K)] + [None]

    ends = set()
    for other_name, o in rooms.items():
        if other_name == name or opening(r, o) is None:
            continue
        os0, os1 = (o.x0, o.x1) if a == 0 else (o.y0, o.y1)
        if os1 <= s0 or os0 >= s1:
            ends.add("lo" if os1 <= s0 else "hi")
        else:
            raise SystemExit("room %s meets %s on its side; a skinned arch takes rooms at its ends only"
                             % (other_name, name))

    collar = 16
    start = s0 + collar if "lo" in ends else s0
    end = s1 - collar if "hi" in ends else s1
    pieces = []

    # The collars: between the box and the section, one convex piece per segment, bounded by the
    # bisectors at its two corners so neighbours share a plane.
    ray = []
    for j in range(K + 1):
        if j == 0:
            d = (1.0, 0.0)
        elif j == K:
            d = (-1.0, 0.0)
        else:
            d = vnorm[j]
        ray.append((ring[j][0] + int(round(d[0] * 64)), ring[j][1] + int(round(d[1] * 64))))

    def plane(sa, sb, p, q, away):
        """The plane through the line p-q (cross-section) along the axis; its normal points away
        from the cross-section point `away`."""
        nu, nz = q[1] - p[1], -(q[0] - p[0])
        if nu * (away[0] - p[0]) + nz * (away[1] - p[1]) > 0:
            nu, nz = -nu, -nz
        return ((_pt(a, sa, *p), _pt(a, sb, *p), _pt(a, sa, *q)), _pt(a, 0, nu, nz))

    def boxplanes(sa, sb):
        P = lambda s, u, z: _pt(a, s, u, z)
        return [((P(sa, u0, z0), P(sb, u0, z0), P(sa, u0, z1)), _pt(a, 0, -1, 0)),
                ((P(sa, u1, z0), P(sb, u1, z0), P(sa, u1, z1)), _pt(a, 0, 1, 0)),
                ((P(sa, u0, z0), P(sb, u0, z0), P(sa, u1, z0)), _pt(a, 0, 0, -1)),
                ((P(sa, u0, z1), P(sb, u0, z1), P(sa, u1, z1)), _pt(a, 0, 0, 1)),
                ((P(sa, u0, z0), P(sa, u1, z0), P(sa, u0, z1)), _pt(a, -1, 0, 0)),
                ((P(sb, u0, z0), P(sb, u1, z0), P(sb, u0, z1)), _pt(a, 1, 0, 0))]

    for sa, sb in ([(s0, start)] if "lo" in ends else []) + ([(end, s1)] if "hi" in ends else []):
        for j in range(K):
            p, q = ring[j], ring[j + 1]
            out2 = enorm(j)
            faces = boxplanes(sa, sb) + [plane(sa, sb, p, q, (p[0] + out2[0] * 16, p[1] + out2[1] * 16))]
            faces.append(plane(sa, sb, p, ray[j], q))
            faces.append(plane(sa, sb, q, ray[j + 1], p))
            hl = Hull(faces, None, src)
            if hl.solid():
                pieces.append(hl)

    # The skin.
    n = max(1, int(round((end - start) / float(grid))))
    rings = [int(round(start + k * (end - start) / float(n))) for k in range(n + 1)]
    zones = [(s0 + frm, s0 + to) for frm, to in faults]
    side_toe = opts.get("toe")
    fj = int(opts.get("faultjitter", min(max(8, 2 * jit), m - 8)))
    fj -= fj % 4

    def in_fault(s):
        return any(f0 <= s <= f1 for f0, f1 in zones)

    V = []
    for k, s in enumerate(rings):
        fixed = (k == 0 and "lo" in ends) or (k == n and "hi" in ends)
        row = []
        for j, (u, z) in enumerate(ring):
            off = 0
            if fixed or not 0 < j < K:
                pass
            elif in_fault(s):
                off = rnd.choice(range(-fj, fj // 2 + 1, 4))      # the rock comes in
            elif jit:
                off = rnd.choice(range(-jit, jit + 1, 4))
            if j in (1, K - 1) and side_toe:
                off = abs(off)          # the wall's lowest corners only go out, so the toe stays clear
            if off:
                u, z = int(round(u + vnorm[j][0] * off)), int(round(z + vnorm[j][1] * off))
            row.append(_pt(a, s, u, z))
        V.append(row)

    lo3, hi3 = _pt(a, start, u0, z0), _pt(a, end, u1, z1)
    tets = []
    for k in range(n):
        for j in range(K):
            A, B, C, D = V[k][j], V[k][j + 1], V[k + 1][j + 1], V[k + 1][j]
            tris = ((A, B, C), (A, C, D)) if (k + j) % 2 else ((A, B, D), (B, C, D))
            out2 = enorm(j)
            out3 = _pt(a, 0, out2[0], out2[1])
            for tri in tris:
                cen = tuple(sum(p[i] for p in tri) / 3.0 for i in range(3))
                nt = _cross(_sub(tri[1], tri[0]), _sub(tri[2], tri[0]))
                ln = _dot(nt, nt) ** 0.5
                if ln < 1e-9:
                    continue
                nt = tuple(v / ln for v in nt)
                if _dot(nt, out3) < 0:
                    nt = tuple(-v for v in nt)
                depth = min(_ray_exit(cen, nt, lo3, hi3), m + 8)
                tets.append([tri, cen, nt, depth, in_fault(cen[a])])

    def make(t):
        tri, cen, nt, depth, fault = t
        apex = tuple(int(round(cen[i] + nt[i] * depth)) for i in range(3))
        apex = tuple(min(max(apex[i], lo3[i]), hi3[i]) for i in range(3))
        tet = Tet(list(tri) + [apex], src)
        if fault:
            tet.face_tex[0] = FAULT
        return tet

    # Neighbours over a ridge can meet behind the skin: pull both apexes in until they do not.
    for _round in range(8):
        built = [make(t) for t in tets]
        index = {id(b): i for i, b in enumerate(built)}
        bad = {index[id(x)] for pair in overlaps(built) for x in pair}
        if not bad:
            break
        for i in bad:
            tets[i][3] *= 0.6
    built = [make(t) for t in tets]
    thin = [t for t in built if t.volume6() < 6]
    if thin:
        raise SystemExit("arch %s: %d skin pieces too thin; give it a thicker skin" % (name, len(thin)))
    side = opts.get("toe")
    toes = []
    for wall_u, inward, key in ((int(round(uc - hw)), 1, "lo"), (int(round(uc + hw)), -1, "hi")):
        if side in (key, "both"):
            toes += toe(a, start, end, wall_u, inward, z0, rnd, "toe of room " + name)
    return pieces + built + toes


class Spec:
    def __init__(self):
        self.header = {"map": "greybox", "wad": DEFAULT_WADS}
        self.tex = dict(DEFAULT_TEX)
        self.brief = []
        self.gates = []
        self.rooms = {}
        self.profiles = {}       # room name -> its profile options, for rooms given profile=arch
        self.supports = {}       # room name -> [(from, to, every, tex)], zones of steel arch sets
        self.solids = []
        self.ditches = []        # room names made by `ditch` lines: laid first, not checked as passages
        self.tracks = []         # (name, [(x, y, z), ...], gauge, era)
        self.ents = []           # (classname, keys, [Box]) with keys a list of pairs, brushes maybe empty
        self.pickups = 0
        self.encounters = 0


def parse_spec(text):
    spec = Spec()
    last_text_key = None
    for lineno, raw in enumerate(text.splitlines(), 1):
        if raw.strip() == "" or raw.lstrip().startswith("#"):
            continue
        if raw[0].isspace() and last_text_key:
            spec.brief.append((last_text_key, raw.strip()))
            continue
        last_text_key = None
        # Header lines are prose and are taken raw: an apostrophe in a brief or a gate line is
        # not an open quote. Everything else is tokenised.
        first = raw.split(None, 1)[0].lower()
        if first in HEADER_TEXT:
            _header(spec, first, raw, [])
            if first in ("brief", "entrance", "exit"):
                last_text_key = first
            continue
        try:
            toks = shlex.split(raw, comments=True)
        except ValueError as e:
            sys.exit("%d: %s" % (lineno, e))
        if not toks:
            continue
        kw, rest = toks[0].lower(), toks[1:]
        try:
            if kw in HEADER_TEXT:
                _header(spec, kw, raw, rest)
            elif kw == "room":
                name = rest[0]
                b, opts = _box(spec, rest[1:])
                b.tex = opts.pop("tex", None)
                prof = opts.pop("profile", None)
                popts = {k: opts.pop(k) for k in ("along", "round", "rough", "facets", "spring", "supports",
                                                  "every", "shoulder", "mouth", "bolts", "skin", "grid",
                                                  "jitter", "faultjitter", "toe", "era") if k in opts}
                if popts.get("era", "modern") not in ERAS:
                    raise ValueError("era is %s" % " or ".join(ERAS))
                if popts.get("toe", "lo") not in ("lo", "hi", "both"):
                    raise ValueError("toe= is lo, hi or both (the low or high side across the drift)")
                if popts.get("supports", "mouths") not in ("mouths", "all"):
                    raise ValueError("supports= on a room is mouths or all")
                if prof not in (None, "arch", "flat", "vault"):
                    raise ValueError("profile must be arch, flat or vault")
                if "skin" in popts and (prof != "arch" or popts.keys() & {"supports", "round", "rough"}):
                    raise ValueError("skin= is for profile=arch, without supports, round or rough "
                                     "(the rock's variance is the vertex tool's, or jitter=)")
                if popts and not prof:
                    raise ValueError("%s need a profile" % ", ".join(popts))
                _no_extra(opts, lineno)
                spec.rooms[name] = b
                if prof:
                    popts["_kind"] = prof
                    spec.profiles[name] = popts
            elif kw == "solid":
                b, opts = _box(spec, rest)
                b.tex = opts.pop("tex", spec.tex["wall"])
                _no_extra(opts, lineno)
                spec.solids.append(b)
            elif kw == "stairs":
                b, opts = _box(spec, rest)
                d = opts.pop("dir", "+x")
                if d not in ("+x", "-x", "+y", "-y"):
                    raise ValueError("dir must be one of +x -x +y -y")
                spec.solids.extend(stairs(b, d, int(opts.pop("tread", 32)), int(opts.pop("rise", 16)),
                                         opts.pop("tex", spec.tex["wall"])))
                _no_extra(opts, lineno)
            elif kw == "supports":
                room, kv = rest[0], dict(tok.split("=", 1) for tok in rest[1:])
                if room not in spec.rooms:
                    raise ValueError("no room %s above this line" % room)
                r = spec.rooms[room]
                span = max(r.x1 - r.x0, r.y1 - r.y0)
                spec.supports.setdefault(room, []).append(
                    (int(kv.pop("from", 0)), int(kv.pop("to", span)), int(kv.pop("every", 64)),
                     kv.pop("tex", None), int(kv.pop("fault", 0))))
                _no_extra(kv, lineno)
            elif kw == "ditch":
                nums, opts, pos, o = _split(spec, rest)
                if len(nums) != 4 or pos:
                    raise ValueError("ditch x0 y0 x1 y1 [z=0] [depth=12] [water=8] [tex=T]")
                x0, y0, x1, y1 = (int(v) for v in nums)
                z, depth = int(opts.pop("z", 0)), int(opts.pop("depth", 12))
                water = int(opts.pop("water", 8))
                b = Box(x0 + o[0], y0 + o[1], z - depth, x1 + o[0], y1 + o[1], z, opts.pop("tex", None))
                slope = int(opts.pop("slope", 6))
                _no_extra(opts, lineno)
                dname = "DITCH%d" % (len(spec.ditches) + 1)
                spec.rooms[dname] = b
                spec.ditches.append(dname)
                if slope:
                    # Sloped banks: a wedge along each long side, so the channel is a trough, not a slot.
                    ax = 0 if b.x1 - b.x0 >= b.y1 - b.y0 else 1
                    sa, sb = (b.x0, b.x1) if ax == 0 else (b.y0, b.y1)
                    ua, ub = (b.y0, b.y1) if ax == 0 else (b.x0, b.x1)
                    spec.ents.append(("func_detail", DETAIL, [
                        Prism(ax, sa, sb, [(ua, b.z0), (ua + slope, b.z0), (ua, b.z1)], None, "bank of " + dname),
                        Prism(ax, sa, sb, [(ub - slope, b.z0), (ub, b.z0), (ub, b.z1)], None, "bank of " + dname)]))
                if water:
                    spec.ents.append(("func_water", [("classname", "func_water"), ("skin", "-3"),
                                                     ("WaveHeight", "0")],
                                      [Box(b.x0, b.y0, b.z0, b.x1, b.y1, b.z0 + water, DITCHWATER)]))
            elif kw == "track":
                tname, nums, opts, pos, o = rest[0], *_split(spec, rest[1:])
                if len(nums) < 6 or len(nums) % 3 or pos:
                    raise ValueError("track NAME x y z x y z [x y z ...] [gauge=96]")
                pts = [(int(nums[i]) + o[0], int(nums[i + 1]) + o[1], int(nums[i + 2]) + o[2])
                       for i in range(0, len(nums), 3)]
                era = opts.pop("era", "modern")
                if era not in ERAS:
                    raise ValueError("era is %s" % " or ".join(ERAS))
                spec.tracks.append((tname, pts, int(opts.pop("gauge", 96)), era))
                _no_extra(opts, lineno)
            elif kw == "ramp":
                b, opts = _box(spec, rest)
                d = opts.pop("dir", "+x")
                if d not in ("+x", "-x", "+y", "-y"):
                    raise ValueError("dir must be one of +x -x +y -y")
                spec.solids.append(ramp(b, d, opts.pop("tex", None)))
                _no_extra(opts, lineno)
            elif kw == "sets":
                b, opts = _box(spec, rest)
                along = opts.pop("along", "x")
                if along not in ("x", "y"):
                    raise ValueError("along must be x or y")
                spec.solids.extend(sets(b, along, int(opts.pop("every", 128)), int(opts.pop("post", 16)),
                                       opts.pop("tex", spec.tex["wall"])))
                _no_extra(opts, lineno)
            elif kw in ("brushent", "door"):
                if kw == "brushent":
                    cls, rest = rest[0], rest[1:]
                else:
                    cls = "func_door"
                b, opts = _box(spec, rest)
                b.tex = opts.pop("tex", spec.tex["wall"])
                keys = [("classname", cls)]
                if kw == "door":
                    keys += DOOR_DEFAULTS
                    keys.append(("wait", "-1" if "targetname" in opts else "4"))
                keys += _keys(opts, keys)
                spec.ents.append((cls, keys, [b]))
            elif kw in ("point", "pickup", "encounter"):
                cls, rest = rest[0], rest[1:]
                (x, y, z), opts = _xyz(spec, rest)
                keys = [("classname", cls), ("origin", "%d %d %d" % (x, y, z))] + _keys(opts, [])
                spec.ents.append((cls, keys, []))
                spec.pickups += kw == "pickup"
                spec.encounters += kw == "encounter"
            elif kw == "light":
                (x, y, z), opts = _xyz(spec, rest)
                colour = " ".join(str(int(float(o))) for o in opts.pop("_pos", [])) or "255 255 255 200"
                keys = [("classname", "light"), ("origin", "%d %d %d" % (x, y, z)), ("_light", colour)]
                keys += _keys(opts, keys)
                spec.ents.append(("light", keys, []))
            elif kw == "node":
                (x, y, z), opts = _xyz(spec, rest)
                _no_extra(opts, lineno)
                spec.ents.append(("info_node", [("classname", "info_node"),
                                                ("origin", "%d %d %d" % (x, y, z))], []))
            else:
                raise ValueError("unknown keyword %r" % kw)
        except (ValueError, IndexError, KeyError) as e:
            sys.exit("%d: %s\n    %s" % (lineno, e, raw.strip()))
        for b in list(spec.rooms.values()) + spec.solids + [b for _c, _k, bs in spec.ents for b in bs]:
            if b.src is None:
                b.src = "line %d (%s)" % (lineno, kw)
    return spec


def _header(spec, kw, raw, rest):
    value = raw.split(None, 1)[1].strip() if len(raw.split(None, 1)) > 1 else ""
    # `message "a title"` and `message a title` mean the same thing.
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        value = value[1:-1]
    if kw in ("wall", "floor", "ceil"):
        spec.tex[kw] = value
    elif kw == "gate":
        spec.gates.append(value)
    elif kw in ("brief", "entrance", "exit"):
        spec.brief.append((kw, value))
    else:
        spec.header[kw] = value


def _split(spec, rest):
    """(numbers, options) where options is a dict of key=value tokens and `_pos` the positional
    tokens after the coordinates; an @ROOM prefix moves the origin to that room's min corner."""
    origin = (0, 0, 0)
    if rest and rest[0].startswith("@"):
        room = spec.rooms[rest[0][1:]]
        origin = (room.x0, room.y0, room.z0)
        rest = rest[1:]
    nums, opts, pos = [], {}, []
    for t in rest:
        if "=" in t and not t.lstrip("-").replace(".", "").isdigit():
            k, v = t.split("=", 1)
            opts[k] = v
        elif not opts and not pos:
            try:
                nums.append(float(t))
            except ValueError:
                pos.append(t)
        else:
            pos.append(t)
    return nums, opts, pos, origin


def _box(spec, rest):
    nums, opts, pos, o = _split(spec, rest)
    if len(nums) < 6:
        raise ValueError("a box needs six numbers")
    if pos:
        raise ValueError("unexpected %r" % pos)
    n = [int(v) for v in nums[:6]]
    b = Box(n[0] + o[0], n[1] + o[1], n[2] + o[2], n[3] + o[0], n[4] + o[1], n[5] + o[2])
    if b.x0 >= b.x1 or b.y0 >= b.y1 or b.z0 >= b.z1:
        raise ValueError("a box's second corner must be greater on every axis")
    return b, opts


def _xyz(spec, rest):
    nums, opts, pos, o = _split(spec, rest)
    if len(nums) < 3:
        raise ValueError("a position needs three numbers")
    if len(nums) > 3:
        opts["_pos"] = nums[3:]
    if pos:
        raise ValueError("unexpected %r" % pos)
    return (int(nums[0]) + o[0], int(nums[1]) + o[1], int(nums[2]) + o[2]), opts


def _keys(opts, existing):
    have = {k for k, _ in existing}
    out = []
    for k, v in opts.items():
        if k.startswith("_"):
            continue
        if k in have:
            out[:] = [(kk, vv) for kk, vv in out if kk != k]
            existing[:] = [(kk, vv) for kk, vv in existing if kk != k]
        out.append((k, v))
    return out


def _no_extra(opts, lineno):
    extra = [k for k in opts if not k.startswith("_")]
    if extra:
        raise ValueError("unknown option(s) %s" % ", ".join(extra))


def build(spec):
    # A world brush cannot carry a name, so every room gets a marker: an info_target named
    # room_<NAME> just inside its minimum corner, for J.A.C.K.'s go-to-entity and the entity
    # report. Harmless in play (info_target is a beam anchor nothing points at).
    if not getattr(spec, "_marked", False):
        for name, r in spec.rooms.items():
            spec.ents.append(("info_target", [("classname", "info_target"),
                                              ("origin", "%d %d %d" % (r.x0 + 8, r.y0 + 8, r.z0 + 8)),
                                              ("targetname", "room_" + name)], []))
        spec._marked = True
    # A ditch's rock is laid first, so the floor either side of it is its muddy rock, not the drift's.
    ordered = {n: spec.rooms[n] for n in spec.ditches}
    ordered.update((n, b) for n, b in spec.rooms.items() if n not in ordered)
    world = rock(ordered)
    if not getattr(spec, "_tracked", False):
        for tname, pts, gauge, era in spec.tracks:
            tsrc = "track " + tname
            ballast, dressing, points = track(tname, pts, gauge, tsrc, era)
            spec.ents.append(("func_detail", DETAIL, ballast))
            # Rails and sleepers: the player walks over them, a train follows its path_tracks.
            spec.ents.append(("func_detail", DETAIL + [("zhlt_noclip", "1")], dressing))
            spec.ents.extend(("path_track", keys, []) for keys in points)
        spec._tracked = True
    if not getattr(spec, "_profiled", False):
        # Each profiled room's lining is one func_detail: it shapes the space without splitting
        # VIS, and the rock behind it still seals the map.
        for name, popts in spec.profiles.items():
            r = spec.rooms[name]
            floors = [s.z1 for s in spec.solids
                      if s.src and ("(ramp)" in s.src or "(stairs)" in s.src) and _bbox_overlap(s, r)]
            steel = []
            if popts["_kind"] == "vault":
                pieces = vault(name, r, spec.rooms, popts)
            elif "skin" in popts:
                zs = spec.supports.get(name, ())
                if any(not fault for _f, _t, _e, _x, fault in zs):
                    sys.exit("supports on room %s: a skinned arch has no steel yet (backlog), "
                             "only fault=1 zones" % name)
                pieces = arch_skin(name, r, spec.rooms, popts, [(f, t) for f, t, _e, _x, _y in zs])
            else:
                pieces, steel, mesh, bolts = profile(name, r, spec.rooms, popts,
                                                     max(floors) if floors else None,
                                                     spec.supports.get(name, ()))
                if bolts:
                    # Hundreds of tiny plates in the world (even as func_detail) cut VIS up: 11 minutes
                    # on a five-room strip, 2026-11-22. In an entity they never reach VIS.
                    spec.ents.append(("func_illusionary", [("classname", "func_illusionary")], bolts))
                if mesh:
                    # A masked texture shows its holes only on an entity drawn with rendermode 4.
                    spec.ents.append(("func_illusionary", [("classname", "func_illusionary"),
                                                           ("rendermode", "4"), ("renderamt", "255")], mesh))
            # Spill gives way to anything placed in the room: a pump, a jumbo, rubble, a deposit.
            placed = list(spec.solids) + [b for c, _k, bs in spec.ents if not c.startswith(NONSOLID)
                                          and c != "func_detail" for b in bs]
            pieces = [p for p in pieces if not (p.src or "").startswith("toe of")
                      or not any(solid_overlap(p, s) for s in placed)]
            if pieces:
                spec.ents.append(("func_detail", DETAIL, pieces))
            for frm, to, _ev, _tex, fault in spec.supports.get(name, ()):
                if fault:
                    # The fault's water: a drip at its middle, two-thirds up.
                    along = popts.get("along") or ("x" if r.x1 - r.x0 >= r.y1 - r.y0 else "y")
                    mid_s = (r.x0 if along == "x" else r.y0) + (frm + to) // 2
                    mid_u = (r.y0 + r.y1) // 2 if along == "x" else (r.x0 + r.x1) // 2
                    x, y = (mid_s, mid_u) if along == "x" else (mid_u, mid_s)
                    spec.ents.append(("ambient_generic", [
                        ("classname", "ambient_generic"),
                        ("origin", "%d %d %d" % (x, y, r.z0 + (r.z1 - r.z0) * 2 // 3)),
                        ("message", "ambience/drips.wav"), ("health", "4"), ("spawnflags", "4")], []))
            if steel:
                # The steel stands inside the lining, which already keeps the player off the rock:
                # no collision for it, so nothing snags and the clipping budget is spared.
                spec.ents.append(("func_detail", DETAIL + [("zhlt_noclip", "1")],
                                  steel))
        spec._profiled = True
        for name in spec.supports:
            if spec.profiles.get(name, {}).get("_kind") not in ("arch", "flat"):
                sys.exit("supports on room %s, which has no profile=arch or flat" % name)
    errors, warnings = check(spec, world)
    world.extend(spec.solids)

    out = io.StringIO()
    message = spec.header.get("message", spec.header["map"])
    out.write(entity([("classname", "worldspawn"), ("mapversion", "220"), ("wad", spec.header["wad"]),
                      ("MaxRange", "4096"), ("message", message)], world, spec.tex))
    for cls, keys, brushes in spec.ents:
        out.write(entity(keys, brushes, spec.tex))
    return out.getvalue(), len(world), errors, warnings


def main(argv):
    cuts = [40.0]
    if "--cuts" in argv:
        i = argv.index("--cuts")
        cuts = [float(c) for c in argv[i + 1].split(",")]
        del argv[i:i + 2]
    band = mapplan.parse_band(argv)
    plan = None
    if "--plan" in argv:
        i = argv.index("--plan")
        plan = argv[i + 1]
        del argv[i:i + 2]
    if not argv or len(argv) > 2:
        sys.exit(__doc__.split("\n\n")[0] + "\n" + __doc__.split("\n")[2])
    spec = parse_spec(open(argv[0], encoding="utf-8").read())
    text, nbrush, errors, warnings = build(spec)
    print("%s: %d rooms, %d world brushes, %d entities, %d pickups, %d encounters, %d gates" % (
        spec.header["map"], len(spec.rooms), nbrush, len(spec.ents), spec.pickups, spec.encounters,
        len(spec.gates)))
    for g in spec.gates:
        print("  gate " + g)
    for w in warnings:
        print("WARNING " + w)
    for e in errors:
        print("ERROR " + e)
    if plan:
        rooms = {n: (b.x0, b.y0, b.z0, b.x1, b.y1, b.z1) for n, b in spec.rooms.items()}
        mapplan.draw(mapplan.parse_text(text), plan, cuts, band, rooms)
    if len(argv) == 2:
        if errors:
            sys.exit("%d error(s): %s not written. Solid brushes may share a face, never volume."
                     % (len(errors), argv[1]))
        with open(argv[1], "w", newline="\n") as f:
            f.write(text)
        print("wrote " + argv[1])


if __name__ == "__main__":
    main(sys.argv[1:])
