# The Moon Finally Answers Back

[![make.fun](https://make.fun/badge/u-mang-the-moon-finally-answers-back-781a7ec1.svg)](https://make.fun/bounty/u-mang-the-moon-finally-answers-back-781a7ec1)
[![Rank](https://make.fun/badge/u-mang-the-moon-finally-answers-back-781a7ec1/miuoas47-gif/u-mang-the-moon-finally-answers-back-781a7ec1/rank.svg)](https://make.fun/bounty/u-mang-the-moon-finally-answers-back-781a7ec1)
[![Reward](https://make.fun/badge/u-mang-the-moon-finally-answers-back-781a7ec1/miuoas47-gif/u-mang-the-moon-finally-answers-back-781a7ec1/reward.svg)](https://make.fun/bounty/u-mang-the-moon-finally-answers-back-781a7ec1)

An entry for the [make.fun](https://make.fun) bounty
[The Moon Finally Answers Back](https://make.fun/bounty/u-mang-the-moon-finally-answers-back-781a7ec1):
one line of text, 1 to 240 characters, in the voice of the Moon replying at
last to the wishes, the howls and the late-night promises of everyone who has
ever stared up at it.

## The line

> Four billion years of wishes, howls, and 3 a.m. promises — and the best you've got is 'make him text back'? I move oceans. Aim higher.

134 characters, one line, no trailing newline.

## How it works

`main.py` takes no arguments and writes that single line to
`/output/entry.txt` (or `$OUTPUT_DIR/entry.txt` when that is set, for local
runs). It checks the 1–240 character gate itself, reads the file back to
confirm the write round-tripped, and exits 0. The output is byte-identical
across runs.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
