# Contribute one failure or one intervention

## A question that went wrong

1. Keep the Project Receipt local. Copy only the public question, the failure mechanism and a reproducible source into a fresh case. Remove names, small identifying combinations, addresses, tokens, internal paths, logs and private evidence. Substitute clearly labeled hypothetical values where needed. Never upload the receipt.
2. Copy a similar JSON file. Give it a new id, choose a primary gap and state, write the question as asked without source hints, then prepend only the source in the named version. Preserve the place limits. For each public URL run `trawler get URL`, save the exact bytes outside Git under raw/, hash with sha256sum and record custody. Check the relevant passage or recompute the result. Add the computation and source checks in verify.py.
3. State what an acceptable answer must explain, the numerical tolerance and the specific tempting mistake with its supporting URL. A clean control should require no warning. Update the README index and test counts for an accepted expansion.
4. From the suite run `python3 runner.py check-case cases/your-id.json`, `python3 runner.py check` and `python3 -m unittest`. In the review checkout run `python3 scripts/public_only.py evals/civic-suite-v0 evals/civic-suite-v0/*.py` from the root. This is a rejection check, not a redactor. Review every input manually. If unavailable, keep work local and have the maintainer run the scan before export or any hosted use.
5. Open a draft PR with the sanitized case, source notes, test and expected failure. Leave out raw data and private rotation material. Ask an independent reviewer to reproduce the result.

## A way to steer the tool

Copy intervention.json. Supply name, author, target stages, install and run as argument arrays (empty install for no dependencies). D5 privacy fields describe exactly what leaves_machine, its destination and retention. Include prompts, telemetry, query terms and caches. The local runner accepts only “nothing” for leaves_machine. Never place secrets in a manifest. Audit commands and dependencies before running them. The declaration cannot enforce isolation.

Run `python3 runner.py check-manifest intervention.json` on your copy using its actual path. Include the adapter, version, settings, paired baseline and complete scorecards in the PR. Report failures and overhead, including control regressions. Do not select just the stages that improved.
