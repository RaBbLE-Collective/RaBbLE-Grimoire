# RaBbLE-OS-Roadmap.md — Episode Map & Work Queue

```
transcribe ~ grimoire >> roadmap consolidated // %S34%
```

**Status (S376, 2026-11-29):** Genesis `0.1.x`. Milestone (`registry/current.version.yml`): bootstrap and Kickstart paths documented and tested; by Exodus (`0.2.x`), an actual installer. Released: OS `v0.1.0` is squashed onto `main` (`9aca3b0`, S373; record `registry/releases/v0.1.0.yml`), tag `v0.1.0` on `9d70059`. Evidence for this reconciliation: 108 commits on `new-horizons` since 2026-09-26 and the session log entries S236 to S376. Still open: F1 (firstboot not re-verified), F2 and F5 (pending), and the F4 session gate (no logged run).

## Shipped since 2026-09-26

- **Native themes moved out:** GTK, Qt, KDE, Kvantum, Waybar, Kitty, Mako, Fuzzel, swayOSD, yazi, SDDM, Plymouth and GRUB now live in `RaBbLE-Aether/themes`, one `install.sh`, run by `apply-aether.sh` and `dotctl apply aether` (`50293e3`, S359). Palette read from data: `b055f21`, `e165ccc`, `5f6c59d` (S358).
- **Boot art:** Deck GRUB with fonts that match, hidden 3 s timeout kept by Mark's ruling (`b3a1b1d`, S360; S362). Plymouth picks `rabble-static` through `rabble_plymouth_theme` (`ebac999`, S367). All drawn by NeBuLA through `boot-art.sh`. Checked in QEMU at 4K. No hardware boot is logged.
- **Greeter and lock:** one QML login picture, a session picker (`74d0a1e`, S328), and a greeter retry for the Plymouth DRM race (`961e441`, S362). Lock is Quickshell with hyprlock behind it, and `rabble-lock` falls back to hyprlock (`b3a1b1d`, S360).
- **display manager `rdisplay`:** layout CLI, native GTK4 editor, layer-shell overlay, hotplug drift daemon (`0f40e83` to `a97df61`, S246, 2026-10-13). Mark: "this is a working V1."
- **niri session:** trial session with an Aether config (`37b6296`, S328), usability fixes (`73dc626`, S329). CONTEXT.md lists niri as the session in use (S364).
- **Render on the iGPU:** `rabble-shell` (lock, idle, dpms, render-GPU pick) and `rabble-gpu` (`e58305f`, S330). The NVIDIA node is ignored by niri and Hyprland (`658f561`, `a28c4f3`, S331 to S332).
- **Idle dGPU suspends:** after re-login the dGPU sat `suspended` with no holder (S332). Waybar GPU glyphs follow power state (`adf499a`, `05bdaa0`). Bench tools: `bench/idle.py` (`847b30d`), `bench/dgpu-watch.sh` (`6a25ae3`).
- **Hyprland pinned:** 0.57.2 in the versionlock (`c7db2a6`, S328). Lua config and layer rules repaired (`340114d`, S328).
- **ProArt power stack:** asusd only, tuned masked on the ProArt and kept for the generic profile, AC pins (`35b1953`, S245). AC PL 28/40/40 W (`140e081`, S338).
- **Installer path:** the KS is a template baked into a branded ISO through `build-iso.sh`, and `%post` runs Bootstrap in the installer (`e753a54`, S236). Bare-metal network and firstboot self-heal (`e7927c7`, `9e4c06e`, S237). The S238 bare-metal retry still needed manual help.
- **Release and docs:** v0.1.0 squashed onto `main` (`9aca3b0`, S373). READMEs in RaBbLE's voice (`8dbd828`) with Aether pills (`474db51`, S374).

## Now / Next (S376)

- **Working toward:** the Genesis 0.1.x milestone above, and the Exodus installer after it (both from `registry/current.version.yml`).
- **Open blockers that name OS** (`log/BLOCKERS.md`): B-09 (Lemonade on the ProArt and NPU, "not blocking"); B-11 (Cetus3D WiFi, needs a one-time Windows handshake, `RaBbLE-OS/hardware/RaBbLE-OS-Hardware-Cetus3D-MK2.md`); B-15 (ProArt role on the non-ProArt desktop, fix landed `79e1767` and `08bf5a1`, verify with an Ansible `--check`).

