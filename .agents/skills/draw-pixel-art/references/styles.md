# Choosing and finishing a pixel style

Work at the delivery grid. Decide which features must survive at 1×. If a realistic hand must show separated fingers, test the hand first. Enlarge the native canvas with the user's output constraints in mind if the pose cannot carry that information. Enlarging the final preview adds no drawing space.

Use the bundled contact sheets [poses and tiles](contact.png) and [scenes and materials](styles.png) as an index. The individual PNGs and publisher notices are in the repository's [catalog](https://github.com/Zsoltusa09/CelForge/tree/main/refs). In a checkout or Studio, send these two JSON lines to Cel.Forge. Open the returned PNG.

```jsonl
{"tool":"inspect","refs":{"style":"atmospheric"}}
{"tool":"view","ref":"study-25"}
```

Search by one decision at a time. Compare at most two studies. Record an observation and how it changes your own design. Kenney sample crops preserve the publisher's presentation scale. Measure the repeated pixel block before counting runs. Study 17 is a rendered isometric construction reference. It demonstrates perspective and materials, not hand-placed pixels. Studies 25–26 combine publisher layers in the order listed in the manifest.

## Build a style from choices

Combine projection, proportion, edge language, palette and surface density. For an unfamiliar hybrid, choose one rule per axis. For example, a nocturnal isometric town could use the axes of 17, the window rhythm of 16 and the depth grouping of 26. Test a corner, one figure and one lit window together. Save this test as the consistency reference.

| Direction | Draw and test | Study IDs or illustrated lesson |
|---|---|---|
| One-bit, stencil, silhouette | Carve air between limbs. Test both polarities. Let a gap or notch carry the identifying feature. | 01–04 |
| Four-value handheld | Assign the darkest value to contact and accents, two middle values to planes and the lightest to open space. Test in greyscale. | 15 for spacing |
| Limited arcade, console | Repeat a small shared shadow ramp. Alternate long straight runs with deliberately stepped turns. Reserve the strongest hue for action. | 13, 15 |
| Micro sprites and glyphs | Design around the one readable gesture. Swap a connected cluster for a pose change. Keep stable pixels at the base. | 04, 18 |
| Cute, chibi, cartoon | Set the head and eye line first. Keep cheeks clear. Show a smile with the eyes as well as the mouth. Check silhouette without facial details. | 09–10, 19 |
| Anime, cel shading | Turn the jaw around the face centreline. Compress the far eye. Group fringe into overlapping wedges and carry one broken reflection across several locks. | [Anime portrait and profiles][anime] |
| RPG gear and UI | Keep margins consistent across a slot set. Describe thickness with a lower plane and separate material highlights. Check on selected and unselected backgrounds. | 27 |
| Overhead RPG and strategy | Keep the same visible wall height. Check door clearance against the player. Build junctions before long roads. Vary internal texture without breaking entry edges. | 05–08, 14, 22–23 |
| Isometric architecture | For a 2:1 grid step two across and one up or down. Construct the hidden corners, then remove covered edges. Keep verticals vertical. Check identical floors align when tiled. | 17, [isometric construction][iso] |
| Urban, industrial | Lock window bays to a grid. Break repetition with purposeful awnings, pipes and entrances. Place grime near drains and seams. | 16, 21 |
| Neon and cyberpunk | Establish dark facades first. Put a narrow near-white core in a saturated sign. Tint nearby surfaces facing the sign and interrupt reflections at curbs. | [Cyberpunk lighting][neon] |
| High-key snow, pastel | Separate snow, sky and ice by hue and plane. Save dark punctuation for near landmarks. Make a white character readable on the brightest patch. | 24 |
| Gothic, low-key, horror | Merge unlit planes into shadow. Cut a recognisable profile with a sliver of rim light. Leave an uninterrupted dark area behind the moving subject. | 23, 25 |
| Painterly vistas and parallax | Lay in large overlapping depth bands. Compress distant contrast and simplify tree crowns with distance. Test each layer alone for holes revealed by scrolling. | 20, 25–26, [landscapes][land] |
| Dithered illustration | Place a small checker transition between two close values. Break it into clusters toward each end. Keep faces and moving outlines clean. Check for shimmer during pans. | 25–26 |
| Naturalistic and highly detailed realism | Use measured landmarks, perspective, selective edges and material-specific reflection. Follow the workflow below. | [Realistic figures][figure], [light][light], 17, 26–27 |
| Effects and luminous magic | Read the shape in a single value first. Surround a small hot core with broader, dimmer broken shapes. Test the darkest and lightest backgrounds. | 11–12, [water][water] |

## High-detail realism at native resolution

