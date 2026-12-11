---
name: draw-pixel-art
description: Create, animate, review, or repair game-ready pixel art with Cel.Forge. Use for sprites, icons, tiles, character cycles, and effects when native-size readability, intentional timing, and economical visual inspection matter.
---

# Draw and animate pixel art

## Use Cel.Forge for every drawn frame

Draw, animate, repair, render and export the pixel art with **Cel.Forge** through its CLI, MCP tools or editor. Do **not** invoke ImageGen, another generative image or video model, or a separate rasterizer for artwork. Never downsample a generated picture or trace one into a cel. Scripts may plan coordinates, emit Cel.Forge commands, verify exports or mux audio and video from finished frames. Keep the editable project and reproducible commands. Say which tools actually did each job.

Check for the four MCP tools or a working `celforge` binary (also try `bin/celforge` or `target/release/celforge`). If missing, use the repository build instructions. If still blocked, explain the missing dependency and provide a plan or command script. Never silently switch renderers or claim an unrendered result.

## Plan before the first mark

1. Write a short plan even for a single prop. For a scene, keep a working checklist alongside the project. Break the brief into shots and beats. List **every** asset, including distant structures, tiny props, ground transitions, cast shadows, reflections, particles, lettering and each animated part. Note dependencies and what must remain unchanged.
2. Budget time for a drawing pass, a motion pass where applicable and a review **for each item**. Reserve time for integration, repairs and export checks. A large scene needs more passes. Never use its size to justify unfinished small parts, generic filler, a static substitute for motion or a rushed last shot. Work in saved batches and resume the checklist if interrupted. Identify remaining work honestly.
3. Choose a [style and study](references/styles.md). For animation read the [motion guide](references/motion.md). Set the shared camera, grid, horizon, ground contacts, light, palette and timeline. Block the whole composition and key poses in Cel.Forge to test scale and staging before polishing.
4. Work asset by asset. For each, finish the silhouette, internal planes, material cues, edges and smallest identifying detail. Review an actual crop and the native-size composite. Then finish every action, transition and secondary movement. Review a pose strip and playback. Mark the item checked only after it works in context. Quiet distant shapes deserve just as much design care as the hero.
5. Revisit the whole frame after each group. Check contacts and occlusion, consistent pixel scale, visual hierarchy, accidental tangencies and the path of the viewer's eye. Look at the corners and the last frames too. Fix problems locally, then repeat the affected checks.

Example working rows (replace with the actual inventory)

| Asset / layer | Beat and anchor | Finish test | Still | Motion | Composite |
|---|---|---|---|---|---|
| Flower | offer → exchange, stem at grip | petals separate from cheek, fingers cover stem | pending | pending | pending |
| Grass at feet | stance → landing, floor y=72 | clumps overlap soles, shadow stays on floor | pending | pending | pending |

## Establish the art direction

Read the brief and inspect one neighboring asset if the project has an established style. Record native dimensions, camera angle, palette roles, direction of light, pivot, background, and intended playback size in one short line. For an unspecified game icon, start at 16×16 or 24×24. For a character with expressive limbs, try 32×32. Adjust to the project's scale. Identify the one feature the player must recognize at a glance.

Choose at most two reference crops for the current decision. Search the local reference manifest by subject, view and technique. For an original piece, borrow a relationship such as the value gap between the face and the hood, or the interval between contact poses. Invent the outline, proportions and details. Keep source IDs with the working notes.

## Draw a still

1. Block the subject in one opaque color. View it at native size. For a key icon, the bow opening and the toothed end should both read. If one disappears, enlarge its negative space before shading.
2. Separate shadow, local color and light into contiguous shapes. Set one light direction. Share colors between materials when it preserves readability. Spend the strongest contrast at the focal feature. Reserve isolated bright dots for meaningful details such as an eye or a glint.
3. Give materials different highlight shapes. A metal rim can take a short hard streak. Broad, quieter transitions suit cloth. Break an interior outline where two surfaces turn into the same light. Check against the intended background and a second contrasting background.
4. Follow a shallow curve through its pixel runs. Smooth unintended one-pixel kinks while preserving designed corners. Where shadow bands track the outer contour at a constant offset, reshape the shadow around the volume. Add hand-placed intermediate pixels only where an edge looks better at its display size. Apply dithering locally when it describes texture or an intentional intermediate value.
5. For a seamless tile, paint across wrapped edges and inspect a 3×3 repetition. Check features crossing both axes, corner junctions, repeated diagonals and conspicuous landmarks. For a family of tiles, test mixed neighbors too.

