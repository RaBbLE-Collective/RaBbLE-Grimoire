# Settings Orbit: layout rework (S356) and proposed additions

## Status of the additions (updated S356)

| # | Addition | State |
|---|---|---|
| 4 | Clock (System) with 12 h / 24 h | BUILT. Clock opens the date/time/zone screen; the 24-hour switch lives on that screen (NVS `clock24`) and drives the face clock and the hour roller. The face long-press stays. |
| 6 | Battery (System), read-only | BUILT. `orbit_battery_text` is pure and host-tested; rate and hours come from `rabble_battery_read` and `rabble_battery_drain` while System is open. |
| 2 | Shake to wake (Sleep & wake) | BUILT as wake only (NVS `shake_wake`, default on): gates the shake that wakes the dark screen in `rabble_motion.c`. The idle chirp is not gated. |
| 3 | Wi-Fi power (Wi-Fi page) | BUILT (NVS `wifi_saver`, default auto = unchanged). Saver makes the voice task's idle pass use the deepest save (`WIFI_PS_MAX_MODEM`) awake and on USB too. A voice turn still sets full power before it starts. Trade: while idle, inbound traffic can wait up to the beacon wake interval, so a beam push, ping or connection check is slower; saves radio power. |
| 5 | Reset trim | HELD, not approved yet. |
| 1 | Face upright | HELD, not approved yet. |
| 9, 10 | Forget all networks, factory reset | HELD (destructive; Mark decides). |

System is now Calibrate, Clock, Battery, About; Sleep & wake has 5 items; the Wi-Fi page has 4. New items use text glyph placeholders ("clk", "bat", "shk", "ps"); Calibrate is decided as a spirit level (tube with a bubble) but wears "cal" until the glyph set is picked.

Status: the layout below is built (RaBbLE-Pocket `firmware/entities/RaBbLE/src/rabble_orbit_logic.c`, host-tested, not flashed). The additions are a proposal only: nothing here is built. Sources read: `core/rabble_core/include/rabble_settings.h` and `rabble_state.h`, `core/rabble_motion/include/rabble_motion.h`, `core/rabble_wifi/include/rabble_wifi.h`, `entities/RaBbLE/rabble_beam/include/rabble_beam.h`, `core/rabble_power` battery header, `rabble_ui.h`, `rabble_clock_screen.c`, `rabble_level_screen.c`.

## 1. Page layout (built)

Home (8, clockwise from the top): Volume, Brightness (value dials, direct), Wi-Fi, sCoRE, Sound, Sleep & wake, Power off (hold 1.0 s, unchanged), System (holds the rest).

| Page | Items |
|---|---|
| Sound | Speaker (toggle), Voice (choice), Mic gain (dial), Tap to talk (toggle) |
| Sleep & wake | Sleep (choice), Off when asleep (choice), Raise to wake, Double tap to wake (toggles) |
| System | Calibrate (opens the level screen), About (7 inert rows) |
| Wi-Fi | Wi-Fi toggle, Networks, Saved (Text for passwords) |
| sCoRE | Test, Reset URL |
| Applets (from the left) | Pomodoro, unchanged |

Stack depth: deepest is Home, Wi-Fi, Networks, Text (4) of ORBIT_STACK 6. The ring layout rules are unchanged (ORBIT_MAX_ITEMS 40, 12-character labels). Back chip text is the page name below it, so chip[] grew from 12 to 16 bytes for "Sleep & wake" (12 characters; the old 12-byte field kept 11).

"Level" is now "Calibrate" (value text "level the tilt sensor"). Why: "Level" reads as a spirit level or a volume level; the item is the one-time IMU calibration (flat readings, upright turn) that tunes how the face stays upright, so the verb says the job and sits well beside About on System. The level screen's own title still says "Level"; rename it to "Calibrate" with the glyph pass if Mark agrees.

## 2. Glyph needs (meaning each glyph should carry; none drawn here)

Current OG_* assignments are kept. Where a shared glyph set is wanted, the meaning to cover:

| Item | Now | Meaning the glyph should carry |
|---|---|---|
| Volume | VOLUME | loudness of output, a speaker with waves |
| Brightness | EYE | screen light level (sun / half-lit disc) |
| Wi-Fi | WIFI | network link |
| sCoRE | text "sC" | the entity's brain/home service; reachable or not |
| Sound | AUDIO | audio as a group: speaker plus mic |
| Sleep & wake | CRESCENT | the sleep cycle: moon, wake implied |
| Power off | POWER | power |
| System | text "..." | the rest/utilities, a gear-like "machine" idea |
| Speaker | AUDIO | speaker on/off |
| Voice | text "Aa" | the entity's speaking voice (a voice/waveform, not letters) |
| Mic gain | text "dB" | microphone sensitivity |
| Tap to talk | AUDIO | a mic button you tap |
| Sleep | CRESCENT | screen goes dark after idle |
| Off when asleep | POWER | full power-off after a long sleep |
| Raise to wake | REFRESH | lifting the device towards the face |
| Double tap to wake | EYE | two taps opening the eye |
| Calibrate | text "cal" (placeholder, NOT the gear) | adjust a sensor to the world: a level bubble or crosshair |
| About | text "i" | information |

