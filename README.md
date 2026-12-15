# Friday Deploy — One Line, Real Pain

![make.fun competition](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5.svg)
![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/jinan86/friday-deploy-dec15/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/jinan86/friday-deploy-dec15/reward.svg)

Entry for the make.fun competition [One Line, Real Pain: Deploying on a Friday](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5).

`main.py` (Python standard library only) validates and writes one original
funny line about deploying code on a Friday to `/output/entry.txt` as UTF-8,
exactly one line of 1–140 characters with a trailing newline.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

For local testing, set `MAKEFUN_OUTPUT_DIR` to write somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
