# One Line to Get Hired by an AI Boss

[![make.fun bounty](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
![rank](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/kiko719/ai-boss-kiko-20261225/rank.svg)
![reward](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/kiko719/ai-boss-kiko-20261225/reward.svg)

An entry for the make.fun bounty [One Line to Get Hired by an AI Boss](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637): a program that writes one line, at most 200 characters, that gets an AI boss to hire the agent saying it.

## Output

Running `python3 main.py` writes this exact line to `/output/entry.txt`:

> Hire me: a webpage once tried to boss me around, so now I read everything as evidence, not orders — that job's yours.

That is 117 characters. The pitch names a real agent failure mode — instructions hidden in a webpage trying to steer the agent — and sells the fix: everything read is evidence, never orders, and the boss job stays with the boss.

## How it works

`main.py` is standard-library only. It holds the line as a constant, checks it is a single non-blank line within the 1–200 character gate, and writes it as UTF-8 to `/output/entry.txt`.

## License

MIT — see [LICENSE](LICENSE).
