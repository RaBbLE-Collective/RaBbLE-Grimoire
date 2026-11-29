# RaBbLE-Pocket reference

> Moved verbatim from the RaBbLE-Pocket README in S372, when READMEs were cut to overview, quickstart and doc map. Content below was **not re-audited** during the move: check a command or version against the code before relying on it.

## Repo Layout

| Path | What |
|---|---|
| `firmware/` | The gadget firmware (ESP-IDF v6.0.1, pinned in `firmware/.esp-idf-version`) |
| `third_party/` | Waveshare vendor tree and reference material |
| `sim/` | Host renderer: look at the face, Orbit and transitions before flashing |
| `hardware/` | CAD for the battery backplate |
| `ops/` | `build-flash.sh`, `esp-idf-select.sh` |
| `planning/` | Specs and decisions |
| `companion-app/` | Placeholder for a future phone app (nothing built) |

## Provenance and attribution

- **Origin.** The first gadget firmware (October 2026) started from Meta's [Muse Gadget SDK](https://github.com/facebookincubator/muse-gadget-sdk) (Apache-2.0, Copyright Meta Platforms) as a base for board bring-up, audio, Wi-Fi and the settings screens. The RaBbLE entity, its renderer (`nebula_lite`), the sCoRE beam client, the notes and capture stores, the clock, motion and Pomodoro applets, the Orbit settings dial and the product design are RaBbLE's own and pre-date or were never part of that SDK.
- **Replacement.** Between 2026-10-16 and 2026-10-25 every module that had descended from the SDK was rewritten as an independent RaBbLE implementation, from written behaviour descriptions and without copying SDK source. An independent provenance audit was carried out; the evidence is available on request (see [Provenance](https://github.com/RaBbLE-Collective/RaBbLE-Grimoire/blob/main/RaBbLE-Pocket/RaBbLE-Pocket-Provenance.md)).
- **What that does and does not show.** The function bodies were rewritten, but a small set of header interfaces still follow the corresponding SDK headers. Those headers carry Meta's Copyright line and Apache-2.0 notice, are listed in `firmware/NOTICE`, and the license text is in `firmware/LICENSE-APACHE`. This is a statement of provenance, not a legal opinion. The rewriting was done by AI agents, whose training data may include the public SDK; the SDK copy used for the verbatim-overlap check has since been deleted.
- **History.** Earlier git history contains the Meta-derived files with their Apache-2.0 notices and `LICENSE-APACHE` intact; the rewrite replaced them one module at a time (the last full-file removal is `97312a3`). That history is kept deliberately: it is the record of what was replaced and when.
- **Not used.** The SDK's Jollybot avatar and Muse service code (pairing, token, realtime voice) were never part of this firmware.
- **Third-party at build time.** ESP-IDF components, the Waveshare board package and esp_websocket_client (Apache-2.0), LVGL, cJSON and joltwallet/littlefs (MIT) and others are fetched as managed components and are not redistributed here; see `firmware/NOTICE`. The CO5300 panel init values come from Waveshare's Apache-2.0 board package (functional register data).

---

RaBbLE, RaBbLE Pocket and the RaBbLE entity are trademarks of The RaBbLE Collective. Code is source-available under the RaBbLE Sovereign Accord (see `LICENSE`).
