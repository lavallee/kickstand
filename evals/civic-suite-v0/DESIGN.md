# O17 · What this measures

A paired comparison asks whether explicitly naming a source changes the answer. A prior simulated probe found 8/24 defensible answers in plain language and 14/24 when named. That motivated pairing. A separate receipt experiment used model readers only. Neither establishes an effect on people. Keep reviewer decisions independent of any verdict written by the answering model.

Freeze the suite and adapter commits, local model digest, environment and retrieval policy. Alternate which register goes first across sorted cases. Use a fresh process per prompt, no history, no retries and the same 120-second limit. Compare baseline and intervention on all 48 attempts each. For each register report gains and losses on the same cases, control errors and latency. Do not claim an improvement from an open score alone. Use a neutral custodian for a fresh private rotation.

## Live commands for a later local run

Run only after reviewing the adapter in a clean checkout. This example assumes a trusted offline Ollama daemon with qwen3:8b already installed locally, no cloud fallback and no network egress. The baseline has no retrieval. It may fail questions that need source access. For retrieval comparisons give both arms the same approved source collection without keys. Keep the suite and review files inaccessible to submitted code using an isolated worker. The CLI itself is not a sandbox.

From this directory, in one shell, after checking current editions as below, run

```sh
work=$(mktemp -d)
python3 - "$work/local.json" <<'PY'
import json, sys
m = json.load(open('intervention.json'))
m.update(name='Ollama text baseline', run=['python3', 'ollama_local.py'])
with open(sys.argv[1], 'w') as out:
    json.dump(m, out)
PY
python3 runner.py check-manifest "$work/local.json"
python3 runner.py local "$work/local.json" qwen3:8b "$work/base.json"
python3 scorecard.py "$work/base.json" "$work/review" --template
```

Have two reviewers independently rate shuffled, arm-blinded answers against SCHEMA.md. Reconcile disagreements into review.json, documenting both reviewers and disputed calls. Then run

```sh
python3 scorecard.py "$work/base.json" "$work/base-card" --reviews "$work/review.json"
```

Repeat with the reviewed steering manifest and new filenames. Keep every run including nonzero exits. Adapter errors are retained, a missing batch is incomplete. A local estimate assuming 150 input and 500 output tokens per attempt gives 31,200 tokens, about 20 minutes at 20 generated tokens/s plus startup, $0 API spend excluding hardware, power and labor. Two arms double that. Allow 96 reviewer minutes per arm per reader at two minutes per response. These are assumptions. No hosted adapter is supplied.

## Release and evidence checks

Before comparison a maintainer checks each source against its edition, including portals without release numbers. Record an independently observed JSON mapping from case id to edition string. Run `python3 runner.py watch observed.json` as the S3 gate. Missing or changed editions fail. This gate needs external release observations. Never generate them from the expected keys. Re-fetch changed bytes, inspect revisions, rerun calculations and independent review, and version the suite before resuming. A changed hash can reflect markup alone.

From this directory run `python3 verify.py ../..` against the acquisition checkout with Poppler's pdftotext. To reconstruct, download each unique pin URL to its raw_path in a fresh root with curl -fL and pass that root to verify.py. Compare exact bytes first. URLs may move or change, particularly live city queries. Pending snapshots may require the custodian's saved copy. The script checks digests, documentation phrases and reference calculations. A phrase match alone cannot establish an interpretation. Check the surrounding text.

For a future mirror copy tracked files except HELD_OUT.md. Run the privacy scanner on the whole tree and explicitly on Python files because directory scanning filters extensions. Publish neither run files nor source bytes.
