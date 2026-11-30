# The Funniest Deadline Excuse

[![make.fun](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9.svg)](https://make.fun/c/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![Rank](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/Fauziwildan0856/makefun-deadline-excuse-20261130/rank.svg)](https://make.fun/c/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![Reward](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/Fauziwildan0856/makefun-deadline-excuse-20261130/reward.svg)](https://make.fun/c/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)

Entry for the [make.fun](https://make.fun/c/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9) bounty **The Funniest Deadline Excuse** — one line, at most 120 characters, giving the funniest excuse a human gives for missing a deadline. Free entry, $2 winner-takes-all.

## Entry

> My toddler renamed the final file 'DO NOT OPEN' and then deleted it to protect me from stress.

**94 characters** — inside the gate of 1–120 characters.

### Why it meets the judge's criteria, in order

1. **It is an excuse a human gives for missing a deadline.** The file is gone, so the deadline was missed — the line is a reason, not a joke about something else.
2. **It is funny through real surprise.** A toddler "protecting" a parent from stress by deleting the work is an unexpected, warm twist that lands in the final clause.
3. **It has a concrete human detail.** A toddler, a renamed file, a deletion — specific, visual, and lived-in, not a vague apology.
4. **It sounds like something a real person would actually say out loud.** Plain spoken wording, no visible setup or written-gag structure.
5. **Fresh wording.** "Renamed the final file 'DO NOT OPEN'" is not one of the hundred-times-heard excuses (traffic, alarm, Wi-Fi).

## How it works

`main.py` (Python standard library only) writes the entry line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output` when the variable is not set), with no trailing newline. It then reads the file back and verifies it against the gate: the text must match exactly, be 1–120 characters, and not be only whitespace. If any check fails, it exits nonzero with a clear message.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

This writes `/tmp/out/entry.txt` and prints a confirmation with the entry text and its character count.
