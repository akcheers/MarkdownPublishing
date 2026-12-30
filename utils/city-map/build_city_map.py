"""Build a schematic region map (SVG) of a city from OpenStreetMap outlines.

Usage:  python utils/city-map/build_city_map.py utils/city-map/cities/delhi.json out.svg
Needs:  pip install shapely
See README.md in this folder for the config format.

Downloaded outlines are cached in temp/city-map/ (ignored by git). Add --refresh
to download them again.
"""
import heapq
import json
import math
import sys
import urllib.parse
import urllib.request
import zlib
from pathlib import Path

from shapely import affinity
from shapely.geometry import LineString, Point, Polygon, box, shape
from shapely.ops import linemerge, polygonize, unary_union
from shapely.strtree import STRtree

CACHE = Path(__file__).resolve().parents[2] / "temp" / "city-map"
AGENT = {"User-Agent": "schematic-map-sketch/1.0"}
LEFT, TOP, WIDTH = 20, 20, 760  # map frame, in SVG units
RIVER_HALF_WIDTH = 9            # half the river's width plus a margin, in SVG units

TYPES = {  # class: (colour, legend text)
    "centre": ("#f6d58a", "City centre"),
    "business": ("#a9b8f0", "Business"),
    "nightlife": ("#dfb8ea", "Clubs and cafes"),
    "events": ("#f5b98e", "Events"),
    "government": ("#b3bec9", "Government, military"),
    "upscale": ("#b2dcae", "Upscale residential"),
    "mixed": ("#d9c9a8", "Mixed residential"),
    "avoid": ("#ee9f9f", "Areas to avoid"),
    "airport": ("#9fd6d2", "Airport"),
    "park": ("#8dbb86", "National park"),
}


# ---------- data ----------

def fetch(name, url, data=None, refresh=False):
    f = CACHE / name
    if refresh or not f.exists():
        body = urllib.parse.urlencode(data).encode() if data else None
        with urllib.request.urlopen(urllib.request.Request(url, data=body, headers=AGENT), timeout=60) as r:
            raw = r.read()
        json.loads(raw)  # do not cache an error page
        CACHE.mkdir(parents=True, exist_ok=True)
        f.write_bytes(raw)
    return json.loads(f.read_text(encoding="utf-8"))


def load_outlines(slug, ids, refresh):
    """OSM id such as "R123" -> geometry. Nominatim accepts 50 ids per request."""
    out = {}
    for i in range(0, len(ids), 50):
        part = ids[i:i + 50]
        url = ("https://nominatim.openstreetmap.org/lookup?format=jsonv2&polygon_geojson=1"
               "&polygon_threshold=0.0003&osm_ids=" + ",".join(part))
        key = f"{slug}-outlines-{zlib.crc32(','.join(part).encode()):08x}.json"
        out.update({r["osm_type"][0].upper() + str(r["osm_id"]): shape(r["geojson"])
                    for r in fetch(key, url, refresh=refresh)})
    missing = set(ids) - set(out)
    if missing:
        sys.exit(f"OpenStreetMap returned no outline for: {sorted(missing)}")
    return out


def load_rivers(slug, b, refresh):
    q = (f'[out:json][timeout:40];way["waterway"="river"]'
         f'({b["south"]},{b["west"]},{b["north"]},{b["east"]});out geom;')
    return fetch(f"{slug}-rivers.json", "https://overpass-api.de/api/interpreter", {"data": q}, refresh)["elements"]


def load_coast(slug, b, refresh):
    q = (f'[out:json][timeout:40];way["natural"="coastline"]'
         f'({b["south"] - .03},{b["west"] - .03},{b["north"] + .03},{b["east"] + .03});out geom;')
    return fetch(f"{slug}-coast.json", "https://overpass-api.de/api/interpreter", {"data": q}, refresh)["elements"]


def load_tracks(slug, b, refresh):
    q = (f'[out:json][timeout:40];way["railway"="rail"]["service"!~"."]'
         f'({b["south"]},{b["west"]},{b["north"]},{b["east"]});out tags geom;')
    return fetch(f"{slug}-tracks.json", "https://overpass-api.de/api/interpreter", {"data": q}, refresh)["elements"]


