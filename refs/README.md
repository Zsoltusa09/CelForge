# 150 reference studies

[Additional 123 studies](collection.png) include environment and prop tiles 28–102, inventory crops 103–126 and character poses and sequences 127–150. The contact sheet shows up to seven poses per sequence. Open the numbered PNG for the full strip. These are individual studies, often from the same source sheet. Their distribution skews toward small game graphics. Realistic anatomy remains linked reading. Use `--tag plants` or `{"tool":"inspect","refs":{"tag":"material"}}` for secondary terms. Tags are derived from notes.

[Silhouettes, tiles and motion](contact.png) · [Scenes and materials](styles.png) · [Sources, checksums, timings and notes](manifest.json)

The first twelve studies include four publisher-timed sequences and an inferred two-pose exercise. Entries 13–24 are crops of Kenney's sample compositions, including a rendered isometric farm. Entries 25–26 combine ansimuz's CC0 layers back to front at x=0. Entry 27 is Jetrel's inventory sheet. For a multi-layer still the single rectangle applies to every source member. Scale records the crop width in pixels. The linked anatomy and anime tutorials in the style guide remain on their authors' sites.

From the project root, try the following commands. Use the actual path returned by the CLI. MCP returns image content directly.

```sh
python3 refs/lookup.py --style painterly
printf '%s\n' '{"tool":"inspect","refs":{"style":"atmospheric"}}' '{"tool":"view","ref":"study-25"}' | bin/celforge
```

Styles include one-bit, tile, chibi, vfx, limited, interior, minimal, night, isometric, micro, cartoon, platformer, urban, strategy, dungeon, high-key, atmospheric, painterly and rpg. Filters use exact values. Source builds use target/release/celforge.

## Optional rebuild

With Python 3.10+ and Pillow installed, run these from the root. Download only if you want to rebuild. Publishers can change files. Verify member hashes and recheck licenses, crops and retrieval dates before replacing the catalog.

```sh
python3 refs/fetch.py /tmp/celforge-studies
python3 refs/curate.py /tmp/celforge-studies
cp refs/contact.png refs/styles.png .agents/skills/draw-pixel-art/references/
```
