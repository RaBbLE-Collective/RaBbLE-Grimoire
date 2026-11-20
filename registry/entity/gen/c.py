#!/usr/bin/env python
"""Device generator: rabble.entity.json -> RaBbLE-Pocket/firmware/entities/RaBbLE/src/nl_entity_generated.h

Run with the registry venv:  registry/entity/.venv/bin/python registry/entity/gen/c.py [--profile pocket_hw] [--out PATH]

- Runs validate.py first and refuses to emit on any error.
- Resolves one surface profile (base deep-merged with the profile's overrides, like js.py's resolveProfile)
  and emits #defines (floats with `f`, lengths already in device pixels) and static const name tables.
- Colours are not emitted: the firmware's palette lives in the board's colour macros (NL_CYAN ...), which are
  checked against the Palette by the firmware tests, so no hex value is written here.
- Deterministic: same inputs give a byte-identical file (no timestamps).
"""
import copy
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTITY = HERE.parent
sys.path.insert(0, str(ENTITY))
import validate  # noqa: E402

COLLECTIVE = ENTITY.parent.parent.parent
REGISTRY = ENTITY / "rabble.entity.json"
SCHEMA = ENTITY / "rabble.entity.schema.json"
PALETTE_MD = COLLECTIVE / "RaBbLE-Grimoire" / "RaBbLE-Agent" / "RaBbLE-Palette.md"
DEFAULT_OUT = (COLLECTIVE / "RaBbLE-Pocket" / "firmware" / "entities" / "RaBbLE" / "src" / "nl_entity_generated.h")
SOURCE_LABEL = "RaBbLE-Grimoire/registry/entity/rabble.entity.json"


def merge(a, b):
    if not isinstance(a, dict) or not isinstance(b, dict):
        return copy.deepcopy(b)
    o = copy.deepcopy(a)
    for k, v in b.items():
        o[k] = merge(o[k], v) if k in o else copy.deepcopy(v)
    return o


def resolve(data, name):
    base, p = data["base"], data["profiles"][name]
    out = {k: merge(base[k], p.get(k, {})) for k in ("body", "camera", "cut", "colour")}
    out["timelines"] = merge(base["timelines"], p.get("timelines", {}))
    out["moves"] = base["moves"]
    out["idle"] = base["idle"]
    out["states"] = base["states"]
    out["frame"] = p.get("frame", {})
    out["scale"] = p["scale"]
    out["screen"] = p["screen"]
    return out


def f(v):
    """A C float literal, shortest repr that round-trips to 6 digits, always with a dot and an f."""
    s = repr(round(float(v), 6))
    if s.endswith(".0"):
        s = s[:-2] + ".0"
    if "." not in s and "e" not in s:
        s += ".0"
    return s + "f"


def keys_of(tl, target):
    for t in tl["tracks"]:
        if t["target"] == target:
            return t["keys"]
    raise SystemExit(f"timeline track {target} missing")


class Out:
    def __init__(self):
        self.lines = []

    def d(self, name, value, note=""):
        text = f"#define {name} {value}"
        self.lines.append(text + (f"   /* {note} */" if note else ""))

    def raw(self, s=""):
        self.lines.append(s)


