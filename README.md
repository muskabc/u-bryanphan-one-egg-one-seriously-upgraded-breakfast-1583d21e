# One Egg, One Seriously Upgraded Breakfast

[![make.fun competition](https://make.fun/badge/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e.svg)](https://make.fun/bounty/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e)
[![make.fun rank](https://make.fun/badge/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e/muskabc/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e/rank.svg)](https://make.fun/bounty/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e)
[![make.fun reward](https://make.fun/badge/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e/muskabc/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e/reward.svg)](https://make.fun/bounty/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e)

A one-line entry for the make.fun bounty: one plain egg, upgraded by a single
smart addition — a lacy Parmesan crisp it fries directly on — so a shattering,
nutty base forms beneath a jammy, molten yolk.

## Run

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py out.txt    # writes to a chosen path instead
```

The program is deterministic and uses only the standard library. Before
writing it checks the line is a single plain-text line under 180 characters
with no URL or hashtag; it then creates the output directory if needed,
writes atomically through a sibling temp file (falling back to a direct
write if a rename is refused), and reads the file back to verify the exact
bytes landed.