## Episode 1 — Genesis · RaBbLE-OS Developer Preview `[IN PROGRESS]`

> **Posture (decided S109):** OS ships in Episode 1 (Genesis, `0.1.x`) as a labeled **Developer Preview**
> — *"enter at your own risk, unstable vibes."* It does **not** hold back the Collective
> lockstep; full reproducible polish bakes toward **Episode 2 (Exodus)**, where the body
> becomes reliable. Canon: `registry/current.version.yml` (`exit_condition`,
> `episode_coherence_policy`, OS `focus` block).
>
> **Audience:** a Linux + tiling-WM-literate user willing to tolerate quirks.
> **The bar is the generic x86_64 / VM-verified path.** Mark's ProArt-specific hardware
> work (NVIDIA / asusctl / XDNA2) is a **separate profile track**, NOT part of the
> universal preview bar — a cohort member runs OS on their own hardware.

**Branch:** `new-horizons` (dev) → `genesis/0.1.x` (the Episode line, see `RaBbLE-Versioning.md` section 4) (superseded S376: was `RaBbLE-OS-New-Horizons` → `RaBbLE/episode-I`)

### The Preview Bar — definition of "ready to ship the preview"

**FLOOR — all must be TRUE before the preview goes out (a stranger touches this):**
- [ ] **F1 · Install works (generic x86_64).** KS → Anaconda → reboot → firstboot → SDDM, VM-verified on `generic_x64`. (Phase 5 gate; firstboot currently unverified.) S376: still open. The KS was rebuilt into the ISO (`e753a54`, S236); the bare-metal retry still needed manual help (S238).
- [~] **F2 · Recovery without a dead-end.** Emergency/rescue reachable *without* unlocking root: `SYSTEMD_SULOGIN_FORCE=1` drop-in on `emergency.service` + `rescue.service` (keeps Fedora's locked-root posture — root password rejected as legacy). Ship a `rd.break` + live-USB recovery doc. Document the physical-access trade-off honestly; LUKS is the real mitigation (EP2). — **Mechanism implemented S109** (`core/tasks/recovery.yml`, commit `aaf87b9`); recovery doc = the F5 sheet; pending VM verify.
- [ ] **F3 · No hard boot dependency can brick.** fstab `nofail` enforced (S41, `virtualization/fstab-safety.yml`); audit for any other hard deps.
- [ ] **F4 · Boots to graphical, core surfaces live.** Verify-Checklist *Session* section passes on generic_x64 (Hyprland · Waybar · Kitty · Fuzzel · Mako · swayOSD).
- [~] **F5 · "Known Rough Edges" sheet ships with the OS.** The label is the product — the "enter at your own risk" honesty contract. — **Drafted S109:** `RaBbLE-OS-KnownRoughEdges.md`; pending a ship-path into the install image (MOTD / welcome doc / ISO bundle).

**HARDEN — daily-driver quirks; fix the cheap ones, document the rest:**
- [ ] Hyprland `windowrules`/`workspaces` v0.54 migration (mechanical `windowrulev2`→`windowrule` rename). superseded (S376): the Hyprland config is Lua now (hyprconf2lua, S223; rules repaired in `340114d` and `f7e3e42`, S328 and S237), pinned at 0.57.2 (`c7db2a6`, S328).
- [ ] hypridle stability + idle-sign-out-during-video bug (`ISSUES.md`). Partly addressed: one idle chain for both compositors (`e58305f`, S330) and suspend only from the active session (`658f561`, S331). The video sign-out is not re-tested in the log.
- [ ] File managers: wire Yazi + polish Dolphin theming/integration (both installed — polish, not missing)
- [ ] Wallpaper Ansible-managed (kill the manual `hyprpaper.conf` step). Partly (`69f9a03`, S237): `monitor="*"` instead of hardcoded outputs; still a hand-edited conf.
- [ ] ZSH XRT prompt artifact
- [ ] Confirm all Fn keys wired now that swayOSD landed (S108)

**DEFER → Episode 2 (Exodus) — document as rough, don't fix for the preview:**
Firefox / GTK / Kvantum / Qt theming parity · boot-chain cosmetic polish (GRUB 4K font, Plymouth palette) · custom live ISO (Tier 2) · Quickshell · hyprbar / master layout · cinematic entity boot · bootable-snapshot rollback (grub-btrfs unavailable on F43) · Mark-hardware profile (NVIDIA / asusctl / XDNA2 — separate track).

### Dev Flow — Hardening Protocol

The loop that turns daily quirks into bounded scope. Lightweight for EP1; the
heavyweight **ticket tracking + feature-scope breakdown is a post-EP1, possibly
Collective-wide effort** (see Episode 2 notes) — do not build it into EP1.

1. **Capture (point-of-pain):** log the moment you hit it — `ISSUES.md` (capture path fixed S109). Append-only, one line, atomic. *(TODO: `rabble-gripe`/`-bug`/`-wish` alias for frictionless capture — empty ISSUES.md after a month of daily-driving was a capture-friction failure, not a quirk-free month.)*
2. **Triage (weekly sweep):** tag each entry **FLOOR / HARDEN / DEFER** against the Preview Bar; promote actionable items → KnownIssues or a Bar line; DEFER → EP2 backlog. Empty ISSUES.md after.
3. **Bar-check (gate):** before any "OS EP1 ready" claim, run the **Preview FLOOR gate** — `verify/RaBbLE-OS-Verify-PreviewFloor.md` (the F1/F2/F4 VM runbook + F3 audit) — on a clean `generic_x64` VM. FLOOR all-green + F5 sheet shipped = the preview ships.

**Multisession discipline (known pain):** concurrent agent sessions clobber shared
logs (SESSION-LOG, ISSUES, KnownIssues) and the git index. Until the post-EP1
tracking rework lands: capture is **append-only** (per-session dated blocks — never
edit another session's region); commit with `--force-with-lease`; treat shared-region
edits as tread-carefully. Tracked for the post-EP1 ticketing redesign.

### Plots (legacy framing — fold into the Bar above)

**Plot A — Substrate:** Ansible layers 0–4 functional on clean Fedora 43. Control plane operational.
**Plot B — Theme:** Shell stack, Kitty, Fuzzel, Mako, hypridle/lock, boot chain palette-continuous.
**Plot C — Installer:** KS on Fedora netinstall (Tier 1), custom live ISO (Tier 2 north star).

### Underlying Work Queue — Phases (the granular tasks that satisfy the Bar)

**Phase 1 — Boot into a DE:**
- [x] `core/packages` → DNF install all `layer: core` manifest entries (~20 pkgs)
- [x] `boot/plymouth/packages` → `plymouth`, `plymouth-plugin-script`
- [x] `boot/session_manager/packages` → `sddm` + enable service + graphical.target
- [x] New `desktop/fonts` role → JetBrains Mono, Font Awesome, Noto (before compositor)
- Done when: SDDM greeter appears on fresh Fedora Everything install

**Phase 2 — Themed boot + browser:**
- [ ] `boot/plymouth/config` → RaBbLE theme + `plymouth-set-default-theme` + dracut. Partly (S367, `ebac999`): the theme is Aether's `rabble-static`, picked by `rabble_plymouth_theme`. No hardware boot is logged.
- [ ] `boot/session_manager/config` → SDDM QML theme + Wayland conf + hyprland.desktop. Partly (S360, S362, `961e441`): one QML login picture in Aether's themes, with the greeter retry. Not logged on hardware.
- [x] `boot/grub2` → 4K font, remove bg image, `fbcon=font:TER16x32`. DONE (S360, `b3a1b1d`): Deck theme with matching fonts, checked in QEMU at 4K. Console font is ter-v32b 16x32 (S362). Not checked on hardware.
- [x] `apps/browsers` → `firefox`. DONE: Firefox bundle with Aether `chrome/*.css` (`2028ff0`, S236), themed (`212495f`, S364).
- Done when: full boot chain themed, Firefox available

**Phase 3 — Hardware + theming:**
- [x] `hardware/.../asusctl+asusd` → COPR + DNF + service enable. DONE (S245, `35b1953`): asusd is the ProArt power stack; AC PL 28/40/40 W (`140e081`, S338).
- [x] `hardware/.../tuned` → install + enable + profile. DONE for generic_x64 (S245). Masked on the ProArt.
- [ ] New `desktop/theme` role → Kvantum, qt5ct/qt6ct, GTK CSS, papirus icons. superseded (S359, `50293e3`): the theme lives in `RaBbLE-Aether/themes`; the OS side is the `aether` bundle and the role that runs Aether's installer.
- [ ] `layer/bluetooth` → bluez, blueman
- [ ] `layer/flatpak` → flatpak + Flathub

**Phase 4 — Installer: `[WORKING — S37]`**
- [x] `RaBbLE-OS.ks` — Tier 1 KS (autopart VM default, drop clearpart/autopart for interactive)
- [x] `spells/generate-kickstart.py` — manifest → `%packages` (COPR/rpmfusion excluded, --platform flag)
- [x] `--unattended` Bootstrap flag + `--inventory` override
- [x] `ansible/inventory/vm.hosts.yml` — generic_x64 localhost inventory for VM use
- [x] `vmctl cast-ks` — automated KS install via `--initrd-inject` (no HTTP server)
- [x] `url --mirrorlist` in KS — netinstall package source (hardcoded fedora-44/x86_64)
- [x] `reboot` directive — VM auto-reboots into installed OS after KS completes
- [x] Firstboot systemd service — runs Bootstrap with `base,boot` tags on first boot
- [x] `spells/diagnose-vm-net.sh` — network diagnostic for VM troubleshooting
- Done when: KS boot → Anaconda → reboot → firstboot service → SDDM
- **Status:** KS install completes, VM reboots, firstboot pending verification. S376: the bare-metal path changed in S236 to S237 (`e753a54`, `e7927c7`, `9e4c06e`); firstboot is still not re-verified on generic_x64.

**Phase 4B — KS-owns-packages refactor:**
- [ ] Update `generate-kickstart.py` to emit `repo` directives for COPR/rpmfusion sources
- [ ] Stop filtering COPR/rpmfusion packages out of `%packages` — Anaconda handles them with `repo` directives
- [ ] Move all package installation into KS `%packages` (manifest.yml stays single source of truth)
- [ ] Ansible firstboot becomes config-only (services, dotfiles, themes) — no package downloads
- [ ] Lighter, faster firstboot: no network-dependent package installs, less likely to fail
- [ ] Replace `@core` with full generated `%packages` from manifest
- Done when: KS installs everything, Ansible only configures

**Phase 5 — Reproducibility gate:**
- [ ] Fresh Fedora Everything → KS → reboot → all acceptance criteria pass
- [ ] VM smoke test (generic_x64) — firstboot → SDDM greeter
- [ ] Idempotency: second `layerctl apply all` changes nothing

**Phase 6 — Custom live ISO (Tier 2 north star):**
- [ ] `RaBbLE-OS-LiveISO.ks` — live session KS (different from install KS)
- [ ] `installer/live-config/` — branding, theme assets for live environment
- [ ] `spells/build-iso.sh` — `lorax`/`livemedia-creator` wrapper
- [ ] Boot RaBbLE-themed Hyprland live session → partition → run `rabble-install`

### Assembly (porting New Horizons → episode-I) (superseded S376: the `episode-I` branch is retired; Episode lines are `genesis/0.1.x`, see `RaBbLE-Versioning.md`)

Strategy: `git checkout RaBbLE-OS-New-Horizons -- <paths>` — no cherry-pick.
Do NOT port: `nvidia.yml`, `supergfx.yml`, hardware handlers (stay in `fix/proart-nvidia`).

```bash
# Package 1 — control-plane
git checkout RaBbLE-OS-New-Horizons -- RaBbLE-OS-dotctl.sh .gitignore README.md

# Package 2 — ansible-roles
git checkout RaBbLE-OS-New-Horizons -- \
  ansible/inventory/group_vars/all.yml \
  ansible/roles/boot/session_manager/handlers/main.yml \
  ansible/roles/boot/session_manager/tasks/config.yml \
  ansible/roles/desktop/hyprland/tasks/config.yml \
  ansible/roles/desktop/hyprland/vars/main.yml \
  ansible/roles/desktop/shell/zsh/tasks/packages.yml \
  ansible/roles/desktop/swayosd/tasks/service.yml \
  ansible/roles/desktop/terminal/tasks/packages.yml \
  ansible/roles/desktop/waybar/vars/main.yml \
  ansible/roles/desktop/wayland/vars/main.yml

# Package 3 — config
git checkout RaBbLE-OS-New-Horizons -- \
  config/hypr/ config/kitty/ config/fuzzel/ config/mako/ config/shell/ \
  config/systemd/ config/wallpapers/
```

After Episode 1 lands on main: `git rebase main` on New Horizons. (superseded S376: Genesis is released on `main`; releases are cut with `spells/release.sh`, not by hand.)

---

## fix/* Branches

| Branch | Goal | State |
|--------|------|-------|
| `fix/proart-nvidia` | NVIDIA RTX 4060 Optimus stable — **iGPU-only Hyprland + dGPU on-demand** (see Hardware-Reliability cluster) | %HIGH_ENTROPY% (S376: iGPU render and idle dGPU suspend done in `e58305f`, `a28c4f3`, S330 to S332; ProArt-specific work still open) |
| `fix/boot-chain` | GRUB/Plymouth/SDDM themed at 4K + Plymouth DRM-handoff black-screen | %COOKING% (S376: GRUB, greeter, lock and Plymouth drawn in Aether and NeBuLA, S360 to S367; the DRM black-screen is not logged as fixed) |
| `fix/suspend-resume` | s2idle reliable + **idle/suspend battery-in-bag loop** | %COOKING% |
| `fix/xdna2-npu` | XDNA2 NPU via XRT | %DORMANT% |

---

## Backlog Triage — S140 (Mark's issue/idea sweep)

Captured from a daily-driving issue/idea dump and bucketed against the Preview Bar.
**Hardware-Reliability is a ProArt-profile track (Mark's hardware), NOT the generic
x86_64 preview bar** — it does not gate the EP1 preview. Boot-chain detail lives in
`fix/RaBbLE-OS-KnownIssues.md`; this is the index.

### Landed (S140)
- **[x] Wallpaper → `RaBbLE_WP.PNG`.** `hyprpaper.conf` pointed at the stale `wallpaper.png`; repointed + deployed + verified live. *(The HARDEN item "Wallpaper Ansible-managed — kill the manual hyprpaper.conf step" still stands — it's still a hand-edited conf.)*
- **[x] Audio: Waybar popup, not a full tile.** `pulseaudio` left-click now toggles a compact floating mixer (`scripts/audio-popup.sh`: pavucontrol floated/sized 480×600/anchored top-right imperatively — Hyprland ignores a `move` windowrule for this GTK float). Scroll + right-click route through **swayOSD** for the themed OSD "linear feel." Optional later: swap pavucontrol → `pwvucontrol` (PipeWire-native).
- **[x] fcc working.** `claude-free` errored because the proxy was up but had no provider key — *and* the example/spell used the wrong var name (`NVIDIA_API_KEY`; upstream free-claude-code reads `NVIDIA_NIM_API_KEY`). Fixed: renamed the fcc layer to `NVIDIA_NIM_API_KEY` across `fcc.env.example` + `fcc-ctl.sh` + layer doc, registered the NIM key (from sCoRE `.env`), smoke-tested HTTP 200 streaming from `nvidia/llama-3.1-nemotron-nano-8b-v1`. `fcc-ctl status` prints a routing-readiness verdict. *(sCoRE renamed to `NVIDIA_NIM_API_KEY` too — `llm.py` + `.env` + docs; not yet pushed, and prod has no NVIDIA key set so `nvidia_nim` is dormant there.)*
- **[x] `claude-free` logout bug.** Launcher set `ANTHROPIC_API_KEY` against the shared `~/.claude` profile → flipped it to api-key auth and logged the paid OAuth session out. Fixed: isolated `CLAUDE_CONFIG_DIR=~/.claude-free` (+ `force: true` redeploy), with memories/instructions shared in via symlink (`CLAUDE.md`, `commands`, `projects`) so the free profile keeps context but never touches auth. **Needs `layerctl apply ai-harnesses` + a login-safe test.**

### A · Bounded wins (HARDEN)
- **AI-harness layer refinement** via layerctl/dotctl — ongoing (S138 added runtime/monitoring/virtualization layers; dotctl wired into `layerctl dotfiles`). Continue: default-config coverage, harness skip-behavior audit.
- **Free-models / fcc usage tracker in Waybar.** The Claude/Codex/Antigravity(Gemini) meters already ship (`custom/llm-*` → `score-glyph-stream.sh`). New piece = a `custom/llm-free` meter for fcc-routed free models. **Depends on fcc exposing per-provider request/usage data** (admin API at `:8082/admin`) — scope the data source first.

### B · Hardware-Reliability cluster — `fix/proart-nvidia` + `fix/suspend-resume` (ProArt profile, NOT preview bar)
- **iGPU-only Hyprland.** Compositor always on AMD iGPU (never laggy); NVIDIA dGPU used only via PRIME render-offload for specific apps/tasks. DONE for the compositor (S330 to S332, `e58305f`, `a28c4f3`): niri and Hyprland render on the AMD iGPU and ignore the idle NVIDIA node. The per-app `rabble-offload` is not built (S330).
- **dGPU power discipline.** Heavily deprioritize NVIDIA on battery; **suspend the dGPU** in power-saver / low-energy mode. Partly: the idle dGPU suspends (S332, verified after re-login). Power-saver suspension is not verified.
- **Power/battery consistency** + a clear **"is the dGPU active"** indicator (Waybar). DONE (`adf499a`, `05bdaa0`, S330 to S332): GPU glyphs coloured by power state.
- **NVIDIA HDMI output** on ProArt P16 — must keep working **on battery**.
- **Idle/suspend loop** so it doesn't drain in the bag (s2idle reliability). Partly (S330 to S331, `658f561`): suspend only from the active session. The battery-in-bag loop is not re-measured.

### C · Boot-chain polish (mostly EP2 / `fix/boot-chain`; detail in KnownIssues)
- **Plymouth black-screen hiccup** — screen blanks mid-boot; DRM handoff confirmed as the cause. **Already tracked with a defined fix** in KnownIssues ("Plymouth — black flash / NVIDIA DRM reset mid-boot": NVIDIA akmod loads mid-boot → DRM reset; fix = defer NVIDIA modules from initramfs, load at `graphical.target`). Unimplemented — belongs to the Hardware-Reliability cluster (dGPU on-demand) since deferring NVIDIA also serves iGPU-only boot.
- **Themed lock screen (hyprlock) + login (SDDM)** to complete the vibe. superseded (S360, `b3a1b1d`): the lock is Quickshell with hyprlock as the fallback, and the login is one QML picture in Aether's themes.
- **Themed GRUB** (4K font + color-only theme) — already documented in KnownIssues; folds into the "GRUB theming + USB-boot-from-GRUB" work-package. DONE (S360, `b3a1b1d`): the Deck, checked in QEMU at 4K.

### D · Theming — needs a deterministic plan, NOT trial-and-error (token sink)
- **Dolphin readability** — default text must be white, no grey. Current loop is too trial-and-error (major token spend, little success). **Next step: write a deterministic kdeglobals-driven theming plan** (build on the S126 finding that KDE view/palette text comes from `~/.config/kdeglobals`, not Kvantum) before spending more tokens. Don't iterate blind.

### E · Strategic initiatives
- **Fedora 44 upgrade + backup/archive** — **near-term (decided S140).** First step: a backup/archive checklist covering RaBbLE-Collective + all of RaBbLE-OS before upgrading. → `ops/RaBbLE-OS-Fedora44-Upgrade.md`.
- **Aether-themed Gnome DE — promoted to first-class firstboot DE (2026-09, was exploratory R&D since S140).** Ships by default on fresh KS installs (`RaBbLE-OS.ks` firstboot: `RABBLE_TAGS=...,gnome` + `RABBLE_EXTRA_VARS=rabble_enable_gnome_desktop=true`) as a genuinely mouse/GUI-driven desktop and a solid fallback when Hyprland misbehaves — no longer just a theming testbed, though that goal stands too (semi-uniform feel between Hyprland and Gnome; harvest what Gnome does well back into Hyprland; feed bucket D, don't fork it). Still opt-in for `layerctl apply all`/`upgrade` on an already-installed system — see → `desktop/RaBbLE-OS-Desktop-Gnome.md`. **Accepted cost:** larger fresh-install footprint + ongoing dual-DE theming parity tax (see that doc). Pending: VM verification pass covering the firstboot-included path, not just manual `layerctl apply gnome` (F1-style boot/session-picker/regression checklist in that doc) — should fold into the F4 preview-bar gate below once verified.
- **`layerctl` dynamic recipe discovery — idea, not scoped (raised S205).** S336 (`ab9bdd7`) added a `layers.conf` registry and system detection; the discovery itself is not built. Mark wants `layerctl` to auto-discover layers/recipes from `ansible/roles/` instead of the hand-maintained `LAYER_NAMES`/`LAYER_ORDER` associative arrays, and eventually serve optional RaBbLE-OS-optimized apps package-manager-style (browse/install curated recipes beyond the base layer set). No design yet — surface this if `layerctl.sh` comes up for a rework.
- **Custom GUI installer — idea, not scoped (raised 2026-09).** Mark wants his own GUI installer eventually: pick which DE(s) to install and which optional layers/extras, plus a custom account name (not fixed to `rabble`). The username part needs real engineering when it starts: `%post` and the firstboot systemd unit currently hardcode `rabble` throughout (sudoers grant, clone ownership, `User=`/`WorkingDirectory=`/`ConditionPathExists=`) even though Ansible itself already parameterizes this correctly via `rabble_user`/`rabble_home`. Fix path: detect whichever username actually got created (`getent passwd 1000`) in `%post` and template those pieces off it instead of the literal string. No design yet — surface this if kickstart/installer work comes up again.
- **Theatrical entity-guided installer — idea, not scoped (raised 2026-09, extends the GUI installer idea above).** RaBbLE greets the user from the very first boot, not after — same opening animation as the OS itself (Plymouth's `rabble-aether.script` entity-convergence animation is built from the same `Boot.html`/NeBuLA pipeline used everywhere else, so this is the same asset one boot earlier, not a new one). Entity narrates and Q&A's the user through the guided choices (DE, extras, username, etc.) conversationally rather than a bare form. **Disk partitioning explicitly NOT reimplemented:** entity explains what's about to happen and why (existing OSes detected, free space, what shrinking means) then hands off to GParted's/`parted`'s own proven UI for the actual manipulation, resuming afterward — narrate, don't execute, for the one step with real data-loss stakes. Architecturally this is Tier 2 (custom live ISO, not netinstall+KS) — a themed wizard whose only output is a generated `ks.cfg` handed to Anaconda running headless underneath, same "thin chooser, Anaconda does the real work" split as the KS-hand-editing this session already does manually. Materially bigger than EP1 preview scope — an EP2/Exodus-scale initiative. No design yet.

---

## Episode 2 — Exodus `[PENDING]`

Polished desktop: cinematic entity boot, Kvantum/GTK theming, master layout, hyprbar, UX polish.
The body becomes reliable — everything the EP1 preview deferred. Full item list branches
from New Horizons after Episode 1 lands.

**Roadmap-tightening initiative (post-EP1, possibly Collective-wide):**
- **Ticket tracking + proper feature-scope breakdown** across members — replaces the
  lightweight ISSUES.md/KnownIssues capture loop. Fixes the multisession log-clobber pain.
- **Registry reframe: epoch → episode/echo.** `registry/current.version.yml` is, in
  practice, an *episode* tracker wearing an epoch name (every live field — `episode_pending`,
  `exit_condition`, per-member `focus`, `version_next` — is episode-grained; Epoch 0 is a
  static wrapper). Recenter on episode→echo (rename path + `current.episode.yml`); a systemic
  change touching `spells/status.sh`, `sync-grimoire`, and manifests — do it in one pass with
  the ticketing work, not piecemeal. (Surfaced S109.) (superseded S376: the version scheme is now Echo.Episode.Iteration and the position file is `registry/current.version.yml`, see `RaBbLE-Versioning.md`; the `current.episode.yml` rename was not done.)

## Episode 3 — The Entity Wakes `[FUTURE]`

AI stack: Ollama local inference, MCP servers, Quickshell replaces Waybar.
Spec in `DistilledNonZense.md` § VII.

**Candidate:** Agentic app builder in the OS — [injn.ai](https://injn.ai/). Lets the
substrate generate/assemble apps on demand, aligned with the AI-stack theme. Study
fit alongside Ollama/MCP. (Surfaced from `BaBbLE.scratch`, 2026-06-02.)

**Candidate:** Screenshot agent with context awareness and visual capabilities — understands
what's on screen and can act on captures visually, not just file/edit/discard. Raised as a
"maybe in the future" aside while reworking the screenshot flow (S206, see
`layers/RaBbLE-OS-Layer-Containers.md` sibling doc `RaBbLE-Agent/RaBbLE-Captures-System.md`
for the current non-agentic swappy-based flow). Not scoped, not started.

→ `RaBbLE-OS-AgentGuide.md` — directory map and navigation by task
→ `fix/RaBbLE-OS-KnownIssues.md` — active blockers per layer
→ `verify/RaBbLE-OS-Verify-Checklist.md` — post-phase verification gate