Note: Sound and Speaker and Tap to talk all use AUDIO now; the set should give the group its own mark and Tap to talk a mic. Sleep & wake and Sleep share CRESCENT; the set should give the group a moon-over-sun mark.

## 3. Ranked candidate additions (all cheap, honest, built on what the firmware already stores or can do)

1. **Face upright (on/off)**, page System. Turns the self-levelling of the face off so it stays fixed. Code: one NVS u8 in `rabble_settings` (load/persist/notify pattern, add one enum entry), a getter read where `upright_roll()` runs in `rabble_ui.c` (return 0 roll when off). Risk: low; the Orbit and touch frame use the same roll, so the touch mapping must follow (check `rabble_input` uses the same value). Test with orbit_test plus a UI stub.
2. **Shake to chirp (on/off)**, page Sleep & wake (as "Shake to wake" it can also gate waking). Today a shake wakes the screen or chirps with no switch (`rabble_motion.c` ~548). Code: NVS u8, check in the two `s_events` calls. Risk: low; default on keeps behaviour.
3. **Wi-Fi power (Full / Saver)**, page Wi-Fi. `rabble_wifi_power()` and `rabble_wifi_nap()` already exist and are driven only by voice; expose a persisted preference that caps the idle level. Code: NVS u8, one call in the settings listener, a choice item with two options. Risk: low to medium; saver lengthens sCoRE latency, so label honestly ("saver: slower to reach sCoRE").
4. **Clock 12 h / 24 h**, page System (or a Clock item on System). `rabble_ui.c` ~459 formats hour12 for the face clock and the clock screen has both rollers. Code: NVS u8, format switch in two spots. Risk: low.
5. **Level trim reset / fine trim**, page System, next to Calibrate. `rabble_motion_trim()` and `set_trim()` exist and are saved; add a "Reset trim" hold action calling `set_trim(0, true)`. Code: one action item, no storage. Risk: very low; the level screen already does the real work.
6. **Battery details (read-only row)**, page System. `rabble_battery_read` and `rabble_battery_drain` give percent, rate and hours to full/empty; show one inert info item (like About rows). Code: an info item and one formatter, host-testable. Risk: low; data only, no new settings.
7. **Auto-lock the Orbit gesture / edge swipe sensitivity**: skip for now (needs touch work); listed so it is not re-proposed blind.
8. **Chirp/sound cues volume cap ("Quiet hours")**, page Sound: no stored data exists for time rules and the RTC is absent on the 1.75C, so do not build yet.
9. **Forget all Wi-Fi networks**, page Wi-Fi (hold). `rabble_wifi_forget` exists per network; a loop over `rabble_wifi_saved` is a few lines. Risk: destructive: needs the Power off style red 1.0 s hold. Cheap but optional.
10. **Factory reset (hold 2 s)**, page System: NVS erase path exists in `rabble_settings_init`, but erasing also drops Wi-Fi, pairing and the beam token, and Pockets are account-linked (S347 policy). Needs Mark's decision before any build.

Recommended order: 4, 5, 6 (no new state or trivial), then 2, 1, 3. Hold 9 and 10 for a decision.

## 4. Recommended layout after additions

Home stays at 8. System becomes: Calibrate, Reset trim, Clock, Face upright, Battery, About (6, comfortable on the ring). Sleep & wake gains Shake to wake (5). Wi-Fi gains Wi-Fi power (4). Sound stays at 4. No new Home slots, so the dial keeps its 45 degree pitch.

## 5. Needs Mark's decision

- Glyph set first, then the glyph pass; the level screen title ("Level") rename.
- Whether 9 (forget all networks) and 10 (factory reset) are wanted at all.
- Whether "Sleep & wake" should stay one 12-character name (it fits exactly) or shorten to "Sleep/wake".

## Decided (Mark, S356)
- Grouping approved: Home (Volume, Brightness, Wi-Fi, sCoRE, Sound, Sleep & wake, Power off, System). Level is a setting (IMU calibration), lives on System as Calibrate.
- Calibrate glyph: a spirit level, a tube with a bubble. The rest of the glyph set is still open (proposal page: RaBbLE-NeBuLA/examples/glyph-proposal.html).