1. **Measure before shading.** For a portrait mark the cranium, jaw hinge, brow, base of nose, mouth and ear attachment from the chosen view. Compare widths against the reference subject. In three-quarter view the centreline bends and the far cheek narrows. For a body, mark rib cage and pelvis as separate tilted masses. Use a head unit as a ruler and adapt it to the actual subject. Check which foot bears the weight.
2. **Make a three-value study.** Group planes in light, halftone and shadow. Squint at the whole frame. A nose should read from its underside and cast shadow before drawing nostrils. Separate the chin from the neck with an occlusion shape. If the likeness fails now, adjust spacing before spending pixels on eyelashes.
3. **Design the light.** Place a tiny sphere and box off to the side in a test document. Set light direction, source size and ambient tint. Carry those decisions through faces, props and terrain. Keep bounce inside the shadow family. A cast shadow starts at contact and can soften as the receiving plane falls away. Paint the softness as a few deliberate stepped bands.
4. **Build ramps by material.** Choose shared darks and separate local midtones. Compare adjacent swatches on the object, since neighbouring colours change perceived contrast. Save the sharpest light for a few focal surfaces. Avoid an identical bright rim around every form.
5. **Control edges.** Hard overlaps at eyelids, collars and foreground silhouettes attract attention. Lose edges between similarly lit planes. Use one intermediate colour selectively on long stair transitions. On transparent moving cels keep smoothing inside the silhouette and check against both a light and dark field. Avoid parallel stair bands that double the apparent contour width.
6. **Finish in three scales.** Large masses establish volume. Medium folds, locks and planes show construction. Small seams, pores, grain and glints belong where they explain the form. Give every minor object a correct perspective, contact, light-facing plane and identifying detail. Keep lower contrast in the distance. Inspect a native view after every enlarged correction.
7. **Protect the drawing in motion.** Save a turnaround or key pose with joint and facial landmarks. Redraw foreshortened parts. Carry fabric patterns with the surface and let specular glints move with changing orientation. Compare neighbouring frames for crawling texture. Hold small accents until their shift is visible at game scale.

| Material | Where to spend pixels | Failure to repair |
|---|---|---|
| Skin and hair | Broad cheek planes, small warm transitions around ears, grouped locks curving from a part | Speckled cheeks, individually outlined strands |
| Satin, wool, denim | Long turning highlights for satin, broad muted folds for wool, tension creases and seams for denim | Uniform stripes unrelated to joints |
| Polished metal and glass | Abrupt reflected dark beside light on metal. Broken rim and displaced background shapes through glass | Opaque grey glass or chrome with evenly spaced bands |
| Timber, masonry, foliage | Grain turns at end cuts. Brick courses wrap corners. Leaves group into lit crowns with holes for sky. | Texture continues across a change of plane |
| Wet streets and water | Reflect the major vertical masses, interrupt in horizontal runs, align ripples with depth | A perfect upside-down copy or unrelated white noise |

## Illustrated reading by decision

- [Derek Yu's pixel art tutorial](https://www.derekyu.com/makegames/pixelart.html) covers line cleanup, shading and selective smoothing. Compare a corner before and after adding a transition pixel.
- SLYNYRD's [palette construction][palette] and [light and shadow][light] support a useful test. Relight one object before applying a new mood across the scene.
- Compare [landscape pixeling][terrain], [backgrounds][land] and [top-down trees][trees] for the shift from a distant canopy mass to a close modular crown.
- Use the linked examples as studies. Keep their illustrations on the publishers' sites.

[anime]: https://www.slynyrd.com/blog/2020/7/28/pixelblog-29-anime-faces-and-hair
[iso]: https://www.slynyrd.com/blog/2025/1/23/pixelblog-54-isometric-pixel-art
[neon]: https://www.slynyrd.com/blog/2023/1/30/pixelblog-42-cyberpunk-pixel-art
[land]: https://www.slynyrd.com/blog/2026/5/27/pixelblog-62-landscape-backgrounds
[figure]: https://www.slynyrd.com/blog/2024/3/25/pixelblog-49-realistic-human-anatomy
[light]: https://www.slynyrd.com/blog/2018/6/15/pixelblog-6-light-and-shadow
[water]: https://www.slynyrd.com/blog/2018/10/12/pixelblog-10-water-in-motion
[terrain]: https://www.slynyrd.com/blog/2018/11/16/pixelblog-11-landscape-pixeling
[trees]: https://www.slynyrd.com/blog/2023/5/22/pixelblog-44-top-down-trees
[palette]: https://www.slynyrd.com/blog/2018/1/10/pixelblog-1-color-palettes
