# RaBbLE-Pocket-Context-History.md

> History, moved verbatim out of `RaBbLE-Pocket/CONTEXT.md` in S364 (it said Wi-Fi and voice were not started; both ship). Nothing here is current: names, paths and phases are as they were. Current state: the member's `CONTEXT.md` and `registry/epochs/current.epoch.yml`.

---

# CONTEXT.md — RaBbLE-Pocket Current State

```
epoch: 0 | project: RaBbLE-Pocket | status: v1-firmware-verified | release_track: independent
```

## What We Are Building

AI companion pendant/wearable device, phone-tethered, wake-word driven. Phone is the dispatch hub — the pendant does local wake-word/VAD only; response generation runs on-phone or via RaBbLE-sCoRE.

## Current Status

v1 custom firmware built and verified end to end on real hardware (2026-08-08): idle face (twin eyes/portals, time, battery %), native LVGL boot animation, touch-driven date/time settings with RTC persistence, and a two-tier power state machine (click-to-sleep, click-to-wake, 45s auto power-gate, single-click cold wake). See `firmware/CONTEXT.md` for slice-level detail and `../RaBbLE-Grimoire/RaBbLE-Pocket/RaBbLE-Pocket-V1-Firmware-Plan.md` for the full build history. Wake-word/BLE/WiFi are not yet started — that's the next major push.

## Active Work — Epoch 0 Scaffold

- [x] SDK decision: ESP-IDF over Arduino — [ADR](planning/decisions/2026-08-07-esp-idf-over-arduino.md)
- [x] Set up ESP-IDF toolchain (v5.5.4) + build target for the -B board
- [x] Validate mic, display, IMU, touch via Waveshare demo firmware before writing custom BSP
- [x] Scaffold `firmware/` BSP structure (`rabble_hal.h` + `bsp_waveshare_175b.c`)
- [x] v1 firmware: idle/boot/settings screens + two-tier sleep/wake — [ADR](planning/decisions/2026-08-08-two-tier-sleep.md)
- [ ] Decide wake-word engine (ESP-SR vs. porting VIT concepts) — logged as ADR
- [ ] Decide BLE audio codec/chunking protocol
- [ ] iOS companion app build-toolchain decision (cloud CI vs. used M1 Air) — logged as ADR

## What Good Looks Like

Board flashes a custom (non-demo) firmware build; wake-word triggers a state-machine transition visible on the AMOLED; BLE link to a companion app scaffold is provisioned and holds.

## What To Avoid

- Don't hand-port NXP VIT to ESP32 — treat ESP-SR as its own decision, VIT experience carries forward conceptually only
- Don't build the 1.75C aluminum BSP before the -B board is stable (same family, different peripherals — deferred until it arrives)
- Don't design the custom PCB path (RT700, USB host radio) yet — v2/v3 territory, tracked but not active

## Immediate Priorities

1. Decide + prototype the wake-word engine (ESP-SR vs. VIT concepts) — next major slice after v1
2. BLE GATT service scaffold + audio codec/chunking decision
3. iOS companion app build-toolchain decision

Full hardware inventory, architecture, and open questions: `../RaBbLE-Grimoire/RaBbLE-Pocket/`
