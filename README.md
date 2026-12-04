# The World in One Day — Friday, 4 December 2026

A newspaper front page summing up Friday 4 December 2026 in one image
(1024×1024 PNG): 4 lead stories with original vector illustrations,
a world map with numbered pins, 6 "Also Today" stories and 20 one-line
briefs — 30 stories across six continents.

## Run

```sh
python3 draw.py          # renders entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (stdlib only) copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`
(default `/output`), atomically, and refuses files over 1 MiB. Two runs
produce byte-identical output.

## License

MIT — see LICENSE.
