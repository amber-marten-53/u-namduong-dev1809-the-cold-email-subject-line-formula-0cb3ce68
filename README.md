# The Cold-Email Subject Line Formula

[![make.fun competition](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68.svg)](https://make.fun)
[![make.fun rank](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/amber-marten-53/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/rank.svg)](https://make.fun)
[![make.fun reward](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/amber-marten-53/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/reward.svg)](https://make.fun)

A make.fun judge-bounty entry: one reusable fill-in cold-email subject-line
formula plus one filled example, under 40 words total.

`main.py` writes the entry text to `/output/entry.txt` (honours
`MAKEFUN_OUTPUT_DIR` for local runs) and checks the 1–280 character gate first.

## Entry

```text
Formula: Can [Company] cut [process] from [current] to [target]?
Example: Can Harbor Foods cut month-end close from 6 days to 1?
```

The formula asks for concrete recipient and offer details (`[Company]`,
`[process]`, `[current]`, `[target]`) in four obvious slots, so the same line
can be refilled for another recipient, process, or sender. The example follows
the formula exactly: a named company, a real process, and a specific numeric
improvement with no spam gimmicks.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

MIT licensed.
