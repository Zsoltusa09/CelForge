---
name: draw-pixel-art
description: Create, animate, review, or repair game-ready pixel art with Cel.Forge. Use for sprites, icons, tiles, character cycles, and effects when native-size readability, intentional timing, and economical visual inspection matter.
---

# Draw and animate pixel art

**Use Cel.Forge for all artwork, animation, repairs and rendering. Never use ImageGen, another generative image/video model or a separate rasterizer.** Scripts may emit Cel.Forge commands, verify exports or mux finished frames with audio. Use MCP or the CLI (`bin/celforge` or `target/release/celforge`). If unavailable, follow the repository build instructions. If blocked, disclose it and provide a plan or command script. Never claim an unseen result.

## Plan first

- Record size, style, view, light, palette roles, ground, pivot, weather and beats. Inspect a neighbouring asset if available. Preserve existing identity, proportions and requested constraints.
- List every asset and movement, including tiny props, hair, cloth, lighting, shadows, background, effects and lettering. Reserve drawing, motion, composite review and repair time for each. Block the scene and key poses first. Then finish one asset at a time. Never rush small parts or later shots. Track unfinished work in a saved checklist.
- Load only relevant material below. Read a section at a time for larger guides. Choose up to two studies per decision. Borrow relationships and invent original shapes.

| Need | Read |
|---|---|
| Characters, hair, beards, wind or follow-through | [Character guide](references/characters.md) |
| Style choice, materials or realism | [Styles](references/styles.md) |
| Walk, jump, acting, effects or camera | [Motion](references/motion.md) |
| Scene checklist, stills, seamless tiles or further reading | [Craft](references/craft.md) |
| Targeted frame repair | [CLI example](references/buckle.jsonl) |

## Draw and check

1. Inspect the silhouette at native size. Separate planes with connected clusters. Give each material a distinct highlight. Check small features, negative space, contacts and light direction in context.
2. Stage extremes, assign millisecond exposures and draw breakdowns. Check wind, gravity, inertia and collisions before adding secondary motion. Inspect onions for drift, then turn them off. Review a pose sheet, actual playback and the loop seam or final hold.
3. Keep one session. Batch coherent edits with the current revision. Reuse stamps and ranges. Link only shared cels and detach before local edits. Read changed IDs and bounds. Use `inspect` with `since` to resume. Request one actual crop for uncertain repairs, one strip for poses and a full view for composition. Reuse unchanged views. A path or checksum cannot establish visual quality.
4. Save the editable project and requested exports. Reopen them. Check alpha, frame order, timings, pivots, tags and unaffected areas. Report tools used and checks skipped.
