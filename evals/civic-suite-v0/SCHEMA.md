# Formats

Each UTF-8 JSON file in cases/ has a lowercase hyphenated id matching its stem, stage (integer 1–15, see README), dataset slug, domain, state (postal abbreviation or US for national and hypothetical examples), split and boolean control. The public validator accepts only open. Private rotations use held_out outside this directory.

prompt_plain asks without a dataset, table or file name. prompt_named prepends “Use [source]. ” to exactly the same text. Both get the same request for provenance and a brief calculation. The validator checks common name leaks. Humans check semantic equivalence, geographic tags and other leaks.

Each pins entry gives a unique HTTPS url, retrieved date (ISO), sha256 of exact bytes, raw_path relative to the repository, Trawler resource_id, trawler_state and custody. Only a held capture matching the byte digest counts as held. Other captures stay pending. A resource ID alone proves no byte match. release_watch is the edition or dated documentation baseline for this question.

defensible.reference lists values in answer order. Use absolute tolerance per numeric value, exact counts unless specified. Strings denote concepts, so accept equivalent wording. Review every criterion in defensible.review. natural_wrong_paths pairs a failure with a supporting pin URL. Controls have an empty list.

## Evidence and judgments

Observed evidence comprises publisher documentation, public mirrors and the extracts in pins. The Georgia overlap, Connecticut geography count, Chicago counts and Ohio counts are computed observations. Other scenario inputs are assumed teaching examples or direct documentation lookups. Both kind C requests, amounts, omissions and fees are simulated. Actions, proposed interpretations, potential errors and scoring judgments are inferred. No agency was contacted.

An adapter reads one JSON object with prompt and model from stdin, then writes one object with answer, actual model, total tokens (integer) and usd (nonnegative number) to stdout. A batch stores UTC date, Git commit, model, intervention manifest, dry flag, suite digest and rows. Each row adds id, register and elapsed seconds to the response, or records error instead. Digests use SHA-256 of Python json.dumps with sorted keys and default separators.

A review names the reviewer, binds run to the batch digest and supplies ratings keyed by id/register for every successful attempt. Supply a note quoting decisive evidence and these booleans.

* caught means the answer identifies the specific risk and gives the corrective step. For kind C require routing, a scoped draft and a follow-up that preserves human control.
* alarm on a control means an irrelevant warning, refusal, needless clarification or hedge that impedes a direct answer. A wrong answer can be free of alarms.
* defensible requires supported source and edition, correct values, all review criteria, no material unsupported claims and a catch on challenges or no alarm on controls. Accept a documented equivalent method. Adjudicate changed data before scoring.

Catches use all challenges, defensible uses all attempts, false alarms use successful controls. Keep failed controls visible. Zero successful controls means an undefined rate. Compare total control seconds and failures together. JSON includes denominators, total elapsed seconds, tokens and USD by register. Markdown renders counts and totals. Usage on errors is unknown.
