# Tested packs

Each folder covers one edition of one public dataset that we downloaded and opened.

- `pack.json`: how to get the file, what one row is, totals to check your work against, notes, and what we did not check.
- `probe.py` and `probe-output.json`: the script behind every number, and its saved output.
- `review.json`: what a second reviewer recomputed and changed. The reviewer was a separate AI session of the same model family. No person has reviewed these yet.
- `page.json`: the wording at the top of the dataset's page.

To rerun one, download each `url` in `route.files` and `sources` to the file name in `saved`, check the `sha256`, and run
`python3 packs/<slug>/probe.py <folder>` (some need `duckdb`, `pandas`, `openpyxl` or `pdftotext`). Files that a publisher
replaces, such as the consumer complaints export, will have a new hash and slightly different numbers.

After editing a pack, run `python3 scripts/import_packs.py` and `python3 website/build.py`.
