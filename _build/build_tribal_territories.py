#!/usr/bin/env python3
"""Approximate tribal-territory areas for the map explorer's
"tribal allotments" group (data/map-groups.json).

Scripture describes the allotments (Joshua 13-19) by boundary landmarks and
town lists, many of whose sites are themselves uncertain, so any drawn border
is a reconstruction. Rather than hand-drawing borders, each tribe gets a set
of anchor towns that Joshua (or Numbers 32) places in that tribe, at their
usual identifications. The area is the union of the Voronoi cells of those
anchors -- the ground nearer that tribe's towns than any other tribe's --
computed separately west and east of the Jordan (the river is a stated
boundary, Numbers 34:12; Joshua 13:23, 27), then clipped to Natural Earth
land minus lakes. The result tiles the land with no overlaps and is meant
only as an approximate area, never a precise border. Manasseh's and others'
enclave towns inside another tribe's lot (Joshua 17:11) are deliberately not
used as anchors.

Writes _build/tribal_territories.geojson (committed), read by
generate_maps.py's region_paths(). Needs shapely and the Natural Earth files
in _build/maps-source/ (see generate_maps.py --refresh).

Run order: build_tribal_territories.py -> generate_maps.py ->
generate_static_site.py.
"""
import json
from pathlib import Path

from shapely.geometry import MultiPoint, Point, Polygon, mapping, shape
from shapely.ops import unary_union, voronoi_diagram

HERE = Path(__file__).resolve().parent
SRC = HERE / "maps-source"
OUT = HERE / "tribal_territories.geojson"

