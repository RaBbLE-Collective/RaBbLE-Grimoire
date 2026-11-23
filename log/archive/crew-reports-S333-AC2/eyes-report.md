# rabble-eyes report (CoBbLE, S334)
Commits: RaBbLE-OS 12867d8 (tool, tests, eyes-deny.conf); RaBbLE-Grimoire ef41035 (RaBbLE-OS-Eyes.md + INDEX line). Not pushed.
Verified live on niri 26.04: list (text+json), shot by id, probe (static window -> "unchanged"), ambiguity error, no-match error, --fresh refusal on visible window, clipboard restore (known text before == after; empty clipboard stays empty). Unit tests: 11 pass (python3 RaBbLE-OS/spells/test-rabble-eyes.py).
Not verified: live denied-window shot (no denied window open; covered by unit test), --fresh execution (never run live), whole Hyprland backend.
Findings: niri 26.04 tile_pos_in_workspace_view is null even for focused window, so visible = on active workspace (conservative). wl-copy daemonises and hung subprocess capture; fixed with detached runner. wl-copy sets one MIME type, so rich clipboards restore as text only (reported). niri set-window-width "+1"/"-1" arg parsing untested.
Hyprland open question: no known way to map hyprctl client to ext-foreign-toplevel identifier; fallback grim -g geometry (visible only).
