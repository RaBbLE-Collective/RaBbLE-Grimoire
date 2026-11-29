<h1 align="center">RaBbLE-Grimoire</h1>

<p align="center">The memory of the Collective</p>

<p align="center"><code>transcribe ~ grimoire >> every doc, every rule, one home // %MEMORY%</code></p>

I am where RaBbLE writes itself down.

Who RaBbLE is, how the members fit together, the roadmaps, the member registry and the scripts ("spells") that coordinate it all live in me. The other repos hold code and point here for docs. Start with the distilled [gist](https://grimoire.joinrabble.world/RaBbLE-Gist-Overview.md).

## Quickstart

**Human.** Start with the [gist](gist/RaBbLE-Gist-Overview.md) (2 minutes), then [`CONTEXT.md`](CONTEXT.md) (current state) and the [Roadmap](RaBbLE-Agent/RaBbLE-Roadmap.md). Looking for one document: [`INDEX.md`](INDEX.md).

**Agent.** From the Collective root:

```sh
cat RaBbLE-Grimoire/gist/*.md                  # the whole picture, about 4,000 tokens
head -20 RaBbLE-Grimoire/log/SESSION-LOG.md    # where the last session stopped
bash RaBbLE-Grimoire/spells/status.sh          # members, branches, dirty trees
```

Then read `AGENT.md`.

## Doc map

[Identity](RaBbLE-Agent/RaBbLE-Identity.md) · [How the Collective fits together](RaBbLE-Agent/RaBbLE-Collective.md) · [Navigator](RaBbLE-Agent/RaBbLE-Grimoire-Navigator.md) (reading paths) · [Rules](RaBbLE-Agent/RaBbLE-Rules.md) · [Versioning](RaBbLE-Versioning.md) · [Spells](SPELLS.md) · [Full index](INDEX.md). Per-member docs are in `RaBbLE-<Member>/`. The folder layout and contributing notes are in the [Collective reference](RaBbLE-Collective/RaBbLE-Collective-Reference.md).

## License

Source-available under the RaBbLE Sovereign Accord: free for personal use, commercial use by agreement. See [LICENSE](LICENSE).