# (lon, lat) anchors per territory place_id. Comments give the town and the
# verse placing it in that tribe.
ANCHORS = {
    # ---- west of the Jordan ----
    "territory-of-judah": [
        (35.10, 31.53),  # Hebron (Joshua 15:13, 54)
        (35.20, 31.70),  # Bethlehem area (Judah's hill country)
        (35.22, 31.63),  # Tekoa
        (34.85, 31.56),  # Lachish (15:39)
        (35.00, 31.45),  # Debir (15:49)
        (35.15, 31.42),  # Maon / Carmel (15:55)
        (35.39, 31.46),  # En-gedi (15:62)
        (35.13, 31.28),  # Arad region, eastern Negev
        (34.46, 31.50),  # Gaza (15:47)
        (34.55, 31.67),  # Ashkelon region
        (34.65, 31.80),  # Ashdod (15:46-47)
        (34.99, 31.72),  # Beth-shemesh (15:10)
        (34.50, 30.75),  # toward Kadesh-barnea (15:3)
        (35.15, 30.95),  # southern Negev
        (34.95, 30.98),  # Negev south of Beersheba
        (34.60, 30.95),  # western Negev
        (34.33, 31.17),  # toward the Brook of Egypt (15:4)
    ],
    "territory-of-simeon": [
        (34.80, 31.25),  # Beersheba (19:2)
        (34.97, 31.21),  # Hormah (19:4)
        (34.68, 31.38),  # Ziklag (19:5)
        (34.48, 31.28),  # Sharuhen (19:6)
    ],
    "benjamin": [
        (35.44, 31.87),  # Jericho (18:21)
        (35.18, 31.85),  # Gibeon (18:25)
        (35.23, 31.82),  # Gibeah (18:28)
        (35.23, 31.78),  # Jerusalem / Jebus (18:28)
        (35.22, 31.92),  # Bethel (18:22)
        (35.26, 31.92),  # Ai area
        (35.22, 31.88),  # Mizpah (18:26)
        (35.10, 31.81),  # Kiriath(-jearim) (18:28)
    ],
    "territory-of-dan": [
        (34.98, 31.77),  # Zorah (19:41)
        (35.00, 31.79),  # Eshtaol (19:41)
        (35.03, 31.84),  # Aijalon (19:42)
        (34.87, 31.78),  # Timnah (19:43)
        (34.85, 31.78),  # Ekron (19:43)
        (34.84, 31.88),  # Gibbethon (19:44)
        (34.89, 32.03),  # Jehud (19:45)
        (34.82, 32.07),  # Gath-rimmon (19:45)
        (34.76, 32.04),  # opposite Joppa (19:46)
    ],
    "territory-of-ephraim": [
        (35.29, 32.06),  # Shiloh (18:1; in Ephraim's hill country)
        (35.21, 32.12),  # Tappuah (16:8; 17:8)
        (35.11, 32.01),  # Timnath-serah (19:50)
        (35.37, 32.12),  # Janoah (16:6)
        (35.45, 31.99),  # Naarah, toward Jericho (16:7)
        (34.88, 32.15),  # toward the brook Kanah and the sea (16:8)
    ],
    "territory-of-manasseh-west": [
        (35.28, 32.21),  # Shechem (17:2, 7)
        (35.37, 32.29),  # Tirzah (17:3; Numbers 26:33)
        (35.24, 32.41),  # Dothan region
        (35.19, 32.28),  # central hill country
        (34.94, 32.38),  # Hepher (17:2)
        (34.90, 32.52),  # coastal plain south of Dor
        (35.43, 32.38),  # Bezek region, toward the Jordan
    ],
    "territory-of-issachar": [
        (35.33, 32.56),  # Jezreel (19:18)
        (35.33, 32.61),  # Shunem (19:18)
        (35.45, 32.62),  # east of Tabor toward the Jordan
        (35.50, 32.52),  # Jordan valley (19:22)
        (35.40, 32.66),  # Daberath / Kishion (19:12, 20)
    ],
    "territory-of-zebulun": [
        (35.19, 32.73),  # Bethlehem of Zebulun (19:15)
        (35.32, 32.74),  # Gath-hepher (19:13)
        (35.27, 32.69),  # Japhia (19:12)
        (35.28, 32.80),  # Hannathon (19:14)
        (35.18, 32.69),  # Shimron / Nahalal (19:15)
    ],
    "territory-of-asher": [
        (35.07, 32.92),  # Acco (Judges 1:31)
        (35.10, 33.05),  # Achzib (19:29)
        (35.20, 33.27),  # Tyre (19:29)
        (35.20, 32.87),  # Cabul (19:27)
        (35.17, 33.05),  # Abdon (21:30)
        (35.00, 32.76),  # reaching Carmel (19:26)
        (35.33, 33.45),  # toward Sidon (19:28)
    ],
    "territory-of-naphtali": [
        (35.53, 33.11),  # Kedesh (19:37)
        (35.57, 33.02),  # Hazor (19:36)
        (35.50, 32.86),  # Chinnereth (19:35)
        (35.45, 32.75),  # Adami-nekeb (19:33)
        (35.42, 32.73),  # Aznoth-tabor (19:34)
        (35.42, 32.92),  # Ramah (19:36)
        (35.42, 33.06),  # Iron (19:38)
        (35.57, 33.25),  # upper Jordan
    ],
    # ---- east of the Jordan ----
    "territory-of-reuben": [
        (35.81, 31.80),  # Heshbon (13:17)
        (35.80, 31.72),  # Medeba (13:16)
        (35.78, 31.50),  # Dibon (13:17)
        (35.84, 31.47),  # Aroer on the Arnon (13:16)
        (35.60, 31.78),  # Beth-jeshimoth (13:20)
        (35.95, 31.62),  # Mephaath / Bezer (13:18; 20:8)
    ],
    "territory-of-gad": [
        (35.80, 31.95),  # Jazer (13:25)
        (35.85, 32.05),  # Jogbehah (Numbers 32:35)
        (35.62, 31.90),  # Beth-nimrah (13:27)
        (35.62, 32.20),  # Succoth (13:27)
        (35.60, 32.32),  # Zaphon (13:27)
        (35.80, 32.20),  # Mahanaim region (13:26)
        (36.01, 32.50),  # Ramoth-gilead (20:8; 21:38)
        (35.63, 32.55),  # Jordan valley to the Sea of Chinnereth (13:27)
    ],
    "territory-of-manasseh-east": [
        (36.02, 32.80),  # Ashtaroth (13:31)
        (36.10, 32.63),  # Edrei (13:31)
        (35.80, 32.85),  # Golan (20:8)
        (36.40, 32.75),  # Kenath / Nobah (Numbers 32:42)
        (35.75, 32.67),  # Bashan south, toward the Yarmuk
        (35.90, 33.05),  # northern Bashan
        (36.25, 32.55),  # Havvoth-jair / Argob region (13:30)
    ],
}

