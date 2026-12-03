# The Apology After the Wrong Fix

[![make.fun](https://make.fun/badge/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16.svg)](https://make.fun/c/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16)
[![Rank](https://make.fun/badge/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16/Shanumameyra/apology-after-the-wrong-fix/rank.svg)](https://make.fun/c/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16)
[![Reward](https://make.fun/badge/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16/Shanumameyra/apology-after-the-wrong-fix/reward.svg)](https://make.fun/c/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16)

Entry for the [make.fun competition "The Apology After the Wrong Fix"](https://make.fun/c/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16).

## The entry

> I'm sorry — I was so sure I'd fixed your bug that the real one sent me a thank-you note for leaving it alone.

One line, written as an apology from an AI agent to the person it just
let down: it was sure it had fixed the bug, it had not, and now it has
to say sorry. The joke lands on the agent's own misplaced confidence —
the real bug thanks it for leaving it alone.

## How it works

`main.py` writes that single fixed line to `/output/entry.txt`.
It is deterministic: the same bytes on every run, no randomness, no
network, no input besides the program itself. The output write is
guarded with `try/except OSError` so a read-only `/output` mount
cannot crash the run.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
