# Cel.Forge

Draw a sprite, animate it, and fix a single frame with an AI agent or a native editor. Cel.Forge is a free, open-source Rust program with a pixel-art skill, a command-line interface, and a local MCP server. The editor and agent share the same layered project format.

![Six courier poses with a yellow satchel, a repeating tile and smoke animation](examples/art/overview.png)

## How the AI draws

The [skill](.agents/skills/draw-pixel-art/SKILL.md) directs the agent to draw and animate with Cel.Forge and rules out ImageGen. This is an instruction for agents, not a technical restriction on other programs. For a large scene the agent plans every asset and movement, then checks each drawing, its motion and the final composite.

- [Character detail and wind](.agents/skills/draw-pixel-art/references/characters.md) · [Captain animation](examples/art/gust.apng) · [Experiments and measurements](CHARACTER-PLAN.md)
- [Style guide](.agents/skills/draw-pixel-art/references/styles.md) covers tiny sprites through detailed realism, with illustrated reading for anatomy and lighting.
- [Motion workshop](.agents/skills/draw-pixel-art/references/motion.md) includes jump timing, foot planting, prop transfers, acting, effects and camera moves.
- [Browse 150 offline studies](refs/README.md) including the [new contact sheet](refs/collection.png).

![Scenes, lighting and inventory studies](refs/styles.png)
![Tiles, silhouettes and animation poses](refs/contact.png)

## Development build 0.2.0

Use the matching program and skill together. The previous GitHub release lacks these commands.

- [Linux Studio](downloads/Cel.Forge-Studio-linux-x86_64.tar.gz) includes the editor, CLI, MCP server, examples, skill and catalog.
- [Linux Headless](downloads/Cel.Forge-Headless-linux-x86_64.tar.gz) includes the CLI, MCP server, skill and catalog.
- [Agent skill](downloads/draw-pixel-art.zip) includes the offline references. Install a binary separately.
- [Checksums](downloads/SHA256SUMS.txt) · [Command reference](CONTRACT.md) · [Measurements and limitations](RESULTS.md)

### Sea breeze

Open [sea.cel](examples/art/sea.cel) with this editor and press Space. The 24-frame portrait uses separate spring-driven locks, a heavier beard, a blink and hand-adjusted wave highlights. The two consecutive holds are deliberate.

![Enlarged native pixel portrait](examples/art/sea-close.png)

[Play the APNG](examples/art/sea.apng) · [Inspect the key poses](examples/art/sea-review.png) · [See the generator](examples/sea.py)

To regenerate in a fresh directory from the source root, build the release, then run:

```sh
root="$PWD"
mkdir -p /tmp/sea-demo
cd "$(mktemp -d /tmp/sea-demo/run.XXXXXX)"
python3 "$root/examples/sea.py" "$root/target/release/celforge"
"$root/target/release/cel-editor" sea.cel
```

Cel.Forge runs locally without an API key. Your AI client handles model access and any provider charges. The skill teaches an agent how to plan poses, review motion and repair artwork. Install Studio or Headless for the drawing tools.

## Play your first animation

In the folder where you downloaded Studio, run these commands.

```sh
tar -xzf Cel.Forge-Studio-linux-x86_64.tar.gz
cd Cel.Forge
bin/cel-editor examples/art/courier.cel
```

Press **Space** to play. Click frame **f3** to pause there. Click **Layer** until the title shows **satchel**, select a color and draw. **Save** writes the editable project. **Export** creates a PNG, animated PNG, and trimmed sprite sheet with JSON alongside it.

![Cel.Forge desktop editor showing the courier and timeline](results/editor.png)

| Action | Control |
| --- | --- |
| Draw or erase | Left or right mouse button |
| Pencil, eraser, fill | P, E, F |
| Scrub, cycle layers, onion skin | Left/right arrows, Tab, N |
| Zoom and pan | +/− and A/D/W/Down |
| Inspect animation warnings | I |
| Undo and redo | Z and Y |
| Save, reload from disk, export | S, O, X |

## Connect an AI agent

For Headless, extract the archive with `tar -xzf Cel.Forge-Headless-linux-x86_64.tar.gz` and enter `Cel.Forge`. From either extracted folder, register the server with Codex CLI.

```sh
codex mcp add celforge -- "$PWD/bin/celforge" mcp
codex mcp list
```

Start a new Codex session in this folder. The [drawing skill](.agents/skills/draw-pixel-art/SKILL.md) is in `.agents/skills/draw-pixel-art/`. To use the skill in another project, extract the skill ZIP into that project's `.agents/skills/` directory. For reference lookups from another directory, set the server environment variable `CELFORGE_REFS` to the absolute path of the `refs` folder in either Linux package or the extracted skill ZIP's `draw-pixel-art/references/refs` folder.

For other MCP clients, choose **stdio**, set the command to the absolute path to `bin/celforge`, and pass `mcp` as its sole argument. Run the server with access to a dedicated art directory. It can read and write files accessible to its process.

Try this prompt with Studio.

> Use $draw-pixel-art and Cel.Forge. Open examples/art/courier-before.cel. Show me the six poses. On frame f3 only, move the bright buckle pixel one pixel left on the satchel and restore the fabric. Show me a close-up and save the result as repaired.cel. Export it with prefix repaired.

The four tools are **edit** for projects and transactions, **inspect** for changes and help, **view** for PNGs and pose strips, and **export** for game assets. A client with image support can inspect the actual rendered pixels.

## Draw without an AI account

Run this example in either extracted folder. Each line is a separate request in one persistent session. The last line saves the editable project. Use a fresh filename when repeating the example.

```sh
bin/celforge <<'JSON'
{"create":{"id":"heart","w":9,"h":8,"palette":[[0,0,0,0],[219,53,91,255],[255,168,181,255]]}}
{"doc":"heart","base":0,"ops":[["pattern",1,1,[".11.11.","1211111","1111111",".11111.","..111..","...1..."]]],"observe":{"mode":"full","scale":16,"path":"heart.png"}}
{"save":"heart.cel"}
JSON
```

Open `heart.png` in an image viewer. With Studio, run `bin/celforge < .agents/skills/draw-pixel-art/references/buckle.jsonl` to produce before and after crops of the sample repair.

[Command syntax and project format](CONTRACT.md) · [Courier animation](examples/art/courier.apng) · [Reference catalog](refs/manifest.json)

## Build and test

Install [stable Rust](https://rustup.rs/). Linux x86-64 is tested. Windows and macOS builds are unverified.

```sh
# From this source tree
cargo build --locked --release --features editor
cargo test --locked
target/release/cel-editor examples/art/courier.cel
```

For a headless build, run `cargo build --locked --release --bin celforge`. In a source checkout use `target/release/celforge` in place of `bin/celforge`. Optional integration checks use Python and Pillow.

```sh
python3 -m venv .venv
.venv/bin/pip install -r bench/requirements.txt
.venv/bin/python tests/protocol.py
.venv/bin/python tests/sessions.py
.venv/bin/python tests/png_chunks.py
.venv/bin/python tests/studio.py
.venv/bin/python tests/production.py
```

## License and contributions

The code, drawing skill and original example artwork are available under the [MIT license](LICENSE). The 150 reference studies use CC0 assets by Kenney, Pixel Frog, ScrappyStudio, Luis Zuno (ansimuz) and Jetrel. See the [contact sheet](refs/contact.png) and publisher notices under `refs/`. Dependency licenses accompany the Linux downloads.

[Report a bug or suggest a feature](https://github.com/Zsoltusa09/CelForge/issues). Include your OS, version and a minimal example with private paths and credentials removed.
