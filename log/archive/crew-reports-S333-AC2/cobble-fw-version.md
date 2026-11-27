# CoBbLE fw version
- firmware/version.txt = 0.1.1-dev (IDF v6.0.1 project.cmake:142 reads it as PROJECT_VER; build log "App rabble_pocket version: 0.1.1-dev").
- Before: status JSON "fw" (rabble_setup.c:277, rabble_beam_score.c:356) = esp_app_get_description()->version = git describe (pre-split-25-g7f38bc9). No code change needed.
- release-firmware.py: version optional (defaults to version.txt), warns on mismatch, version_key sort handles -dev (old int() sort would crash).
- Gotcha: build dirs configured before version.txt existed don't reconfigure (Foundling stayed on git describe); touch firmware/CMakeLists.txt once.
- Manifest: 0.1.1 entry (built with git describe app versions) left; 0.1.1-dev sorts below it.
- Companion: portal.js/worker treat version as opaque string, URLs v0.1.1-dev/... fine. No change.
