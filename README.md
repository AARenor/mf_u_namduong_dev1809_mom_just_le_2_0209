[![make.fun · u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![rank](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/AARenor/mf_u_namduong_dev1809_mom_just_le_2_0209/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/leaderboard)
[![reward](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/AARenor/mf_u_namduong_dev1809_mom_just_le_2_0209/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)

# Mom just learned to text

`main.py` writes one fixed text message for this bounty. The message lives in the program as a single string constant. Nothing is fetched from the network.

## Run

Python 3.13 and the standard library are enough:

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The destination folder is `MAKEFUN_OUTPUT_DIR` when that variable is set. Otherwise the program uses `OUTPUT_DIR`, and if that is unset too it uses `/output`. The folder is created when it is missing. Standard error receives the character count. The run stops if the message is empty or longer than 280 characters.

## What lands in out/entry.txt

The file is UTF-8. It contains only the message bytes: the last byte is the last character of the message, and there is no trailing newline.