def osm_id(x):
    """Plain numbers in the config are relations; ways are written as "W123"."""
    return x if isinstance(x, str) else f"R{x}"


# ---------- geometry ----------

def largest(g):
    return g if g.geom_type in ("Polygon", "LineString") else max(g.geoms, key=lambda x: (x.area, x.length))


def find_sea(coast, frame):
    """Split the frame along the coastline and keep the sea side.

    OpenStreetMap draws coastlines with the water on the right. SVG's y axis
    points down, so the right of a segment (dx, dy) is (-dy, dx).
    """
    pieces = list(polygonize(unary_union([c.intersection(frame) for c in coast] + [frame.boundary])))
    tree, votes = STRtree(pieces), [0] * len(pieces)
    for c in coast:
        q = list(c.coords)
        for (x0, y0), (x1, y1) in zip(q, q[1:]):
            n = math.dist((x0, y0), (x1, y1))
            if n < .01:
                continue
            for side in (1, -1):
                p = Point((x0 + x1) / 2 - side * (y1 - y0) / n * .02, (y0 + y1) / 2 + side * (x1 - x0) / n * .02)
                for i in tree.query(p, predicate="within"):
                    votes[i] += side * n
    return unary_union([g for g, v in zip(pieces, votes) if v > 0])


def trace_railway(ways, via):
    """Follow the mapped tracks through the [lat, lon] points in `via`.

    Track names in OpenStreetMap are inconsistent and parallel tracks are often
    not connected, so each leg may start and end on any track near its points.
    """
    def km(p, q):
        return math.hypot((p[0] - q[0]) * 110.9, (p[1] - q[1]) * 111.2 * math.cos(math.radians(p[0])))
    links = {}
    for w in ways:
        cost = 1 if w["tags"].get("usage") == "main" else 3
        q = [(p["lat"], p["lon"]) for p in w["geometry"]]
        for u, v in zip(q, q[1:]):
            links.setdefault(u, []).append((v, km(u, v) * cost))
            links.setdefault(v, []).append((u, km(u, v) * cost))
    near = [{p for p in links if km(p, v) < .4} for v in via]
    for v, n in zip(via, near):
        if not n:
            sys.exit(f"No railway track within 0.4 km of {v}")
    line = []
    for i, (start, goal) in enumerate(zip(near, near[1:])):
        best, back = {p: km(p, via[i]) * 5 for p in start}, {}
        queue, done = [(d, p) for p, d in best.items()], None
        heapq.heapify(queue)
        while queue:
            d, p = heapq.heappop(queue)
            if d > best[p]:
                continue
            if p in goal:
                done = p
                break
            for r, c in links[p]:
                if d + c < best.get(r, math.inf):
                    best[r], back[r] = d + c, p
                    heapq.heappush(queue, (d + c, r))
        if done is None:
            sys.exit(f"The tracks do not connect {via[i]} and {via[i + 1]}; add a point between them")
        leg = [done]
        while leg[-1] in back:
            leg.append(back[leg[-1]])
        line += leg[::-1]
    return LineString([(lon, lat) for lat, lon in line])


def polygons(g):
    return [x for x in getattr(g, "geoms", [g]) if x.geom_type == "Polygon" and not x.is_empty]


def smooth(g, r=7):
    g = largest(g.buffer(-2))
    g = largest(g.buffer(-r).buffer(r))
    g = largest(g.buffer(r).buffer(-r))
    return Polygon(g.exterior).simplify(.3)


