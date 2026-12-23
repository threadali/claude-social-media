# How the skill descriptions were tested

Claude picks a skill by reading its description. A description that is too narrow never loads, and one that is too wide steals requests from its neighbours. So every skill keeps eight test phrases in `skills/<name>/evals/triggers.json`. Five are things a person would type that should load the skill. Three are near misses that should load another skill or none.

## How to run it
The steps are at the top of `scripts/trigger_test.py`. In short, the script writes one prompt with all 168 phrases, Claude Code answers with the plugin loaded, and the script scores the answers.

## Results on 23 December 2026
Each run used Claude Sonnet in Claude Code 2.1.357 with only this plugin's skills as valid answers.

| Run | Correct of 168 | What missed | What changed after it |
|---|---|---|---|
| 1 | 165 | A Bluesky post went to no skill. A three month export went to the report. A question about post types went to the ideas skill | The X writer now says it writes for Threads and Bluesky. The audit and the report each say which period they cover. The rules skill names post types for kinds of business |
| 2 | 166 | A teardown of "this brand" went to the audit. The post type question again | Two test phrases that a person could not place either were reworded. The ideas skill now points to the rules skill for post types |
| 3 | 167 | "How often should we post on LinkedIn" went to the rules skill | A pointer to the strategy skill was added to the rules description |
| 4 | 167 | The same phrase | The strategy description now leads with posting frequency, and the rules skill hands the question over in its body |
| 5 | 165 | The same phrase, plus two phrases that had passed four times | The pointer was taken out of the rules description, because naming the subject there pulled the phrase towards it |
| 6 | 168 | Nothing | Nothing |

## What this does and does not show
- It shows that the descriptions separate the 21 skills for these phrases.
- One run is a small sample. From run to run one or two borderline phrases can move between two skills that both handle the request, as run 5 shows.
- It is a routing test. The model is asked which skill it would load, which is close to real use but not the same thing.
- It does not test the quality of what a skill writes. The cases for that are in each skill's `evals/evals.json`.
