# Better characters with a smaller instruction budget

## Working example

A silver-haired captain in warm dusk light, 48×48, nine 100 ms exposures. A breeze from the left lifts the rear locks before the lower beard. The captain squints and then relaxes. The root and jaw stay planted. The two identical rest poses across the seam deliberately give a 200 ms pause. This is authored follow-through. No physics engine runs during playback.

Run from the repository root with the release CLI built. Use a fresh output directory.

```sh
cargo build --release --bin celforge
root="$PWD"
out=$(mktemp -d)
(cd "$out" && python3 "$root/examples/gust.py" "$root/target/release/celforge")
python3 bench/gust.py
```

The example needs Python 3 and the CLI. The replay check additionally uses Pillow. Inspect poses.png, f1.png and f4.png in the output directory and play gust.apng. The project keeps the portrait, locks, beard and breeze on separate layers. Adjust hair and chin offsets in examples/gust.py to test different gusts.

## Measurements and limits

The main instructions went from 2,166 to 622 o200k_base tokens. Main plus the new character guide is 1,357. The previous main plus both complete motion and style guides was 6,205. This comparison describes different reading paths. Reading every new reference would increase total text. Use tiktoken 0.14.0 and count each file separately with len(tiktoken.get_encoding("o200k_base").encode(text)). The original main is in commit eef094d.

Thirty alternating pairs ran the same operations through one fresh release CLI per replay. Both included startup, export and three views, without project save, agent calls or network. A preliminary pass resolved no-op revisions. Each run required byte-identical APNG output. The check also decodes timing, stable anchors, moving regions and the seam. Raw data is in results/gust.jsonl.

| Replay | Requests | Request + reply bytes | Median ms |
|---|---:|---:|---:|
| One operation per edit | 236 | 62,558 | 39.36 |
| Grouped edits | 31 | 16,509 | 12.04 |

The program already supports batching. These numbers measure its use on this portrait. They do not measure total agent speed, billed tokens or artistic improvement.

## Next experiments, in order

1. **Check identity before adding frames.** Compare an approved still and three extremes for a short-haired runner, a long-haired jumper, and a bearded speaker. Freeze native size, facial landmarks and costume asymmetry. Include a calm indoor control, a head turn, a landing and a gust with shelter. Require two blind reviewers to check likeness, weight, contacts, readability and seam at actual size. Reject any detached root, new facial hair, foot slide or clipping. Fix only the failing layer.
2. **Reduce repeated drawing instructions.** Test storing common head and costume shapes as named stamps, with separate movable locks and face accents. Compare a compact pose table against redrawing every frame. Keep the same timing and require identical pixels for equivalent edits. Avoid linking anything that needs an independent correction.
3. **Prototype assisted motion if repeated tip edits dominate.** Use a pinned root, a midpoint and a tip per lock. Integrate with fixed time steps, gravity, relative air velocity and damped springs. Limit stretch, project away from shoulders and collars, and round only when baking to editable cels. Test calm rest, gust reversal, frame-rate changes and loop warm-up. Allow hand corrections to override any baked pose.
4. **Reduce round trips before reducing review.** Compare the old and new skills on fresh sessions with identical briefs, model, effort, context and budget. Randomize paired order across three seeds. Log real input, visual and output tokens, repairs, tool calls, time to accepted export and failures. Compare a single pose sheet plus local repair crops with repeated full views. Keep essential silhouette and final views. Check provider image minimums before assuming crops save tokens.
5. **Gate rollout on quality.** Freeze candidate and test unseen hair types, lighting and timing. Require structural checks and no drop in blind scores. Report failed sessions alongside successful pairs. Target 25% fewer billed tokens and 20% lower median delivery time as experimental goals. Neither is verified.
