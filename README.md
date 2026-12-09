# MUIUX

MUIUX is a standalone Design, UX, UI, motion and `DESIGN.md` skill package built with
[Muro](https://github.com/acaprino/muro), split out from
[MPilot](https://github.com/acaprino/mpilot).

It carries 37 on-demand capabilities across 10 entries from 14 pinned sources and **no session-wide policy**,
so it composes cleanly alongside MPilot without duplicating session rules.

This repository is a plugin store. Its only source is one file, **`muiux.mp`**,
MUIUX's Muro project: the package, its inputs at their pinned commits, the
records, the history and the built plugin. Everything else is generated from that
file at each release.

## Changing MUIUX

Open `muiux.mp` in Muro, change the project there, and release it:

```sh
muro project release muiux.mp
```

## The tests

`tests/` holds this repository's own tests of the package. They run on the unpacked
file against a checkout of Muro (`MURO` below is its path):

```sh
PYTHONPATH=$MURO python -m muro project unpack muiux.mp --out <folder>
MURO_ROOT=$MURO MURO_PROJECT=<folder> python -m pytest -q tests
```
