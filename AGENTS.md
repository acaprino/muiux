## Markdown documentation

Do not add, run, or require automated checks of the repository's Markdown documentation, including its formatting, links, contents, and consistency with code. Review documentation changes by reading them. Test executable behavior, including Markdown input or output where the product supports it.

## Verifying MUIUX

Edit the project through `muiux.mp`. The plugin and marketplaces are generated.
Keep the workflow call and `muro_ref` on the same Mukade commit. Before a release
make sure the commit is available upstream. Follow `factory/docs/project-store.md#store-lab`
in that checkout. After intake or harmonization, trace each changed output to
its consumer and check a nearby request that should take a different path.

From this store, set `MURO_ROOT` to the absolute path of `factory/` in that Mukade checkout and `work` to a new temporary directory.

```sh
export MURO_ROOT PYTHONPATH="$MURO_ROOT" MURO_PROJECT="$work/project"
export STORE_PROJECT_SHA256="$(sha256sum "muiux.mp" | cut -d' ' -f1)"
python -m muro project verify muiux.mp --build-info
python -m muro project unpack muiux.mp --out "$MURO_PROJECT"
python -m muro.store_lab "$MURO_PROJECT" --store . --report "$work/lab.json"
```

This replays the carried release. CI also compares a new packaged build and
sets `MURO_BUILD` for store tests. Review `uncovered_intents` and `graph_only`.
Author each intent, repeated step and conditional need. Keep replay, blind
selection, activation and live-host evidence separate.

Keep the brief, brand kit, copy, audit and measured repairs separate. Check the existing design system first. Test Wada role conversion and the exported specimen. Inspect browser geometry alongside the WASM report. Missing captures leave layout unverified.
