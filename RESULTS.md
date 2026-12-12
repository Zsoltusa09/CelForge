# Development measurements

Linux x86-64, release build, 30 interleaved repetitions per variant, one process per repetition. The 96×96 workload creates 24 frames, draws a moving mark over a stationary background, renders a full pose sheet and exports PNG, APNG and a trimmed atlas. All four paths match on decoded pixels, order, timing, alpha, blend, disposal and JSON. The CLI client in this test shares a persistent process for all commands in a single run.

| Local replay | CLI requests | JSONL bytes | Median ms | p95 ms |
|---|---:|---:|---:|---:|
| Original | 28 | 9,985 | 24.31 | 39.43 |
| New engine, original script | 28 | 9,985 | 19.75 | 24.32 |
| Single edit across frames | 4 | 4,959 | 11.96 | 15.11 |
| Single edit and compact receipt | 4 | 4,340 | 11.66 | 17.60 |

This is 2.09× local speed and 85.7% fewer requests for the compact run. The PNG no-filter experiment increased total files from 46,298 to 2,702,181 bytes and took longer. It was removed. See results/filter-test.json and results/paired.jsonl.

The o200k_base text estimate for the replay drops from 3,869 to 1,795 tokens, or 53.6%. This counts only the CLI commands and responses. The main skill fell from 622 to 502 tokens. Optional guides add context only when read. No billed model usage, image token cost, agent speedup or blind grades were measured. The 3× agent speedup, 50% total token reduction and 90/100 quality targets remain unverified.

## Reproduce

From the repository root with the release binary built and Pillow 13.0.0 installed, use the unmodified Linux v0.1.1 headless binary from commit eef094d. Check its digest against results/frozen.txt. In a clone containing that commit:

```sh
old=$(mktemp -d)
git show eef094d:downloads/Cel.Forge-Headless-linux-x86_64.tar.gz | tar -xz -C "$old"
python3 bench/paired.py "$old/Cel.Forge/bin/celforge"
python3 -m pip install tiktoken==0.14.0
python3 bench/tokens.py "$old/Cel.Forge/bin/celforge"
python3 bench/check.py examples/art/sea
python3 bench/production.py schedule
```

The previous nine-pose hand-authored captain study and its original measurements are preserved in CHARACTER-PLAN.md. The new example is examples/sea.py. Its frame-11 correction addresses a one-pixel highlight flagged during development.

## External evaluation

The 90-row schedule is a workload definition, not results. A separate authorized model driver and human reviewers are required. No reviewer ratings or provider usage were inferred. Run the following in a fresh evaluation folder with a fixed model, matching dependencies, and identical tool permissions. Give the baseline root the original skill references and the saved baseline main file.

```sh
python3 bench/production.py run --driver /path/to/agent-driver --model "$MODEL" --old "$OLD" --new "$PWD" --out trials
python3 bench/production.py blind --out trials
python3 bench/production.py grade --out trials
```

The adapter starts one new job per trial. It receives JSON on stdin containing the brief, seed, variant, model, contract, tool root, skill and output directory. It must enforce the contract limits during the run, restrict the agent to its assigned workflow and return one JSON object with nonnegative integer input, output, cached, reasoning, turns, repairs, tools and views. Include cached and reasoning subsets only once in the totals. Export each shot as a flat file set with a distinct prefix. Failed cases are scored at the timeout. Missing usage leaves the token ratio unknown.

Distribute only the blind directory to reviewers. For each anonymous case save two rating objects in trials/reviews.json under its case ID. Each object has a boolean critical flag and one integer per category from bench/production.json, bounded by the weight, or null when inapplicable. Require a third sheet on disagreement. Reviewers must check brief fidelity and critical issues in addition to the automated export checks.

## Limits

Presets are normalized point trajectories, not anatomical models. The chain solver approximates lateral bending and stops at rectangular obstacles. No automatic full-body retargeting, complete fabric collisions, dynamic material renderer, semantic art critic, autonomous repair or provider budget manager ships in this build. The catalog contains 150 studies primarily for game sprites, without the planned coverage of every realism topic. Windows and macOS have not been tested.