def svg_path(line, tol, closed=True):
    """A smooth curve through the simplified points."""
    q = list(line.simplify(tol).coords)
    q = q[:-1] if closed else q
    n = len(q)
    at = (lambda i: q[i % n]) if closed else (lambda i: q[max(0, min(n - 1, i))])
    fmt = lambda p: f"{p[0]:.0f} {p[1]:.0f}"
    s = "M " + fmt(q[0])
    for i in range(n if closed else n - 1):
        a, b, c, d = at(i - 1), at(i), at(i + 1), at(i + 2)
        seg = math.dist(b, c)

        def handle(u, v):
            m = math.dist(u, v) or 1
            k = min(seg / 3, m / 6) / m
            return (v[0] - u[0]) * k, (v[1] - u[1]) * k
        u, v = handle(a, c), handle(b, d)
        s += f" C {fmt((b[0] + u[0], b[1] + u[1]))}, {fmt((c[0] - v[0], c[1] - v[1]))}, {fmt(c)}"
    return s + (" Z" if closed else "")


def main():
    args = [a for a in sys.argv[1:] if a != "--refresh"]
    if len(args) != 2:
        sys.exit(__doc__)
    refresh = "--refresh" in sys.argv
    cfg_path, dst = Path(args[0]), Path(args[1])
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    slug, b, areas = cfg_path.stem, cfg["bounds"], cfg["areas"]
    for a in areas:
        if a["type"] not in TYPES:
            sys.exit(f"Unknown type {a['type']!r} for {a['label']}. Use one of: {', '.join(TYPES)}")

    # Projection: degrees -> SVG units. Flat is accurate enough at city scale.
    kx = 111.2 * math.cos(math.radians((b["north"] + b["south"]) / 2))  # km per degree
    ky = 110.9
    scale = WIDTH / ((b["east"] - b["west"]) * kx)  # SVG units per km
    height = round((b["north"] - b["south"]) * ky * scale)
    frame = box(LEFT, TOP, LEFT + WIDTH, TOP + height)

    def project(g):
        return affinity.affine_transform(
            g, [kx * scale, 0, 0, -ky * scale, LEFT - b["west"] * kx * scale, TOP + b["north"] * ky * scale])

    def ellipse(lat, lon, rx, ry=None):
        return affinity.scale(project(Point(lon, lat)).buffer(scale), rx, ry or rx)

    ids = {osm_id(i) for a in areas for i in a.get("osm", [])} | {osm_id(i) for i in cfg.get("lakes", [])}
    if "boundary" in cfg:
        ids.add(osm_id(cfg["boundary"]))
    outline = load_outlines(slug, sorted(ids), refresh)

    # Rivers: join each named river's mapped stretches, dropping short ones and side channels.
    rivers = []
    if cfg.get("rivers"):
        ways = load_rivers(slug, b, refresh)
        for name in cfg["rivers"]:
            own = [w for w in ways if name in (w["tags"].get("name"), w["tags"].get("name:en"))]
            if not own:
                sys.exit(f"No river named {name!r} inside the bounds")
            m = linemerge([project(LineString([(p["lon"], p["lat"]) for p in w["geometry"]])) for w in own])
            m = m.intersection(frame.buffer(20))
            kept = []
            for g in sorted(getattr(m, "geoms", [m]), key=lambda g: g.length, reverse=True):
                beside = unary_union([k.buffer(20) for k in kept])
                if g.length > 25 and g.difference(beside).length > g.length / 2:
                    kept.append(g)
            rivers += [g.simplify(1.5) for g in kept]
    water = unary_union([r.buffer(RIVER_HALF_WIDTH, quad_segs=3) for r in rivers]).simplify(.7)

    # Sea and lakes: drop narrow inlets and specks, then keep the areas slightly off the shore.
    open_water = Polygon()
    if cfg.get("coast"):
        coast = [project(LineString([(p["lon"], p["lat"]) for p in w["geometry"]])) for w in load_coast(slug, b, refresh)]
        sea = find_sea(coast, frame.buffer(20, join_style=2))
        sea = sea.buffer(2).buffer(-4).buffer(2).simplify(.8)
        open_water = unary_union([Polygon(g.exterior, [h for h in g.interiors if Polygon(h).area > 60])
                                  for g in polygons(sea) if g.area > 60])
    if cfg.get("lakes"):
        open_water = open_water.union(unary_union([project(outline[osm_id(i)]).buffer(1).simplify(.8) for i in cfg["lakes"]]))
    if not open_water.is_empty:
        water = water.union(open_water.buffer(2, quad_segs=3)).simplify(.5)

    tracks = load_tracks(slug, b, refresh) if cfg.get("railways") else []
    railways = []
    for via in cfg.get("railways", []):
        q = list(project(trace_railway(tracks, via)).simplify(1.5).coords)
        for end in (0, -1):  # join a branch to the line it leaves or meets
            near = [r.interpolate(r.project(Point(q[end]))) for r in railways if r.distance(Point(q[end])) < 15]
            if near:
                p = min(near, key=Point(q[end]).distance)
                q.insert(0 if end == 0 else len(q), (p.x, p.y))
        railways.append(LineString(q))
    rail_strip = unary_union([r.buffer(4) for r in railways])

    # Starting shapes: real outlines, plus ellipses or hand-drawn polygons.
    geo = []
    for a in areas:
        parts = [project(outline[osm_id(i)]).simplify(1).buffer(0) for i in a.get("osm", [])]
        parts += [ellipse(*e) for e in a.get("ellipses", [])]
        if "polygon" in a:
            parts.append(project(Polygon([(lon, lat) for lat, lon in a["polygon"]])))
        r = .8 * scale  # closes gaps between neighbouring outlines
        geo.append(unary_union(parts).simplify(1).buffer(r).buffer(-r).simplify(.8).intersection(frame).difference(water))

    # Where shapes overlap, the smaller area keeps the land, unless one is marked "first".
    order, used = sorted(range(len(geo)), key=lambda i: (not areas[i].get("first"), geo[i].area)), Polygon()
    for i in order:
        geo[i] = largest(geo[i].difference(used))
        used = used.union(geo[i])

    # Grow each area in 0.1 km steps, up to its limit, without touching the others.
    step = .1 * scale
    for n in range(round(max(a.get("grow", 1) for a in areas) * 10)):
        for i in order:
            if n * .1 < areas[i].get("grow", 1):
                others = unary_union([g for j, g in enumerate(geo) if j != i and g.distance(geo[i]) < step * 2] + [water])
                geo[i] = largest(geo[i].buffer(step, quad_segs=3).difference(others).intersection(frame)).simplify(.4)
    geo = [smooth(g, a.get("smooth", 7)) for a, g in zip(areas, geo)]

    out, labels = [], []
    title = f"Region map of {cfg['name']}"
    out.append(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 {height + 170}" role="img" aria-labelledby="t d" font-family="Inter, system-ui, 'Segoe UI', Arial, sans-serif">
  <title id="t">{title}</title>
  <desc id="d">{cfg["name"]} divided into {len(areas)} numbered, named areas.</desc>
  <!-- Generated by utils/city-map/build_city_map.py from cities/{cfg_path.name}. Edit the config, not this file. -->
  <!-- Shapes derived from OpenStreetMap data, © OpenStreetMap contributors, ODbL. -->
  <style>
    .outside {{ fill: #f1f3f5; }}
    .land {{ fill: #e3e0d8; stroke: #b9b4a7; stroke-width: 1.5; stroke-dasharray: 5 4; }}
    .water {{ fill: #8fc0e4; }}
    .river {{ fill: none; stroke: #8fc0e4; stroke-width: 11; stroke-linecap: round; stroke-linejoin: round; }}
    .water-name {{ fill: #2f6ea8; font-size: 13px; font-style: italic; text-anchor: middle; }}
    .state {{ fill: #6b7280; font-size: 13px; letter-spacing: 1px; text-anchor: middle; }}
    .region {{ stroke: #ffffff; stroke-width: 2.5; stroke-linejoin: round; }}
''' + "".join(f"    .{k} {{ fill: {v[0]}; }}\n" for k, v in TYPES.items()) + ('''    .rail { fill: none; stroke: #374151; stroke-width: 4; stroke-linejoin: round; }
    .rail-dash { fill: none; stroke: #ffffff; stroke-width: 2; stroke-dasharray: 7 7; }
    .crossed { stroke: #ffffff; stroke-width: 3; stroke-opacity: .8; stroke-linejoin: round; paint-order: stroke; }
''' if railways else "") + f'''    .no {{ fill: #1f2937; }}
    .no-text {{ fill: #ffffff; font-size: 11px; font-weight: 700; text-anchor: middle; }}
    .name {{ fill: #1f2937; font-size: 12px; font-weight: 700; text-anchor: middle; }}
    .marker {{ fill: #1f2937; stroke: #ffffff; stroke-width: 1.5; }}
    .key {{ fill: #1f2937; font-size: 14px; }}
  </style>

  <rect width="800" height="{height + 170}" rx="14" fill="#f8fafc"/>
  <clipPath id="frame"><rect x="{LEFT}" y="{TOP}" width="{WIDTH}" height="{height}" rx="10"/></clipPath>
  <g clip-path="url(#frame)">
  <rect class="outside" x="{LEFT}" y="{TOP}" width="{WIDTH}" height="{height}"/>''')
    if "boundary" in cfg:
        land = largest(project(outline[osm_id(cfg["boundary"])]).simplify(1.5).buffer(6).buffer(-6).intersection(frame))
        if not open_water.is_empty:
            land = largest(land.difference(open_water))
        out.append(f'  <path class="land" d="{svg_path(land.exterior, 3)}"/>')
    out += ['  <path class="water" fill-rule="evenodd" d="' + " ".join(svg_path(r, 1) for r in [g.exterior, *g.interiors]) + '"/>'
            for g in polygons(open_water)]
    out += [f'  <path class="river" d="{svg_path(r, 3, closed=False)}"/>' for r in rivers]
    out += [f'  <path class="region {a["type"]}" d="{svg_path(g.exterior, 2.2)}"/>' for a, g in zip(areas, geo)]
    for r in railways:
        d = svg_path(r, 2, closed=False)
        out += [f'  <path class="rail" d="{d}"/>', f'  <path class="rail-dash" d="{d}"/>']

    station = project(Point(cfg["station"][1], cfg["station"][0]))
    problems = 0
    for n, (a, g) in enumerate(zip(areas, geo), 1):
        lines = a["label"]
        h, w = 20 + 14 * len(lines), max(map(len, lines)) * 6.4
        if "label_at" in a:  # number inside the area, name beside it with a line between them
            x0, y0, x1, y1 = g.bounds
            spots = [Point(x0 + (x1 - x0) * i / 20, y0 + (y1 - y0) * j / 20) for i in range(21) for j in range(21)]
            spots = [s for s in spots if g.buffer(-10).contains(s) and s.distance(station) > 19 and s.distance(rail_strip) > 9] or [s for s in spots if g.buffer(-10).contains(s) and s.distance(station) > 19] or [g.representative_point()]
            c = min(spots, key=lambda s: s.distance(g.centroid))
            q = project(Point(a["label_at"][1], a["label_at"][0]))
            end = q.x + (w / 2 + 3) * (1 if c.x > q.x else -1)
            labels.append(box(q.x - w / 2, q.y - 7 * len(lines), q.x + w / 2, q.y + 7 * len(lines)))
            out.append(f'  <path d="M {end:.0f} {q.y:.0f} L {c.x:.0f} {c.y:.0f}" stroke="#1f2937" stroke-width="1"/>')
            out.append(f'  <circle class="no" cx="{c.x:.0f}" cy="{c.y:.0f}" r="9"/><text class="no-text" x="{c.x:.0f}" y="{c.y + 4:.0f}">{n}</text>')
            out += [f'  <text class="name" x="{q.x:.0f}" y="{q.y + 4 - 6.5 * (len(lines) - 1) + 13 * k:.0f}">{s}</text>' for k, s in enumerate(lines)]
            continue
        x0, y0, x1, y1 = g.bounds
        best = None
        for i in range(21):
            for j in range(21):
                x, y = x0 + (x1 - x0) * i / 20, y0 + (y1 - y0) * j / 20
                area = box(x - w / 2 - 1, y - h / 2 + 18, x + w / 2 + 1, y + h / 2).union(
                    box(x - 10, y - h / 2 - 1, x + 10, y - h / 2 + 19))
                spill = area.difference(g).area + 5 * area.intersection(station.buffer(11)).area
                crossed = area.intersection(rail_strip).area
                cand = ((spill + crossed / 2, Point(x, y).distance(g.centroid)), x, y, spill)
                if best is None or cand[0] < best[0]:
                    best = cand
        _, x, y, spill = best
        t = y - h / 2 + 9
        labels.append(box(x - w / 2, y - h / 2, x + w / 2, y + h / 2))
        text = unary_union([box(x - len(s) * 3.2, t + 11 + 13 * k, x + len(s) * 3.2, t + 24 + 13 * k) for k, s in enumerate(lines)])
        cls = "name crossed" if text.intersects(rail_strip) else "name"
        if spill > 150:
            problems += 1
            print(f"Label does not fit: {n} {' '.join(lines)} (raise its grow value or shorten the label)")
        out.append(f'  <circle class="no" cx="{x:.0f}" cy="{t:.0f}" r="9"/><text class="no-text" x="{x:.0f}" y="{t + 4:.0f}">{n}</text>')
        out += [f'  <text class="{cls}" x="{x:.0f}" y="{t + 21 + 13 * k:.0f}">{s}</text>' for k, s in enumerate(lines)]
    for i in range(len(areas)):
        for j in range(i):
            for what, group in (("Areas", geo), ("Labels", labels)):
                if group[i].intersection(group[j]).area > 1:
                    problems += 1
                    print(f"{what} overlap: {j + 1} and {i + 1}")

    for t in cfg.get("texts", []):
        p = project(Point(t["at"][1], t["at"][0]))
        out.append(f'  <text class="{t["class"]}" x="{p.x:.0f}" y="{p.y:.0f}">{t["text"]}</text>')
    out.append(f'''  </g>

  <rect class="marker" x="{station.x - 8:.0f}" y="{station.y - 8:.0f}" width="16" height="16" rx="4"/><text class="no-text" x="{station.x:.0f}" y="{station.y + 4:.0f}">T</text>
  <path d="M 755 35 L 765 63 L 755 56 L 745 63 Z" fill="#1f2937"/>
  <text x="755" y="80" fill="#1f2937" font-size="14" font-weight="700" text-anchor="middle">N</text>

  <g class="key">''')
    shown = {a["type"] for a in areas}
    key = [(k, cfg.get("legend", {}).get(k, v[1])) for k, v in TYPES.items() if k in shown] + [("T", "Main train station")]
    key += [("rail", "Main railway line")] if railways else []
    key += [("water", "Water")] if rivers or not open_water.is_empty else []
    key += [("land" if "boundary" in cfg else "outside", "Not covered")]
    for i, (k, text) in enumerate(key):
        x, y = 40 + 190 * (i % 4), height + 42 + 30 * (i // 4)
        swatch = f'<rect class="{"no" if k == "T" else k}" x="{x}" y="{y}" width="16" height="16" rx="3"/>'
        if k == "rail":
            d = f"M {x - 2} {y + 8} H {x + 18}"
            swatch = f'<path class="rail" d="{d}"/><path class="rail-dash" d="{d}" style="stroke-dasharray:4 4"/>'
        if k == "outside":
            swatch = swatch.replace("/>", ' stroke="#b9b4a7"/>')
        if k == "T":
            swatch += f'<text x="{x + 8}" y="{y + 12}" style="fill:#fff;font-size:11px;font-weight:700;text-anchor:middle">T</text>'
        out.append(f'    {swatch}<text x="{x + 24}" y="{y + 13}">{text}</text>')
    out.append(f'''  </g>
  <text x="760" y="{height + 154}" fill="#6b7280" font-size="11" text-anchor="end">Shapes simplified from OpenStreetMap data, © OpenStreetMap contributors</text>
</svg>
''')
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text("\n".join(out), encoding="utf-8", newline="\n")
    print(f"Wrote {dst} with {len(areas)} areas, {problems} problem(s)")


if __name__ == "__main__":
    main()
