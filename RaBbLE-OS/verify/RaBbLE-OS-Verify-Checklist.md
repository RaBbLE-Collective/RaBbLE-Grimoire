# RaBbLE-OS-Verify-Checklist.md — Bootstrap Verification

Run after `layerctl apply all` + `dotctl apply all` + reboot.

## Session

- [ ] SDDM greeter appears (not dropped to TTY)
- [ ] Hyprland session starts — wallpaper visible
- [ ] Waybar renders (clock, battery, network, workspaces)
- [ ] Function keys: volume, brightness, mic-mute (SwayOSD fires)
- [ ] `Super+Space` → Fuzzel launcher opens
- [ ] Kitty opens, RaBbLE palette visible
- [ ] Screenshots: `Print` (region), `Shift+Print` (full)
- [ ] `notify-send "test" "body"` → Mako notification fires
- [ ] Hyprlock triggers after idle or `loginctl lock-session`
- [ ] HDMI hotplug (if second display available)

## Shell

- [ ] ZSH loads with p10k prompt
- [ ] Bash loads with RaBbLE two-line prompt
- [ ] `ll`, `gs`, `rabble`, `rabble-dots` aliases work
- [ ] `fcd`, `fe`, `extract` functions available in ZSH
- [ ] `LS_COLORS`, `FZF_DEFAULT_OPTS`, `BAT_THEME` set

## Idempotency Gate

- [ ] Second `layerctl apply all` changes nothing
- [ ] `layerctl verify all` — all layers report `%STABLE%` or documented exception
- [ ] New failures go to `fix/RaBbLE-OS-KnownIssues.md`

## Episode Landing (final gate)

Release the OS through the Collective release spell, not by hand (superseded S376: the old `git merge --squash RaBbLE/episode-I` flow is retired):

```bash
bash spells/release.sh rc <member> <version>      # dry run until --go; tags the rc on genesis/0.1.x
bash spells/release.sh seal <member> <version>    # tags vX.Y.Z and squashes the tree onto main
bash spells/release.sh check <member> <version>   # main's tree equals the tag
```

See `RaBbLE-Versioning.md` section 4 for the three lines per repo.

→ `verify/RaBbLE-OS-Verify-LayerState.md` — current layer state before running this
→ `verify/RaBbLE-OS-Verify-PowerTesting.md` — power testing after session verified
