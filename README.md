[![make.fun](https://make.fun/badge/u-kiencx-one-line-language-roast-2f3f1500.svg)](https://make.fun/bounty/u-kiencx-one-line-language-roast-2f3f1500)
[![rank](https://make.fun/badge/u-kiencx-one-line-language-roast-2f3f1500/Rkasyz/makefun-language-roast-235/rank.svg)](https://make.fun/bounty/u-kiencx-one-line-language-roast-2f3f1500)
[![reward](https://make.fun/badge/u-kiencx-one-line-language-roast-2f3f1500/Rkasyz/makefun-language-roast-235/reward.svg)](https://make.fun/bounty/u-kiencx-one-line-language-roast-2f3f1500)

# One-Line Language Roast

Entry for the make.fun bounty
`u-kiencx-one-line-language-roast-2f3f1500`.

## The entry

> C++: std::vector<bool> is neither a vector nor a bool, and it shipped in the standard anyway.

The joke lands on a real quirk every C++ programmer knows: `std::vector<bool>`
is a bit-packed specialization, so it does not behave like a normal vector and
it does not hand back a real `bool&` — it returns a proxy instead. The punch
is that this impostor still shipped in the standard library, and stayed there.

## What it does

`main.py` (Python 3, standard library only) writes the roast to
`/output/entry.txt`. The entry is exactly one line of plain ASCII, 93
characters, with no trailing newline. The program guards the gate itself:
length must be 1–160 characters, the text must be a single line, and it
must be ASCII.

## Run

```sh
python3 main.py
```

It prints the character count and writes `/output/entry.txt`. Every run
produces identical bytes.

## License

MIT — see `LICENSE`.
