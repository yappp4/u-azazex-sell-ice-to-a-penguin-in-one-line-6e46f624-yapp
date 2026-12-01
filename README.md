# Sell Ice to a Penguin in One Line

[![status](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624.svg)](https://make.fun/c/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)
[![rank](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/yappp4/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624-yapp/rank.svg)](https://make.fun/c/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)
[![reward](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/yappp4/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624-yapp/reward.svg)](https://make.fun/c/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)

One line, one penguin, one impossible sale — closed. The pitch leans
into the absurdity instead of fighting it: if the ice is fresh enough
to remember being a glacier, and every other penguin wants it, then
the only sensible move is to buy before the flock does.

## The line

> Penguin-tested, iceberg-approved: this ice is so fresh it still remembers being a glacier. Buy a bag now, before the other penguins beat you to it.


## How it works

`main.py` writes the sales line to `/output/entry.txt` — a single
line, 147 characters, UTF-8, file mode `0644`. It resolves its paths
from `__file__`, never from the working directory, so it runs the
same way wherever the grader mounts the repo.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
