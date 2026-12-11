# Animation workshop

Start with the intended emotion and the one pose that must communicate it. Write the action as beats, then mark the exact frame where each contact begins and ends. Choose exposures in milliseconds. Use these examples as experiments and adapt them to the character's weight and the scene's tempo.

## From blocking to a finished shot

1. Set a floor and a camera path. Plot the root, support foot, head, hands and prop tip at each key time in world coordinates. Use a disposable guide layer. For a close shot, add eye direction, jaw and shoulder angle. For a crowd, plan the timing of every group and each distinct reaction.
2. Draw extremes and contact poses in silhouette. Check the first, most important and last poses side by side. Make negative space between a reaching arm and the chest. Let the gaze anticipate the hand. Keep the important action clear of unrelated background edges.
3. Insert breakdowns to define the path. For a 12 px reach, try positions 0, 1, 4, 8, 11, 12 at equal times for a gentle start and stop. A ballistic throw needs different spacing. Check the tip of a limb as well as the root. A rotating hand usually traces an arc around its joint.
4. Redraw weight shifts and foreshortening. Preserve the volume of the skull, hands and torso. For a graphic squash, widen a compressed shape. For realism, bend ankles, knees and hips instead of stretching bones. Animate the rigid structure first, then hair, hems, straps and carried objects, each with its own drag and settle.
5. Give shadows, reflected light, dust, water, foliage and camera motion separate passes. Determine which objects actually respond to a force. A gust can reach near leaves before distant ones. Stagger repeated elements by varying start phase, amplitude and recovery.
6. Review with adjacent onions for spacing and without them for appeal. Check an actual native-size sheet, then real playback, then the wrap or ending. A sampled strip shows timing distribution but cannot certify real-time feel. Reopen the export. Report any playback or visual check you could not perform.

## Pose recipes and repairs

**Walking and running.** For an eight-pose walk try contact, compression, passing, high point, opposite contact and the mirrored phases. Redraw asymmetrical details. For six poses combine the compression and passing transition carefully. In a run include flight. In a walk keep at least one foot supporting the body. Roll through heel, sole and toe. Change the pivot only when the support changes.

For a rightward walk at 40 px/s with 100 ms exposures the world advances 4 px per frame. A planted sole at local x=18, 14, 10 against root x=0, 4, 8 stays at world x=18. With unequal exposures use cumulative elapsed time, round the final positions and check each plant against a scrolling floor. A static oval that moves up with the feet breaks contact. Keep contact darkening at the sole and the broader cast shadow on the receiving surface.

**Jump with a soft landing.** Start from a grounded rest. Example offsets use positive Y down, relative to the standing pelvis. Change the leg drawings at every phase.

| Phase | Pelvis Y | ms | Drawing check |
|---|---:|---:|---|
| Gather | +3 | 110 | knees forward, feet flat, hands back |
| Push | −2 | 50 | hips extend, only toes still touching |
| Rise | −8 | 60 | feet clear, hair trails |
| Rise | −12 | 60 | knees tuck, arms open |
| Apex | −13 | 60 | relaxed extremities, hair catches up |
| Fall | −12 | 60 | feet start to unfold |
| Fall | −8 | 60 | prepare soles for contact |
| Touch | −2 | 50 | forefoot meets floor, knees still extended |
| Absorb | +4 | 85 | heels settle, hips compress, hair follows |
| Recover | 0 | 140 | feet stay put, accessory finishes |

Ascent and descent widen in spacing away from the top. For a higher jump, plot the free-flight height as 4 × height × u × (1 − u) for normalized flight time u. Round once per pose. Use separate authored push and landing frames. Let the shadow soften on ascent and reconnect under the soles on landing.

**Object exchange.** Stage the offer, recognition, overlapping grips, release and reaction. Mark one world-space point on the handle. During shared contact both hands must reach that point. Layer the receiving fingers in front. Keep a single visible prop through the ownership change. At the handoff inspect three adjacent crops for a pop, double image or missing finger.

**Subtle acting and realism.** Film or study an authorized reference. Mark head tilt, sternum, pelvis and the near knee at direction changes. Select poses by weight transfer instead of regular frame skipping. In a blink drop the upper lid quickly, briefly compress the eye shape, then reopen more slowly. Keep highlights attached to the visible eye. For breathing, move the rib cage first and settle the shoulders later. Avoid synchronized blinking across the cast.

**Effects.** For a burst test a tight bright start, fast radial expansion, uneven fragmentation and a longer fade. Plot the travel of each leading spark. Add downward drift late and let trails shorten. Light nearby planes on the flash and remove the spill as the energy falls. For smoke, expand large connected shapes before cutting holes. Give fragments distinct lifetimes. End a disappearing one-shot on a clear frame. For water, vary the width and position of horizontal reflected bands while preserving their source alignment.

**Cameras and edits.** Plan a motivated start, travel and settle. Sample the camera at cumulative frame times. Subtract the same rounded camera position from all objects on a plane. Move distant layers less and foreground layers more. Overscan both ends. Test for edge gaps and one-pixel judder. Give a text reveal a stable reading hold. Inspect kerning and contrast while effects are at their brightest.

## Working in Cel.Forge

Keep each shot within 512×512, 64 layers, 128 frames and 255 visible palette entries for v1. Split longer sequences at planned cuts. Carry the last approved pose, palette, time and camera coordinates into the next shot. Avoid accidental duplicated holds when joining clips. Save milestones before merging layers. Link stationary art, duplicate changing poses and detach before a local repaint.

Open the bundled courier from the repository root or Studio and send the following to the CLI. Compare the original strip with the time-sampled strip. For exact syntax of a targeted repair see [buckle.jsonl](buckle.jsonl).

```jsonl
{"open":"examples/art/courier.cel"}
{"tool":"view","mode":"sheet","path":"poses.png"}
{"tool":"view","mode":"sampled","path":"timing.png"}
```

Look for duplicate endpoints, a frozen secondary layer, stray pixels, sliding props, palette flicker, a camera jump and a missing final hold. For a local fix compare untouched layers and frame IDs against the saved checkpoint. Loop wraps, once holds the last pose, and ping-pong reverses through interior poses. A one-frame clip is stationary.

## Illustrated sources

- [Adobe animation principles](https://www.adobe.com/creativecloud/animation/discover/principles-of-animation.html) for staging, arcs, anticipation and follow-through.
- [Aseprite timeline](https://www.aseprite.org/docs/animation/) and [onion skins](https://www.aseprite.org/docs/onion-skinning/) for comparing neighbouring drawings. Apply the review method in Cel.Forge.
- SLYNYRD's [animation basics][intro], [human walk][walk] and [overhead character motion][top] show how pose selection changes with frame budget and projection.
- [Water in motion][water] for matching ripple direction to a reflected silhouette. Compare local studies 09–12 for character and effect spacing.

[water]: https://www.slynyrd.com/blog/2018/10/12/pixelblog-10-water-in-motion
[intro]: https://www.slynyrd.com/blog/2018/8/19/pixelblog-8-intro-to-animation
[top]: https://www.slynyrd.com/blog/2025/3/24/pixelblog-55-top-down-character-animation
[walk]: https://www.slynyrd.com/blog/2024/5/24/pixelblog-50-human-walk-cycle
