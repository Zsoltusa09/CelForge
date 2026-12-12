# Character detail and secondary motion

## Finish the person

Make one model pose at the final scale. Record the hair part, jaw, eye line, shoulder width, hand size, clothing seams and one distinguishing asymmetry. Compare each extreme against it. Preserve the subject's actual hair and facial hair. Never add a beard just to demonstrate motion.

- Tiny sprites need the outline, a hair mass, an eye or brow accent and a costume landmark. For an unconstrained detailed hero try 64–96 px tall. For a close portrait allocate enough pixels to separate lid, brow and cheek. Zoom cannot supply missing anatomy.
- Block skull, cheek, jaw and neck before covering them. Draw the shadow under the fringe and chin. Break light across turning locks. Give curls a changing outer contour and straight hair longer tapered clumps. Anchor a beard at sideburns, cheeks and chin. Separate moustache, mouth gap and lower beard. Track the jaw during speech.
- Check hands gripping props, folds radiating from joints, shoe contact and accessories in every extreme. Keep scars, clasps, part lines and other asymmetries on the correct side through a turn.

## Decide what moves

Read the scene first. Note wind direction in world space, sheltered areas, gust times and evidence such as grass, smoke and flags. Camera motion alone creates no airflow. In a calm room use only body acceleration, gravity and contact. A running character feels air opposite travel even on a still day.

1. Pose the body. Pin hair roots to skull landmarks and beard roots to jaw landmarks. Separate rear hair, face, front locks and beard where they overlap. Keep stubble fixed. Move the middle and tip progressively more than the root.
2. Sketch a single gust envelope. Map it into the current view. Light loose hair reacts first, a thick braid or long beard lags, sheltered locks move less. Stagger nearby grass, cloth and particles consistently. Turn a lock around a shoulder or collar instead of letting it cut through. Wet or tied hair hangs in heavier groups.
3. On a head turn, tips trail the accelerating head, catch up and briefly overshoot when it stops. On ascent they trail downward, on descent they float up, then fall through on landing. A sustained wind holds a displaced resting shape. Do not bounce everything back to vertical while it still blows.
4. Redraw bends from root through middle to tip. Preserve length by lifting a tip as it swings outward. Keep highlights on the turning mass. Hold small changes below one pixel until a clear step is warranted. Check for buzzing, detached roots and stray highlights with onions and at playback speed.

For a short gust blowing right, try these authored tip offsets in pixels relative to rest. Adapt to the lock length and exposure. The values describe poses, not a simulator.

| ms from start | 0 | 100 | 200 | 300 | 400 | 500 | 600 | 700 | 800 |
|---|---|---|---|---|---|---|---|---|---|
| Loose lock | 0 | 2 | 4 | 4 | 2 | 0 | −1 | 0 | 0 |
| Full beard | 0 | 0 | 1 | 2 | 2 | 1 | 0 | −1 | 0 |

Compare calm, peak, release and wrap in one strip. Check that the face still reads, the breeze has one direction and the last moving cluster settles. If the scene requires stillness, leave the tips at rest.
