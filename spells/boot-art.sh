#!/usr/bin/env bash
# =============================================================================
# RaBbLE-Grimoire: boot-art.sh
# The boot pictures (GRUB, Plymouth, login, lock): are they current, redraw them, see them for real.
#
# Usage:
#   bash spells/boot-art.sh check                 older than NeBuLA, Aether, the palette or boot.json? (exit 1 if so)
#   bash spells/boot-art.sh build [--all] [--only plymouth,grub,bg,qml]
#   bash spells/boot-art.sh shots [grub] [plymouth] [login] [lock] [--out DIR]
#   bash spells/boot-art.sh install               the command that puts them on this machine (it needs sudo, so it is yours)
#
# Change what they look like:   RaBbLE-Aether/themes/boot/boot.json (sizes, places, speeds), bootlog.json (the log)
#                               RaBbLE-NeBuLA/src/ui/entity-face.js (the entity; FACE_BOOT is its timeline)
# shots runs the real thing: GRUB and plymouthd in QEMU, the greeter and the lock in a headless sway with its own runtime
# folder. Your session, your lock and your boot are not touched. Pictures go to RaBbLE-BaBbLE/intake/captures/_inbox.
#
# spark ~ grimoire >> boot pictures drawn, checked and seen by one spell // %BOOT_ART%
# =============================================================================
set -euo pipefail
HERE="$(cd "$(dirname "$(readlink -f "${BASH_SOURCE[0]}")")" && pwd)"
ROOT="$(dirname "$(dirname "$HERE")")"
BUILD="$ROOT/RaBbLE-Aether/themes/boot/build.mjs"
cmd="${1:-help}"; shift || true
case "$cmd" in
  check)   exec node "$BUILD" --check ;;
  build)   exec node "$BUILD" "$@" ;;
  shots)   exec python3 "$HERE/lib/boot_shots.py" "$@" ;;
  install) echo "cd $ROOT/RaBbLE-OS && bash apply-aether.sh --boot" ;;
  *)       sed -n '/^# Usage:/,/^# shots/p' "${BASH_SOURCE[0]}" | sed 's/^# \?//' ;;
esac
