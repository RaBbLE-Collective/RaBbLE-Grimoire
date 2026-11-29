# RaBbLE-NeBuLA-Renderer-Decision.md: Canvas2D or Three.js

```
status: analysis and recommendation S358; Mark decides. Nothing has been migrated.
```

## Is Canvas2D GPU-accelerated?

Usually, not always. Chrome on this machine reports Canvas as hardware accelerated (`chrome://gpu`), through Skia on the GPU; Safari and Chrome on phones normally do the same. Firefox on Linux rasterised it on the CPU: about 11 fps at 3840x2400 against 60 for WebGL (S234, recorded in `nimbus-gl.js`). Either way the **CPU still issues every shape**, so cost grows with the number of shapes. WebGL is always on the GPU where it exists.

## Is Three.js faster on phones?

It depends on where the motion is computed, more than on the library. Measured S358 (Radeon 890M, Chromium; JS ms per frame):

| Test | Canvas2D | GPU |
|---|---|---|
| 4,000 glowing points, positions in the shader (raw WebGL) | 3.9 (sprites) | **0.02** |
| 1,000 same | 1.36 | 0.02 |
| 600 points and 900 strokes, phone-size at DPR 2.6, **objects moved by the CPU** (Three.js) | 0.47 | 0.38 |
| same, 6x CPU throttle | 2.46 | 1.59 |

Three.js used the ordinary way was only about 35 percent cheaper. The large win comes when positions live in the shader.

Our own renderers, phone viewport, DPR 2.6, 6x CPU throttle: nimbus **44 fps**; body, canvas2d, Pocket, graph, starfield and the Three.js Ball all 60. So today the problem is nimbus, not Canvas2D in general.

**Not measured:** a real phone. Throttling slows the CPU only; a phone's GPU and fill rate (DPR 2.6 to 3.5 with additive glow) are the other limit, and heat. Test on Mark's phone before deciding.

## Costs of one Three.js renderer

- Size: three 0.160 is 670 kB, 166 kB gzipped. All of NeBuLA is 131 kB gzipped. The UMD file we load is deprecated; newer versions are ES modules, which can be tree-shaken.
- Contexts: 24 WebGL contexts created on one page, **16 survived** (phones allow fewer). Nine Crew marks with a context each does not scale: one shared context per page is required.
- Text, crisp 1px lines and tiny marks are easier in Canvas2D. Lines need fat-line geometry (NeBuLA already vendors it).
- Pocket and the terminal keep native renderers (rulings 4, 26), so "unified" means one web renderer over one registry.

## Recommendation

Yes, move **scenes** to one GPU renderer, but for the right reason: motion in shaders, one shared context.

1. Keep Canvas2D for still marks and the small body (0.4 ms; nothing to gain).
2. One `NeBuLA.stage`: a single shared WebGL context per page that scenes draw into.
3. Use Three.js (current ES module build) for it, since the Ball and the Body rig already need it.
4. Pilot: rebuild nimbus's field, mesh and grid with positions in the vertex shader. **Gate:** 60 fps at 6x throttle in a phone viewport and on Mark's phone, JS under 2 ms, side by side accepted by Mark. If it fails the gate, stop.
5. Only then retire nimbus and `nimbus-gl.js`. The portal should be built on the stage, not on nimbus.

This settles the open half of ruling 15 (one 2D web backend, Three.js for 3D) and would replace it: Mark's ruling needed.
