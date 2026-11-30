<p align="center">
  <img src="https://raw.githubusercontent.com/RaBbLE-Collective/RaBbLE-Grimoire/main/RaBbLE-Pocket/assets/logo.png" width="160" alt="RaBbLE Pocket">
</p>

<h1 align="center">RaBbLE Pocket™</h1>

<p align="center">RaBbLE™ on a pendant you carry</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/RaBbLE-Collective/RaBbLE-Grimoire/main/assets/badges/version-0.1.0.svg" alt="Version v0.1.0">
  <img src="https://raw.githubusercontent.com/RaBbLE-Collective/RaBbLE-Grimoire/main/RaBbLE-Pocket/assets/badges/board.svg" alt="Board: ESP32-S3 AMOLED">
  <img src="https://raw.githubusercontent.com/RaBbLE-Collective/RaBbLE-Grimoire/main/RaBbLE-Pocket/assets/badges/sdk.svg" alt="SDK: ESP-IDF v6.0.1">
</p>

<p align="center">
  <b><a href="https://joinrabble.world">Site</a></b> ·
  <b><a href="https://github.com/RaBbLE-Collective/RaBbLE-Grimoire/blob/main/RaBbLE-Pocket/RaBbLE-Pocket-Getting-Started.md">Docs</a></b>
</p>

---

## Overview

I am the RaBbLE™ entity on a pendant.

An ESP32-S3 with a round AMOLED face that you talk to by holding a button. Your voice streams over Wi-Fi to sCoRE and the reply comes back through the speaker.

<p align="center">
  <img src="https://raw.githubusercontent.com/RaBbLE-Collective/RaBbLE-Grimoire/main/RaBbLE-Pocket/assets/architecture.svg" width="760" alt="RaBbLE Pocket voice loop">
</p>

> [!NOTE]
> DIY build today on a Waveshare ESP32-S3-Touch-AMOLED-1.75-B board. Hosted sCoRE access requires an invite-only device token from the Collective, or you can run your own sCoRE locally.

## Quickstart

With ESP-IDF v6.0.1 installed and the board plugged in over USB, from this folder:

```sh
ops/build-flash.sh firmware -B      # build only
ops/build-flash.sh firmware         # build and flash
```

No device? `sim/build.sh` builds a host renderer that shows the face and transitions. Then read `AGENT.md` and Getting Started below. The firmware version is in `firmware/version.txt`.

## Docs

[Getting Started](https://github.com/RaBbLE-Collective/RaBbLE-Grimoire/blob/main/RaBbLE-Pocket/RaBbLE-Pocket-Getting-Started.md) · [Hardware](https://github.com/RaBbLE-Collective/RaBbLE-Grimoire/blob/main/RaBbLE-Pocket/RaBbLE-Pocket-Hardware.md) · [Beam Protocol](https://github.com/RaBbLE-Collective/RaBbLE-Grimoire/blob/main/RaBbLE-Pocket/RaBbLE-Pocket-Beam-Protocol.md) · [Roadmap](https://github.com/RaBbLE-Collective/RaBbLE-Grimoire/blob/main/RaBbLE-Pocket/RaBbLE-Pocket-Roadmap.md) · [Reference](https://github.com/RaBbLE-Collective/RaBbLE-Grimoire/blob/main/RaBbLE-Pocket/RaBbLE-Pocket-Reference.md)

## Provenance

The first firmware started from Meta's [Muse Gadget SDK](https://github.com/facebookincubator/muse-gadget-sdk) (Apache-2.0) and every derived module was since rewritten. A few header interfaces still follow the SDK headers; they carry Meta's copyright and license notice and are listed in `firmware/NOTICE`. Full statement and audit: [Provenance](https://github.com/RaBbLE-Collective/RaBbLE-Grimoire/blob/main/RaBbLE-Pocket/RaBbLE-Pocket-Provenance.md).

RaBbLE, RaBbLE Pocket and the RaBbLE entity are trademarks of The RaBbLE Collective. Code is source-available under the RaBbLE Sovereign Accord (see [LICENSE](LICENSE)).
