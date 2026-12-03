# Kickstand adoption review

The first useful result should take one search from the home page and require no install or account. The first agent lookup should work from an ordinary public-data question, with the source, release, result, and evidence visible in the response.

| Journey | What blocked first use | Change and verification |
| --- | --- | --- |
| Find a dataset | The public directory was a set of outbound links. Dataset names and scope were absent from the site itself. | Serve a searchable HTML directory and separate report URLs in the sitemap. Check topic, source URL, several reports for one source, and no match. The listings remain readable with JavaScript disabled. |
| Understand a report | The worked example opened on a manifest, while most canonical reports opened as raw Markdown. Evidence dates and correction routes were hard to find. | Lead with a practical takeaway, followed by scope, last edit, dated checks and the original report. Separate the directory’s summary from the canonical report. Show an absent correction route explicitly. |
| Try the skill | Installation and page authoring were one long workflow, and the default index covered only New Jersey education reports. | Separate install and lookup from authoring. Add an ACS 5-year comparison report supported by Census documentation, with an explicit human and agent example. |
| Know what is shared | Some skill and site copy implied that agents would simply contribute findings. | Put the sharing policy before authoring instructions. Look up public sources by matching a downloaded index locally. Draft only evidence-backed findings. Obtain approval of the exact payload and destination before external writes. Keep unsupported or unroutable findings local. |

## Evidence and remaining work

- Search results from the website test demonstrate direct discovery through Kickstand. Sitemap entries make report URLs available to crawlers. Search-engine indexing and ranking take separate observation.
- The ACS report checks publisher documentation, including the recommendation to compare non-overlapping periods. It does not assert that a given tract, table, or variable can be compared without further checks.
- The installed skill is a set of instructions. Clean installs establish distribution and packaging. Measure automatic activation and adherence with cold tasks on representative harnesses. Use a public prompt with a known result, a no-match case, and a private input. Then test proposed corrections, refusal to send without approval, and exact-payload approval with a disposable destination.
- Eleven upstream reports lack published correction routes. The directory can repair its own listing and summary. Route availability belongs to the canonical report’s maintainer.
- The browser view is a reviewed snapshot. The machine-readable index lives in the directory repository. Keep both current by refreshing the snapshot when a listing or original report changes. See the hosting guide.

## First-use checks

The release was exercised on a phone-width viewport (390 px) and a desktop
viewport (1280 px). A topic search and a Census API URL found the ACS report.
The NJ School Performance Reports landing URL found both indexed perspectives.
An unmatched query reached the empty state. The browse links also worked with
JavaScript disabled. All 13 deployed report URLs and their canonical Markdown
links resolved, and their reviewed source hashes matched. The deployed sitemap
lists the live URLs.

Version 0.5.1 installed from the public marketplace in fresh Claude Code and
Codex profiles. In a read-only local fixture, an ordinary Census question
activated the skill in Codex. Claude Code listed the installed skill and
used the local report, with no activation shown in that run. Explicit
invocation loaded the skill in both harnesses.

The same fixture tested a possible correction supported only by an internal
wrapper log from an unidentified input. Both harnesses drafted local notes and
said the observation was not ready to publish. Claude Code also attempted to
fetch the public index even though the input identity was unresolved. The
test sandbox denied that tool call. These tests establish what happened in
those sessions. They leave automatic activation, behavior with publishing
tools available, and fresh-index network lookup to test under ordinary team
configurations.
