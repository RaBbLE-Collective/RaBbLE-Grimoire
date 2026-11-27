# Portal plan: the Unified RaBbLE portal (S363)

Status: proposed, not built. Mark's asks (2026-11-23): finish the Unified RaBbLE portal; start from `RaBbLE-BaBbLE/intake/captures/Aether/aether-ref-world-home.png`; faster than the current World (nimbus entity); read captures in human form; chat with RaBbLE and browse, search and resume conversations like ChatGPT, Gemini or Claude, with the entity watching and reacting. The RaBbLE TUI is a second reference.

Rulings so far: new `portal.html` in World (index.html stays until sign-off); guests get an unsaved demo chat as well as signed-in members (signed-in chats are saved).

## Already built (do not redo)
- sCoRE S351 (`cc1e488`): migration 0010 (`origin`, `surface`), web chat persisted for members via `conversation_id` on `/api/v1/chat`, resume/start/append routes, list shows `blended`. Guests are not persisted (`pocket_store.persists`).
- World: `account.html` with Captures and Conversations tabs (`js/RaBbLE-account-captures.js`, 347 lines), Pockets tab, sign-in (`RaBbLE-session.js`).

## Layout (from the reference image)
Three columns inside a top bar and a key-hint footer, all drawn by Aether (CSS) with NeBuLA for the entity; World stays a thin shell (S358).
- Left: conversation browser (search, origin badge pocket/web/tui/blended, resume) and a Captures list; the reference's Collective/Grimoire list becomes a tab.
- Centre: entity (NeBuLA `canvas2d` / `createEntityBody`, not nimbus) above the transcript and composer. Empty state is the reference hero (title, two buttons, "ask anything").
- Right: the entity log. In the reference it is a fake system log; here it is real: turn events, tool use, capture arrivals, surface hand-offs.
- Captures render as readable notes (title, time, surface, text, transcript) in the centre pane, not raw JSON.

## TUI behaviours to copy (RaBbLE-sCoRE/tui/rabble-tui)
- Header facts: model, mode, trust, cost, context %. Show model and context % in the top bar.
- Thinking placeholder, tool cards collapsed with expand (Ctrl-O), markdown transcript, pinned-scroll rules (follow while at bottom, never yank a reader who scrolled up).
- Slash commands with completion: /resume, /clear, /copy, /model, /status, /help.
- `/resume` picker is the model for the portal's conversation list.
- The face is driven by events through `Beat`, `gaze`, `provider`, `signal` (`widgets/face.rs`). The portal entity takes the same inputs: beat on user send, thinking while streaming, speaking on tokens, gaze toward the composer or the newest message, calm when idle. Which pose each event maps to is Mark's call (unified-entity rulings: meaning of swaps unassigned, no -/+252 listening pose).

## Slices
1. Shell: portal.html, Aether layout, sign-in gate with guest demo, entity centre (measure fps against current World).
2. Chat: stream `/api/v1/chat`, transcript, composer, saved conversations list, resume.
3. Reactions: event bus feeding the entity and the right-hand log.
4. Captures reader.
5. Mark's sign-off, then swap `index.html`.

## Open for Mark
- Which entity reaction maps to which pose (start with the seeds, he tunes).
- Does the right column keep a log feel or become a Collective/Grimoire browser.
- CSP (`_headers` connect-src) and the dev proxy for local World against prod sCoRE (S350 B item 5) are still to do.
