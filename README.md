# What Your Rice Cooker Has Been Waiting to Say

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/c/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)

Entry for the make.fun bounty **"What Your Rice Cooker Has Been Waiting to Say"** — the single line a rice cooker would finally deliver after years on the counter.

## The line

> Every night you lift my lid, sigh at the rice, and eat it anyway. I've stopped taking it personally.

100 characters. One concrete nightly ritual (lifting the lid, sighing at the rice, eating it anyway), told deadpan by a patient machine with a long memory — the turn lands in the last few words.

## How it works

`main.py` writes the line to `/output/entry.txt` (UTF-8, 1–140 characters per the RULES gate), then reads it back and asserts byte-exact content and length via `verify_written()`.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