def build(out_path, profile):
    text = REGISTRY.read_text()
    r = validate.validate_text(text, SCHEMA, PALETTE_MD, ENTITY)
    if r.errors:
        for c, m in r.errors:
            print(f"ERROR {c}: {m}", file=sys.stderr)
        print("registry has errors; refusing to emit", file=sys.stderr)
        return 1
    data = json.loads(text)
    if profile not in data["profiles"]:
        print(f"unknown profile {profile}", file=sys.stderr)
        return 1
    P = resolve(data, profile)
    digest = hashlib.sha256(text.encode() + b"\0" + profile.encode()).hexdigest()[:16]
    unit = P["body"]["unit_fu"]
    px = P["scale"]["fu_to_px"]
    ew = unit * px                       # one eye width, in device pixels
    body = P["body"]
    o = Out()

    o.raw("/* Body: pixels (1 ew = unit_fu * fu_to_px). */")
    o.d("NL_ENT_FU_TO_PX", f(px))
    o.d("NL_ENT_EW_PX", f(ew), "one eye width")
    o.d("NL_ENT_EYE_RX", f(body["eye"]["w"] * ew / 2), "eye semi-width")
    o.d("NL_ENT_EYE_RY", f(body["eye"]["h"] * ew / 2), "eye semi-height")
    o.d("NL_ENT_PORTAL_RX", f(body["portal"]["w"] * ew / 2), "portal semi-width")
    o.d("NL_ENT_PORTAL_RY", f(body["portal"]["w"] * ew / 2 * body["portal"]["flatten"]), "portal semi-height (flatten)")
    o.d("NL_ENT_SPACING_HALF", f(body["spacing"] * ew / 2), "eye centre to the middle")
    o.d("NL_ENT_PORTAL_Y", f(body["portal_y"]["default"] * body["eye"]["h"] * ew / 2),
        "portal centre to eye centre (portal_y eye half-heights)")
    o.d("NL_ENT_ELEVATION_DEG", f(P["camera"].get("fixed_elevation_deg", 0)), "the docked / fixed pose (head-on); the live elevation is the device's tilt (nl_inputs_t.elevation)")
    o.raw()

    cam = P["camera"]
    fx = data["base"]["effects"]
    o.raw("/* Camera (W2-14): elevation, perspective, portal tilt, top-down settle. Canon 5: opening = sin(eps), eps = (|e| + EPS0 + sqrt((|e| - EPS0)^2 + EPSK^2)) / 2. */")
    o.d("NL_ENT_CAMD", f(cam["camd_fu"] * px), "camera distance (px)")
    o.d("NL_ENT_PERSP_FULL_RAD", f(cam["persp_full_rad"]), "persp = smoothstep(|e| / this)")
    o.d("NL_ENT_EPS0", f(cam["tilt"]["eps0"]))
    o.d("NL_ENT_EPSK", f(cam["tilt"]["epsk"]))
    o.d("NL_ENT_TD_SHRINK_LO", f(cam["top_down"]["shrink_rad"][0]), "the eye shrinks to fit its ring between these elevations (rad)")
    o.d("NL_ENT_TD_SHRINK_HI", f(cam["top_down"]["shrink_rad"][1]))
    o.d("NL_ENT_TD_SETTLE_LO", f(cam["top_down"]["settle_rad"][0]), "the eye settles into the centre of its ring between these")
    o.d("NL_ENT_TD_SETTLE_HI", f(cam["top_down"]["settle_rad"][1]))
    o.d("NL_ENT_TD_EYE_FIT", f(cam["top_down"]["eye_fit"]), "the eye's height as a share of its ring's")
    pb, pf = fx["portal.back"]["params"], fx["portal.front"]["params"]
    o.d("NL_ENT_RIM_FAR_ALPHA_PERSP", f(pb["rim_far_alpha_persp"]["default"]), "far rim alpha at full perspective")
    o.d("NL_ENT_RIM_FAR_WIDTH_K", f(pb["rim_far_width_persp"]["default"] / pb["rim_far_width_ortho"]["default"]), "far rim width at full perspective, over head-on")
    o.d("NL_ENT_RIM_NEAR_WIDTH_K", f(pf["rim_near_width_persp"]["default"] / pf["rim_near_width_ortho"]["default"]), "near rim width at full perspective, over head-on")
    inf = fx["infinity"]
    tier = inf["support"][profile]
    ip = {k: v["default"] for k, v in inf["params"].items()}
    if tier == "reduced":
        ip.update(inf.get("reduced", {}))
    o.d("NL_ENT_INFINITY", {"none": "0", "reduced": "1", "full": "2"}[tier], "0 none, 1 reduced, 2 full (this profile's support)")
    streams = [i for i in (1, 2, 3) if ip[f"alpha_{i}"] > 0]
    o.d("NL_ENT_INF_STREAMS", str(len(streams)), "streams drawn (alpha 0 drops one)")
    o.raw("static const float NL_ENT_INF_RHO[] = { " + ", ".join(f(ip[f"rho_{i}"]) for i in streams) + " };   /* ring radius over the portal's */")
    o.raw("static const float NL_ENT_INF_REACH[] = { " + ", ".join(f(ip[f"reach_{i}"]) for i in streams) + " };")
    o.raw("static const float NL_ENT_INF_WIDTH[] = { " + ", ".join(f(ip[f"width_{i}"]) for i in streams) + " };   /* px */")
    o.raw("static const float NL_ENT_INF_ALPHA[] = { " + ", ".join(f(ip[f"alpha_{i}"]) for i in streams) + " };")
    o.d("NL_ENT_INF_GAP_HALF", f(ip["gap_half_angle"]), "rad: the loop's gap faces the other portal")
    o.d("NL_ENT_INF_FADE_LO", f(ip["fade_in_start"]), "alpha = smoothstep(|e|) between these (rad)")
    o.d("NL_ENT_INF_FADE_HI", f(ip["fade_in_end"]))
    o.d("NL_ENT_INF_DASH", f(ip["dash"]), "px")
    o.d("NL_ENT_INF_DASH_GAP", f(ip["dash_gap"]), "px")
    o.d("NL_ENT_INF_DASH_SPEED", f(ip["dash_speed"]), "px/s; 0: static")
    o.d("NL_ENT_INF_GLOW_ALPHA", f(ip["under_glow_alpha"]))
    o.raw()

    sw = P["moves"]["portal_swap"]
    sp = sw["params"]
    o.raw("/* Move: portal_swap. */")
    o.d("NL_ENT_SWAP_S", f(sw["duration"]))
    o.d("NL_ENT_SWAP_PLATEAU_K", f(sp["plateau"]["k"]), "pq = clamp(sin(pi m) * k): the eyes stay gone on the plateau")
    o.d("NL_ENT_SWAP_ARC", f(sp["arc_fu"] * px), "depth arc, shown head-on as a sideways bow (px)")
    o.d("NL_ENT_SWAP_BULGE", f(sp["width_bulge"]))
    o.d("NL_ENT_SWAP_EYE_FLOOR", f(sp["eye_squash_floor"]))
    o.d("NL_ENT_SWAP_GHOSTS", str(sp["ghosts"]["n"]))
    o.d("NL_ENT_SWAP_GHOST_DT", f(sp["ghosts"]["dt"]))
    o.d("NL_ENT_SWAP_GHOST_A", f(sp["ghosts"]["alpha"]))
    o.raw()
    tn = P["moves"]["turn"]
    o.raw("/* Move: turn (yaw half-turn, the eyes trade places). */")
    o.d("NL_ENT_TURN_S", f(tn["duration"]))
    o.d("NL_ENT_TURN_ANGLE_DEG", f(tn["params"]["angle_deg"]))
    o.d("NL_ENT_TURN_FLIP_AT", f(tn["params"]["flip_at"]))
    o.raw()
    wd = P["moves"]["withdraw"]
    o.raw("/* The fresh-start withdraw keeps the device's own length (state cue fresh). */")
    o.d("NL_ENT_FRESH_S", f(P["states"]["cues"]["fresh"]["hold"]))
    o.raw()

    b = P["idle"]["blink"]
    o.raw("/* Blink: a dip every period, a second dip every double_every-th period. */")
    o.d("NL_ENT_BLINK_PERIOD", f(b["period"]))
    o.d("NL_ENT_BLINK_DIP", f(b["dip"]))
    o.d("NL_ENT_BLINK_DOUBLE_EVERY", str(b["double_every"]))
    o.d("NL_ENT_BLINK_SECOND_START", f(b["second_dip"][0]))
    o.d("NL_ENT_BLINK_SECOND_END", f(b["second_dip"][1]))
    o.d("NL_ENT_BLINK_SQUASH", f(b["squash"]))
    o.raw()

    bt = P["timelines"]["boot"]
    bp = bt["params"]
    por = keys_of(bt, "layer:portal_back.opacity")
    eyes = keys_of(bt, "layer:eyes.opacity")
    o.raw("/* Boot (this profile's timeline): both portals fade in, cyan first, then the eyes and the rest. */")
    o.d("NL_ENT_BOOT_S", f(bt["duration"]))
    o.d("NL_ENT_BOOT_PORTAL_LEN", f(por[1][0] - por[0][0]))
    o.d("NL_ENT_BOOT_CYAN_START", f(bp["sides"]["cyan"]["start"]))
    o.d("NL_ENT_BOOT_MAGENTA_START", f(bp["sides"]["magenta"]["start"]))
    o.d("NL_ENT_BOOT_REST_START", f(eyes[0][0]))
    o.d("NL_ENT_BOOT_REST_END", f(eyes[1][0]))
    po = P["timelines"]["power_off"]
    o.d("NL_ENT_POWER_OFF_S", f(po["duration"]))
    o.raw()

    th = P["timelines"]["thinking"]
    moods = th["params"]["moods"]
    o.raw("/* States and moods. */")
    o.d("NL_ENT_BLEND_TAU", f(P["states"]["blend_tau"]), "expression weights ease with this time constant (s)")
    o.d("NL_ENT_PONDER_S", f(th["duration"]), "thinking plays ponder this long, then process")
    o.d("NL_ENT_PONDER_SQUINT", f(moods["ponder"]["squint"]))
    o.d("NL_ENT_PONDER_TILT_DEG", f(moods["ponder"]["tilt"]))
    o.d("NL_ENT_PROCESS_SQUINT", f(moods["process"]["squint"]))
    o.raw()

    fr = P["frame"]
    o.raw("/* Frame budget (V11, 60 fps method). */")
    o.d("NL_ENT_TARGET_HZ", str(fr["target_hz"]))
    o.d("NL_ENT_BUDGET_MS", f(fr["budget_ms"]))
    o.raw()

    voc = data["vocabulary"]
    exprs = sorted(data["base"]["expressions"])
    states = [s for s in sorted(voc["state"])]
    o.raw("/* Vocabulary tables (names the console and the Deck use). */")
    for tname, vals in (("POSES", exprs + [s for s in states if s not in exprs]),
                        ("STATES", states), ("EXPRESSIONS", exprs), ("FORMS", sorted(voc["form"])),
                        ("MOVES", sorted(voc["move"])), ("MOODS", sorted(voc["mood"]))):
        o.raw(f"static const char *const NL_ENT_{tname}[] = {{ " + ", ".join(json.dumps(v) for v in vals) + " };")
        o.d(f"NL_ENT_{tname}_N", str(len(vals)))

    header = (
        "/* GENERATED FILE. DO NOT EDIT. */\n"
        f"/* Source:   {SOURCE_LABEL} */\n"
        f"/* Registry: v{data['version']} ({data['format']}), profile {profile} */\n"
        f"/* Content hash (sha256, registry + profile): {digest} */\n"
        "/* Regenerate: RaBbLE-Grimoire/registry/entity/.venv/bin/python RaBbLE-Grimoire/registry/entity/gen/c.py */\n"
        "/* Edit the registry, then regenerate. Never hand-edit this file. */\n"
        "#ifndef NL_ENTITY_GENERATED_H\n#define NL_ENTITY_GENERATED_H\n\n"
        f"#define NL_ENT_REGISTRY_VERSION \"{data['version']}\"\n"
        f"#define NL_ENT_PROFILE \"{profile}\"\n"
        f"#define NL_ENT_HASH \"{digest}\"\n\n"
    )
    body_text = header + "\n".join(o.lines) + "\n\n#endif\n"
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(body_text)
    print(f"wrote {out_path} (v{data['version']}, {profile}, hash {digest}, {len(body_text)} bytes)")
    return 0


if __name__ == "__main__":
    args = sys.argv[1:]
    out, profile = DEFAULT_OUT, "pocket_hw"
    while args:
        if args[0] == "--out":
            out = args[1]
        elif args[0] == "--profile":
            profile = args[1]
        else:
            sys.exit(f"unknown argument {args[0]}")
        args = args[2:]
    sys.exit(build(out, profile))
