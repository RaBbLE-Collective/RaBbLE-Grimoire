# RaBbLE-Integration-Map.md — Cross-Member Data Flow

```
spark ~ grimoire >> mapping how the organs connect // %INTEGRATION_MAP%
```

> How members exchange data, assets, and intent. The wiring diagram of the Collective.
> For member roles and descriptions: [RaBbLE-Collective](RaBbLE-Collective.md)
> For deployment details: [RaBbLE-Deployment-Architecture](../RaBbLE-Collective/RaBbLE-Deployment-Architecture.md)
> For episode scope: [EP1-AIR-CHECKLIST](../log/EP1-AIR-CHECKLIST.md)
> For member roadmaps: [RaBbLE-Roadmap](RaBbLE-Roadmap.md)

---

## System Data Flow

```
User → World (web UI) → sCoRE (intent routing) → Agent/LLM (delegation)
                ↑                    ↑
            Aether (CSS)        OS (system state)
            NeBuLA (renderer)   EnGrAm (future — memory)
```

**Read this as:** The user interacts through World. World routes intent to sCoRE. sCoRE delegates to LLMs or other members. Aether and NeBuLA feed visual assets into World via CDN. OS provides ambient system state to sCoRE. Memory (future) will close the observation loop.

---

## Integration Patterns

Each pattern describes how one member's output becomes another member's input.

| Pattern | From → To | Mechanism | Status |
|---|---|---|---|
| **Visual theming** | Aether → World, NeBuLA | CDN CSS bundle (`aether.css` / `aether.min.css`) | Live |
| **Entity rendering** | NeBuLA → World | CDN IIFE bundle (`nebula.iife.js`), `<rabble-entity>` web component | Live |
| **Intent routing** | World → sCoRE | HTTP/REST — World face chat calls `score.joinrabble.world` (guest token) | Live |
| **LLM delegation** | sCoRE → Groq/OpenRouter | HTTP API, tiered chain (`LLM_FAST_CHAIN`); Claude CLI subprocess local only | Live |
| **Voice beam** | Pocket → sCoRE | `/api/v1/beam`: audio in → STT → LLM → TTS out (Groq) | Live (S243) |
| **System observation** | OS → sCoRE | Ambient data — system state queryable by sCoRE | After Genesis (0.1.x) |
| **Knowledge distribution** | Grimoire → All | Direct filesystem reference — members read `~/RaBbLE-Collective/RaBbLE-Grimoire/` in place; no copying (sync model retired S105) | Live |
| **Pattern store** | sCoRE ↔ Memory | Observation → storage → retrieval — the behavioral learning loop | Concept (Echo 1+) |
| **High-entropy intake** | BaBbLE → target member | Manual triage — prototypes mature and migrate to their target member | Active |

---

## CDN Delivery Chain

Aether and NeBuLA ship as CDN-distributed bundles. World consumes them — it never imports source.

```
Aether src/ → esbuild → aether.min.css → Cloudflare R2 → World <link>
NeBuLA src/ → esbuild → nebula.iife.js → Cloudflare R2 → World <script>
```

**Local development:** [`dev-serve.sh`](../spells/dev-serve.sh) mocks CDN paths locally. HTML pages link `aether.css` (unminified), not `aether.min.css`. World loads NeBuLA's `dist/` through `dev-serve.sh` locally and the pinned CDN release in production; nothing is copied into World (since S324).

**Member architecture docs:**
- [Aether Architecture](../RaBbLE-Aether/RaBbLE-Aether-Architecture.md) · [Aether Build/CDN](../RaBbLE-Aether/RaBbLE-Aether-Build-CDN.md)
- [NeBuLA Architecture](../RaBbLE-NeBuLA/RaBbLE-NeBuLA-Architecture.md) · [NeBuLA API](../RaBbLE-NeBuLA/RaBbLE-NeBuLA-API.md)
- [World Architecture](../RaBbLE-World/RaBbLE-World-Architecture.md)
- [sCoRE Architecture](../RaBbLE-sCoRE/RaBbLE-sCoRE-Architecture.md)
- [Cloudflare Integration](../RaBbLE-Collective/RaBbLE-Cloudflare-Integration.md)

**Production:** Versioned bundles on Cloudflare R2. Versions follow `RaBbLE-Versioning.md` (Echo.Episode.Iteration): all members consume the same tagged version.

---

## Key Boundaries

These boundaries are load-bearing architectural decisions, not suggestions.

- **World never imports source** — only CDN-distributed bundles from Aether and NeBuLA. World is a thin scaffold: state management and assembly, not rendering or styling.
- **sCoRE is the only member that calls external APIs** — LLMs (Groq, OpenRouter, Agent), future external services. No other member makes outbound API calls.
- **Grimoire never runs** — it produces docs, spells, and registry data. It is not a service, does not start processes, and has no runtime dependencies.
- **OS provides ambient state, receives no writes** — sCoRE reads system state from OS observation points. Nothing writes to OS programmatically. OS is the substrate, not a managed service.
- **NeBuLA owns all visual rendering** — entity animation, Canvas2D/Three.js, Flat-Chaos runtime. World assembles NeBuLA output but never renders directly.
- **Aether owns all CSS** — palette, typography, components, layout. Members consume Aether's bundle; they never define their own design tokens.

---

## Dependency Graph

```
                    Grimoire (knowledge)
                   ╱    |    ╲
                  ╱     |     ╲
    Aether (CSS) ──→ World ←── NeBuLA (renderer)
                       ↕
                    sCoRE (intent routing)
                       ↕
                    Agent/LLM
                       ↕
                    OS (substrate)
                       ↕
                    Memory (future)
```

**Arrows = data flow direction.** Grimoire feeds knowledge to all. Aether and NeBuLA feed assets to World. World exchanges intent with sCoRE. sCoRE delegates to LLMs and reads from OS. Memory will close the loop between sCoRE and long-term observation.

---

## Integration Points After Genesis (Episode 1)

These integrations don't exist yet but are architecturally planned:

| Integration | Members | What It Enables |
|---|---|---|
| **Real-time entity state** | sCoRE → NeBuLA (via World) | Entity visual state reflects sCoRE's inference — mood, attention, activity |
| **Observation loop** | OS → sCoRE → Memory | System signals (active window, typing cadence, idle state) become patterns |
| **Intent suggestion** | Memory → sCoRE → World | Past patterns surface as suggested actions without being asked |
| **ScRiBbLE sync** | ScRiBbLE → sCoRE | Mobile input (handwritten notes, sketches) becomes intent data |

---

```
spark ~ grimoire >> the wiring diagram is the nervous system // %INTEGRATION_MAP%
```
