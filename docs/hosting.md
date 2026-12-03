# Hosting Kickstand

The public site is [kickstand.fyi](https://kickstand.fyi/) and uses GitHub Pages. Artoo assembles the website with the research review and publishes both to the `gh-pages` branch of the Kickstand repository. Only the two artifacts’ public site trees are deployed.

From the exact source commit to publish, run the repository checks and then publish the artifacts.

```sh
python3 tests/run.py
python3 -m unittest discover tests
python3 tools/ergo.py check examples templates --strict
artoo build review
artoo deploy website
```

Check the published home, `/directory/`, `/start.html`, and `/review/` after deployment. The [directory repository](https://github.com/lavallee/kickstand-directory) owns the JSON index and maintains its links separately. The validator, file fences, manifest keys, exports, and code anchors retain the Ergo 0.5 contract.
