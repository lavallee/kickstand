# What Kickstand should give an agent working with a dataset

Kickstand should help an agent make a defensible decision at each step of
using a dataset. It should be able to answer which source and release can
serve a question, what will go wrong with the obvious approach, what to do
instead, and what evidence the agent still needs before making a claim.

Imagine asking for a map of where household income rose. A capable agent
might find the correct Census table and write flawless code to subtract
two releases. Kickstand should catch that the two periods share four years.
It should suggest a pair that does not overlap, then check whether the tract
identifiers still refer to the same places. Where the tract changed, it
should offer an honest way to recover the question, such as comparing at a
different geographic level with the user's agreement. For suitable tracts,
it should carry through the estimate, uncertainty, and dollars in the right
units. An editor should be able to open the same result and see why these
choices were made.

## What each dataset could offer

| Moment | What the agent should get | What Kickstand can build |
| --- | --- | --- |
| Choose a source | Sources that can answer the question, at the necessary grain, time, and geography. Explain what each can see and which options sacrifice detail or timeliness. | Compare capabilities for a stated question. Index public source identities and limits alongside defects. Return a nearby alternative with the tradeoff if the requested operation cannot work. |
| Identify the data in hand | The series, exact release or file revision, delivery channel, and competing matches. See the fingerprint that supports the match. | Resolve URLs and release names first, then optional locally computed schema or file fingerprints. A familiar column name yields a candidate. A verified source or hash can identify a distribution. |
| Get and interpret the data | A working acquisition path, expected shape, actual encoding and keys, and the semantic rules for units, denominators, suppression and revisions. | Test a minimal public fetch or an approved local fixture. Attach representative rows or public examples, expected results, and source and parser versions so a second agent can replay the check. |
| Join, aggregate or compare | Checks that run on the requested pair of releases, variables, and geographies. Where possible, explain what would change if the agent took the tempting shortcut. | Build small probes for overlap, coverage, join cardinality, duplicate and dropped entities, category breaks and unit conversions. Return observed counts and a few inspectable examples. Allow uncertainty where no trustworthy reference exists. |
| Publish or hand off | A compact record of the analytical choices: sources, transformations, results from checks, open limitations, and the claims those checks support. | Save an optional local receipt from the same result used by the agent. An editor can inspect it. A notebook or CI job can replay the checks. A citation should follow the actual release and finding into the output. |
| Use a new release | Tell me which assumptions in my project need rechecking and why. Help me replay the previous analysis against the old and new deliveries. | Record dependencies on specific findings and checks. Re-run a small set of affected probes after a change. Preserve old applicability alongside newer results. Surface which published numbers or charts may need review. |
| Learn across projects | Show a new observation with its precise scope, who checked it, and whether it changes an existing finding. Credit the maintainer and preserve disagreements. | Start with local evidence and a reviewable contribution addressed to the owning steward. Link independent reproductions to the same claim and distinguish them from copies or thumbs-ups. Let a checked fix close one scope without erasing historical behavior. |

Open-source loaders are a second body of evidence. Index a pinned parser
branch, fixture or test as evidence of what that project handles. Where an
agent has no reason to invent another parser, recommend an existing one
with its supported editions and scope. If a workaround appears in several
forks, show their shared lineage. Put workarounds and their source evidence
side by side so an agent can judge whether the same logic applies to its
own delivery.

## Delivery sequence

1. **Answer an analytical decision on real data.** The ACS prototype tests
   periods and tract relationships from publisher documentation and actual
   Census geography records. It names the income and uncertainty fields
   a downstream query needs. Existing Kickstand reports supply the public
   explanation and a route to the steward. Prove that the same output can
   both guide an agent and explain a decision to a person.
2. **Try a different operation before specifying a common format.** Run a
   New Jersey school-data join and a cross-year enrollment trend. Use real
   cases where padded identifiers fail to match, where dropped records
   become invisible, and where an older zero means a category was absent.
   Compare the shape of the two outputs to the ACS prototype. Standardize
   the few fields callers actually used, such as scope, decision, evidence,
   alternatives and remaining checks. Keep probes close to their sources.
3. **Prove a release handoff.** Pick an old and a new release with a known
   change. Have one project record an observation, then have a second
   project receive and replay it within the first release, on the new one,
   and on a release for which no result is known. Compare what its agent
   produces with the current directory-only path. Fix how evidence is
   attached and credited before building a write service.
4. **Make the best approach repeatable.** Expose one callable entry point
   through the supported harnesses and use the same report links for
   readers. Make lookups and checks usable offline with pinned inputs.
   Use public snapshots or reviewed built-in probes rather than code
   fetched from a report. A user controls whether a localized receipt or
   proposed public contribution ever leaves their project.

## What would count as better

Test the resulting analysis with a held answer or a replicable expert
check. Give cold agents the same questions and tools in three conditions:
ordinary work, the relevant Kickstand report, and the report plus
executable decision support. Compare consequential errors, whether an
agent salvages a valid question, time to a substantiated answer, and
whether a second person can audit it. Include valid requests where a
gratuitous warning would make the agent slower, unknown inputs where
confidence would be misplaced, and source changes with real downstream
effects. Use reports with different shapes, including an API, a changing
workbook, and a distribution with a maintained loader. One successful
example does not establish a reliable gain.

## Evidence from the first prototype

The 2023 and 2024 ACS 5-year releases share 2020 through 2023. The proposed
2019 and 2024 pair has no overlap. The Census New Jersey tract relationship
file still shows that 2010 tract `34001001200` intersects two 2020 tracts,
`34001001200` and `34001002300`. A join on the retained ID would compare
different areas. Tract `34001000100` has one full-area decennial
relationship. The plan for that tract leaves edition-specific boundaries,
the returned rows, and statistical uncertainty to check.

Across that file, 1,835 tract IDs appear in both vintages. Under the
prototype's strict land-and-water-area criterion, 651 have a single
full-area relationship in both directions. The other 1,184 need
interpretation under that criterion. This includes small boundary changes
and gives no estimate of the share whose ACS income comparisons are
materially affected. All checks in the prototype are scoped and local.
[Prototype and reproduction](../../experiments/acs/README.md).