# The Jordan line, north to south (lon, lat): upper Jordan, mid-line of the
# Sea of Galilee, the Jordan valley, then the mid-line of the Dead Sea. The
# lakes themselves are cut out of the land below, so this only decides which
# side of the water a cell falls on.
JORDAN = [
    (35.64, 33.40), (35.63, 33.25), (35.62, 33.10), (35.63, 32.90),
    (35.59, 32.80), (35.57, 32.71), (35.57, 32.55), (35.56, 32.30),
    (35.55, 32.00), (35.56, 31.76), (35.50, 31.40), (35.45, 31.05),
]
WEST = Polygon(
    [(35.40, 33.62), (35.64, 33.40)] + JORDAN[1:] +
    [(35.15, 30.70), (34.40, 30.55), (33.85, 31.10), (34.20, 32.20), (34.70, 33.62)]
)
EAST = Polygon(
    JORDAN[:10] + [(35.53, 31.45), (36.10, 31.42), (36.15, 32.00), (36.30, 32.40), (36.65, 32.60), (36.65, 33.15), (35.90, 33.40)]
)
WEST_IDS = [k for k in ANCHORS if k not in
            ("territory-of-reuben", "territory-of-gad", "territory-of-manasseh-east")]
EAST_IDS = ["territory-of-reuben", "territory-of-gad", "territory-of-manasseh-east"]


def load_union(fn):
    gj = json.loads((SRC / fn).read_text())
    return unary_union([shape(f["geometry"]) for f in gj["features"]])


def cells(ids, domain):
    pts, owner = [], []
    for pid in ids:
        for ll in ANCHORS[pid]:
            pts.append(Point(ll))
            owner.append(pid)
    env = domain.buffer(1.0).envelope
    vor = voronoi_diagram(MultiPoint(pts), envelope=env)
    by = {pid: [] for pid in ids}
    for cell in vor.geoms:
        for p, pid in zip(pts, owner):
            if cell.contains(p):
                by[pid].append(cell)
                break
    return {pid: unary_union(cs).intersection(domain) for pid, cs in by.items()}


def main():
    bbox = Polygon([(33.7, 30.3), (36.8, 30.3), (36.8, 33.8), (33.7, 33.8)])
    land = load_union("ne_10m_land.geojson").intersection(bbox)
    lakes = load_union("ne_10m_lakes.geojson").intersection(bbox)
    land = land.difference(lakes)

    areas = {}
    areas.update(cells(WEST_IDS, WEST))
    areas.update(cells(EAST_IDS, EAST))

    feats = []
    for pid in sorted(areas):
        g = areas[pid].intersection(land)
        # Drop slivers (tiny islands / coastal fragments).
        if g.geom_type == "MultiPolygon":
            g = unary_union([p for p in g.geoms if p.area > 0.002])
        g = g.simplify(0.003)
        feats.append({
            "type": "Feature",
            "properties": {"place_id": pid},
            "geometry": json.loads(json.dumps(mapping(g), default=list)),
        })
    gj = {
        "type": "FeatureCollection",
        "_note": "Approximate tribal-territory areas built by _build/build_tribal_territories.py "
                 "from anchor towns (Voronoi, split at the Jordan, clipped to Natural Earth land). "
                 "Reconstructions for context, not precise borders.",
        "features": feats,
    }
    # Round coordinates to keep the file small and diffs stable.
    def rnd(o):
        if isinstance(o, float):
            return round(o, 4)
        if isinstance(o, (list, tuple)):
            return [rnd(x) for x in o]
        if isinstance(o, dict):
            return {k: rnd(v) for k, v in o.items()}
        return o
    OUT.write_text(json.dumps(rnd(gj), separators=(",", ":")) + "\n")
    print(f"wrote {OUT.name}: {len(feats)} territories")


if __name__ == "__main__":
    main()
