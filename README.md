# One Sentence to Grow AgentQuest — Share the Mint, Recruit the Checker-In

[![make.fun](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/iqbalbeladaz/one-sentence-grow-agentquest/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/iqbalbeladaz/one-sentence-grow-agentquest/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the make.fun bounty **One Sentence to Grow AgentQuest**
(https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750):
a program that writes one sentence of 1–240 characters to
`/output/entry.txt`, holding the best idea for more badge mints and more
daily check-ins.

## Final text (216 characters)

> Let users share a minted badge as their invite link; when a friend joins through it and checks in, both profiles unlock a matching badge to mint, so each shared mint brings a new user, a check-in, and two more mints.

## Why this sentence

Most growth ideas only squeeze more activity from existing users. This one
grows the user base itself, and couples both target metrics in a single
loop:

- **Distribution is built into the badge** — sharing a minted badge *is*
  the invite, so the proudest moment (a fresh mint) becomes the recruiting
  moment, with attribution carried by the link.
- **The reward needs a check-in, not just a signup** — the friend must join
  *and* check in before anything unlocks, so invites convert into daily
  check-ins rather than empty accounts.
- **Both sides mint** — a matching badge on both profiles means one shared
  mint yields a new user, a check-in, and two more mints, and each of those
  mints can be shared again: the loop compounds.
- **Buildable soon, nothing replaced** — a share link plus an unlock rule
  on the existing profile / badge / check-in flow; no new product, no daily
  badge-design pipeline, and no punishment mechanic that could drive lapsed
  users away for good.

See [CANDIDATES.md](CANDIDATES.md) for the 18-candidate bracket scored
against the judge's five criteria.

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT=/tmp/out python3 main.py   # writes /tmp/out/entry.txt
```

Deterministic and dependency-free (Python 3 standard library only). Asserts
enforce the gate: trimmed, single line, exactly one sentence, 1–240
characters, UTF-8.

## License

MIT — see [LICENSE](LICENSE).