## Animate with poses and exposure

Choose the action, viewing direction, pivot and loop behavior first. Block the clearest extremes in silhouette, assign durations in milliseconds, then add breakdowns where the path or weight is ambiguous. Move groups of pixels coherently. Link truly shared cels such as a stationary background. Detach a shared cel before a local repaint. Preview at the intended speed and size.

| Action | First pass | Inspect and repair |
|---|---|---|
| Breathing idle | Hold the rest pose. Change the ribcage or shoulder mass by a pixel where it reads. Let a loose accessory settle later. | Keep grounded feet and overall proportions stable. If the character looks like it is jumping, remove whole-body translation. |
| Side-view walk | Draw opposite contacts, then passing poses. Add compression and rise if the scale supports them. Mark the intended ground line and stride. | In a travelling preview, track the planted foot in world space. For an in-place game cycle, preview over ground scrolling at the intended travel speed. Repair sliding by changing contact spacing or speed. |
| Attack or cast | Separate anticipation, action and recovery. As a starting experiment, try 120 ms of preparation, 50 ms of impact and 140 ms of recovery. Vary for the brief. | Freeze on impact. Check whether the gesture reads from the silhouette and whether the effect covers its source. Give the return path its own spacing. |
| Smoke or impact | Draw origin, expansion, breakup and disappearance as distinct shapes. Let late fragments dissipate at different times. | Play the one-shot once against light and dark. Remove accidental lingering dots. Use a last-to-first test only when the brief calls for a loop. |

Use onion skin on adjacent poses to diagnose drift and broken arcs. Turn it off to judge the result. Inspect the final-to-first transition of a cycle at its real duration. A duplicate endpoint can create an unintended pause. Preserve a deliberate hold through frame duration. Compare distinctive clusters such as a cheek light or belt buckle across frames for flicker.

## Spend visual context on decisions

Use the available Cel.Forge CLI or MCP schema to discover exact commands. Batch one coherent change. Read revision, changed bounds, frame IDs and warnings. Request a real image after the silhouette pass, on an uncertain change and before delivery. Use one crop with a pixel of context for an edge repair, or one compact contact sheet for a pose comparison. Reuse an observed revision until its pixels or requested view change. If the image is too small for the client, request one integer-enlarged crop. For timing, use frame durations plus local playback, or a time-sampled strip including the wrap if playback is unavailable. A PNG path or a digest alone cannot establish that the agent saw the pixels.

## Finish and deliver

Review the native-size still or cycle on its intended background. Check silhouette, value separation, edges, focal point, and style consistency. For motion, inspect the pivot, contact, spacing, timing and loop seam or one-shot ending. Use diagnostics to locate candidate issues. Preserve deliberate isolated pixels, asymmetry and holds. Reopen the exported PNG, APNG or sheet with its metadata. Verify canvas size, palette or alpha, frame order, duration, pivot and tags applicable to the deliverable. Deliver the editable project and requested game-ready export. Mention any visual or playback check that the client could not perform.

## Find a reference when the local catalog has no match

Use the following source pages selectively. Read tutorials for technique. For a reusable asset, verify its author and license on the individual pack page and retain any license file from the download. Store a tagged crop or short sequence with its source and checksum. Keep study material separate from original deliverables.

| Decision | Source |
|---|---|
| Curves, outlines and rendering volume | [Derek Yu, Pixel Art Tutorial](https://www.derekyu.com/makegames/pixelart.html) |
| Cluster boundaries, banding and texture | [Cure, The Pixel Art Tutorial](https://pixeljoint.com/forum/forum_posts.asp?TID=11299) |
| Poses and movement planning | [Pedro Medeiros, Walk Cycle](https://lospec.com/pixel-art-tutorials/walk-cycle-by-pedro-medeiros) · [Animation Planning](https://lospec.com/pixel-art-tutorials/animation-planning-by-pedro-medeiros) |
| Tiny environments and two-tone silhouettes | [Kenney, Tiny Town](https://kenney.nl/assets/tiny-town) · [1-Bit Platformer Pack](https://kenney.nl/assets/1-bit-platformer-pack) |
| Character motion in an actual game asset | [Pixel Frog, Pixel Adventure](https://pixelfrog-assets.itch.io/pixel-adventure-1) |
| Effects with short, readable phases | [ScrappyStudio, Pixel Burst FX Lite](https://scrappystudio.itch.io/pixel-burst-fx-lite) |
