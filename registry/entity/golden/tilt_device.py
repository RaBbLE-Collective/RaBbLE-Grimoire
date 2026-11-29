"""Tilted device golden fixtures (W2-14, S354): the Pocket host harness at camera elevations, each against its own
committed baseline (baselines/device-tilt) at tight tolerance, plus structural checks that the tilt is doing its job.
No cross-surface compare: the web backend's tilted frames join with W2-5/6.
Usage: tilt_device.py [--update]   (run.sh --surface device). Exit 1 on any fixture off its baseline."""
import os, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
OUT, BASE = HERE / "out/device-tilt", HERE / "baselines/device-tilt"
STM = {"idle": 0, "listening": 1, "thinking": 2, "speaking": 3, "error": 4}
# name, state, level, elevation (deg), FLIP progress, time
FIX = [("idle_e17", "idle", 0, 17, None, 6.0), ("idle_e40", "idle", 0, 40, None, 6.0), ("idle_e65", "idle", 0, 65, None, 6.0),
       ("idle_e90", "idle", 0, 90, None, 6.0), ("blink_e40", "idle", 0, 40, None, 4.28),
       ("swap_0.50_e40", "idle", 0, 40, 0.5, 6.0), ("listening_e40", "listening", 0.5, 40, None, 6.0)]
MEAN_TOL, BAD_TOL = 0.5, 0.002   # mean abs delta (0..255), share of pixels over 24

def render(name, state, level, elev, flip, t):
    OUT.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, ELEV=str(elev))
    env.pop("FLIP", None)
    if flip is not None: env["FLIP"] = str(flip)
    ppm = OUT / f"{name}.ppm"
    subprocess.run([str(HERE / "out/build/host_render_golden"), str(ppm), str(STM[state]), str(t), str(level)], env=env, check=True, stderr=subprocess.DEVNULL)
    im = Image.open(ppm).convert("RGB"); im.save(OUT / f"{name}.png", optimize=True); ppm.unlink()
    return np.asarray(im).astype(int)

def main():
    update = "--update" in sys.argv
    BASE.mkdir(parents=True, exist_ok=True)
    bad_any = 0
    frames = {}
    for name, state, level, elev, flip, t in FIX:
        a = frames[name] = render(name, state, level, elev, flip, t)
        b_path = BASE / f"{name}.png"
        if update or not b_path.exists():
            Image.fromarray(a.astype("uint8")).save(b_path, optimize=True); print(f"{name:16s} baseline written"); continue
        d = np.abs(a - np.asarray(Image.open(b_path).convert("RGB")).astype(int)).max(axis=2)
        mean, bad = d.mean(), (d > 24).mean()
        ok = mean <= MEAN_TOL and bad <= BAD_TOL
        bad_any += not ok
        print(f"{name:16s} {'ok  ' if ok else 'FAIL'} mean={mean:.4f} bad={bad:.5f}")
    # structure: the portal opens with elevation (the lit pixels of the head-on portal rim band grow); the eyes settle and the
    # figure changes between 17 and 90 degrees; docked (elev 0) is the head-on picture.
    head = render("idle_e0", "idle", 0, 0, None, 6.0)
    for k, lo in (("idle_e17", 0.0005), ("idle_e40", 0.002), ("idle_e90", 0.004)):
        diff = (np.abs(frames[k] - head).max(axis=2) > 24).mean()
        ok = diff >= lo; bad_any += not ok
        print(f"{k:16s} {'ok  ' if ok else 'FAIL'} differs from head-on by {diff:.4f} (needs >= {lo})")
    (OUT / "idle_e0.png").unlink(missing_ok=True)
    print("GREEN" if not bad_any else f"RED: {bad_any} fixture(s) off")
    return 1 if bad_any else 0

if __name__ == "__main__":
    sys.exit(main())
