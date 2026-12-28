"""One way in: take a question and the person's situation, and hand back the right tool, briefly (stdlib only, no network).

As a command:  python3 mcp/guide.py "How many people died in crashes in Ohio?" [--offline] [--dataset nhtsa-fars] [--files a.csv b.zip]
"""

from __future__ import annotations

import argparse
import math
import os
import re
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from search import BM25, Index, _load, words  # noqa: E402

WEAK = 4.7  # below this, shared words are mostly chance; set on half of 443 real questions, checked on the other half
LIMIT = 4500  # characters; a small model loses the question in more than this
_LOCAL_RECIPE = Path(__file__).resolve().parent.parent / "docs" / "prepare-offline.md"
RECIPE = str(_LOCAL_RECIPE) if _LOCAL_RECIPE.is_file() else "https://kickstand.fyi/prepare-offline.md"
# Names and headings that settle which dataset a file is from. A guide's own download list can include another dataset's file.
EXTRA_FILES = {
    "acs-5year": [r"acsdt5y.*", r"acsst5y.*", r"acsdp5y.*", r"\d{4}5[a-z]{2}\d+.*\.zip"],
    "acs-1year": [r"acsdt1y.*", r"acsst1y.*", r"acsdp1y.*"],
    "nhtsa-fars": [r"fars\d{4}.*"],
    "census-saipe": [r"est\d{2}(all|us|[a-z]{2})\.(xls|xlsx|txt)"],
    "census-pep": [r"(co|nst|sub|cbsa)-est\d{4}.*"],
    "noaa-storm-events": [r"stormevents_(details|fatalities|locations).*"],
    "nces-ipeds": [r"(hd|ic|ef|effy|gr|sfa|adm|c|f)\d{4}[a-z0-9_]*\.(zip|csv)"],
    "irs-form-990-eo-bmf": [r"eo(\d|_[a-z]{2})\.csv"],
    "ed-college-scorecard": [r"(most-recent-cohorts|merged\d{4}).*"],
}
COLUMNS = {
    "cfpb-consumer-complaints": ["complaint", "timely", "consumer", "submitted", "issue", "product"],
    "fema-disaster-declarations": ["disasternumber", "ihprogramdeclared", "iaprogramdeclared", "incidenttype", "declarationtitle", "fipscountycode"],
    "nhtsa-fars": ["st_case", "ve_total", "permvit", "fatals", "inj_sev", "drunk_dr"],
    "nces-ipeds": ["unitid", "instnm", "iclevel", "grcohrt", "ret_pcf", "sector"],
    "ed-college-scorecard": ["unitid", "opeid6", "preddeg", "highdeg", "md_earn_wne_p10", "npt4_pub"],
    "noaa-storm-events": ["event_id", "episode_id", "deaths_direct", "event_type", "state_fips"],
    "irs-form-990-eo-bmf": ["subsection", "ntee_cd", "deductibility", "ruling", "asset_cd"],
}
CHECK_AGAIN = (
    "Before you answer, check the work again from the start: the right file and year, each thing counted once, "
    "every part of the question kept, and the total against a published one. Say what you could not check."
)


def cut(text: str, n: int) -> str:
    text = " ".join(str(text or "").split())
    if len(text) <= n:
        return text
    part = text[:n]
    stop = max(part.rfind(". "), part.rfind("; "))
    return part[: stop + 1] if stop > n * 0.5 else part.rsplit(" ", 1)[0] + " ..."


def number(x) -> str:
    return f"{x:,}" if isinstance(x, (int, float)) else str(x)


class Guide:
    def __init__(self, index: Index | None = None, tables: str | None = None) -> None:
        self.ix = index or Index()
        self.words = _load("lookup-words.json", {})
        self.consolidators = _load("consolidators-data.json", [])
        self.tables = Path(tables or os.environ.get("KICKSTAND_TABLES") or "/nonexistent")
        self.known = {d["slug"]: d for d in self.ix.datasets}
        self.corpus = {d["slug"]: d for d in self.ix.corpus}
        say, about = [], []
        for d in self.ix.datasets:
            w = self.words.get(d["slug"], {})
            say.append(f"{d['title']} {d['slug'].replace('-', ' ')} " + " . ".join(w.get("say") or []))
            about.append(w.get("answers") or "")
        self.by_say, self.by_about = BM25(say, b=0.5), BM25(about, b=0.5)

    # --- choosing ---------------------------------------------------------------------------------

    def rank(self, question: str) -> list[tuple[float, dict]]:
        """Best first, by shared words. Divided by length so that a long question doesn't look like a good match."""
        q = set(words(question))
        if not q:
            return []
        a, b, c = self.by_say.scores(question), self.by_about.scores(question), self.ix.by_dataset.scores(question)
        rows = [(x + y + z, d) for x, y, z, d in zip(a, b, c, self.ix.datasets)]
        rows = [(s / math.sqrt(len(q)), d) for s, d in rows if s > 0]
        return sorted(rows, key=lambda r: (-r[0], r[1]["slug"]))

    def _patterns(self, slug: str) -> list[str]:
        """File names we have downloaded, with years, dates and numbers left open so that a new edition still matches."""
        names = [Path(f["url"].split("?")[0]).name for f in self.ix.packs.get(slug, {}).get("route", {}).get("files", [])]
        return [open_name(n) for n in names if len(re.sub(r"[^a-z]", "", n.lower().rsplit(".", 1)[0])) >= 4]

    def from_files(self, files: list[str]) -> list[dict]:
        """Which datasets the person's own files look like. Each item is a file name, with its column headings after it if known."""
        found: dict[str, int] = {}
        for item in files:
            name = Path(item.split(" ")[0]).name.lower()
            hit = next((s for own in (EXTRA_FILES.get, self._patterns) for s in self.known if any(re.fullmatch(p, name) for p in own(s) or [])), None)
            if not hit:
                heads = {h.lower() for h in re.findall(r"[A-Za-z]\w{3,}", item)}
                best = max(((len(heads & set(c)), s) for s, c in COLUMNS.items()), default=(0, None))
                hit = best[1] if best[0] >= 3 else None
            if hit:
                found[hit] = found.get(hit, 0) + 1
        return [self.known[s] for s in sorted(found, key=lambda s: -found[s])]

    # --- writing ----------------------------------------------------------------------------------

    def start(self, question: str, dataset: str = "", offline: bool = False, files: list[str] | None = None) -> str:
        question = " ".join((question or "").split())
        if dataset:
            if dataset not in self.known:
                near = [d["slug"] for _, d in self.rank(dataset.replace("-", " "))[:4]]
                return f"Kickstand has no dataset called {dataset}." + (f" Did you mean: {', '.join(near)}?" if near else "")
            return self.detail(question, dataset, offline)
        mine = self.from_files(files) if files else []
        if len(mine) == 1:
            return self.detail(question, mine[0]["slug"], offline, "Your files look like this dataset. Check that they are.")
        if mine:
            order = {d["slug"]: n for n, (_, d) in enumerate(self.rank(question))}
            mine.sort(key=lambda d: order.get(d["slug"], 999))
            rest = "\n".join(self.line(d) for d in mine[1:4])
            return self.detail(question, mine[0]["slug"], offline, "Your files look like this dataset and the ones listed at the end.") + f"\n\nALSO IN YOUR FILES (call again with the name as `dataset`)\n{rest}"
        top = self.rank(question)[:6]
        ranked = [d for _, d in top] if top and top[0][0] >= WEAK else []
        return self.choose(question, ranked, offline)

    def line(self, d: dict) -> str:
        w = self.words.get(d["slug"], {})
        state = {"tested": "tested guide", "notes": "notes", "listed only": "link only"}[d["coverage"]]
        return f"- {d['slug']}: {d['title']} ({state}). {cut(w.get('answers'), 200)}".rstrip()

    def choose(self, question: str, ranked: list[dict], offline: bool) -> str:
        out = [f"QUESTION: {question}", ""]
        if ranked:
            out += [
                "CLOSEST MATCHES, found by shared words. Some won't fit.",
                *[self.line(d) for d in ranked],
                "",
                "NEXT: choose the one that holds the figures asked for, or that the question is about (how to get it, read it or join it). Call kickstand_start again with the same question and that name as `dataset`.",
                "Choose none if they only share a topic, or lack the place or period asked for. Then Kickstand has nothing for this. Say so, and:",
            ]
        else:
            out += ["Kickstand has nothing for this. That doesn't mean no data exists. What to do:"]
        return "\n".join(out + self.uncovered(question, offline))

    def uncovered(self, question: str, offline: bool) -> list[str]:
        out = []
        if offline:
            out.append("- Work from the files you have. Read the publisher's documentation first, and find out what one row is before counting.")
        else:
            out.append("- Find the agency that collects the figure and use its own file, not a copy on another site.")
            out.append("- Read its documentation first, and find out what one row is before counting.")
            hits = [c for c in self.consolidators if len(set(words(question)) & set(words(f"{c['name']} {c['domain']} {c['replaces_raw']}"))) >= 2][:2]
            out += [f"- {c['name']} may have this already cleaned: {c['home_url']}" for c in hits]
        out.append(f"- {CHECK_AGAIN}")
        out.append(f"- To take a public dataset offline, prepare it first: {RECIPE}")
        return out

    def detail(self, question: str, slug: str, offline: bool, lead: str = "") -> str:
        d, p, w = self.known[slug], self.ix.packs.get(slug), self.words.get(slug, {})
        out = [f"QUESTION: {question}", ""] if question else []
        out.append(f"DATASET: {d['title']}, {d['publisher']}. {cut(w.get('answers'), 220)}".strip())
        if lead:
            out.append(lead)
        if d["coverage"] == "listed only":
            out += [f"Kickstand has not examined this one. Start at {d['official_url']}", "", "HOW TO PROCEED", *self.uncovered(question, offline)]
            return "\n".join(out)
        ready = self.tables / slug
        if (ready / "READY.md").is_file():
            out += ["", f"CLEAN TABLES are on this computer in {ready}. Use them instead of the raw files. Read READY.md there first."]
        elif offline:
            out += ["", "Use the files you have; you have no clean tables for this one."]
        elif p:
            r = p["route"]
            out += ["", f"GET THE FILE ({p['edition']}): {cut(r['steps'], 600)}", *[f"  {f['url']}" for f in r["files"][:2]]]
        else:
            out += ["", f"GET THE FILE: start at {d['official_url']}"]
        if p:
            out += ["", f"ONE ROW IS: {cut(p['shape']['grain'], 300)}"]
        notes = self.ix.find_notes(question, dataset=slug, limit=3) if question else []
        notes = notes or self.ix.find_notes(dataset=slug, limit=3)
        out += ["", "WATCH FOR"]
        for n in notes:
            out.append(f"- {cut(n['observation'], 260)} DO THIS: {cut(n['action'], 260)}" + ("" if "measured" not in n else f" ({cut(n['measured'], 200)})"))
        if p and p["check_figures"]:
            best = max(p["check_figures"], key=lambda c: len(set(words(c["what"])) & set(words(question))))
            out += ["", f"CHECK YOUR TOTAL: {best['what']}: {number(best['published'])} {best.get('unit') or ''}, published at {best['published_url']}"]
        if p and p["not_for"]:
            out += ["", "IT CANNOT ANSWER: " + " / ".join(cut(n["question"], 110) for n in p["not_for"][:3])]
        if self.has_margins(slug):
            out += ["", "Comparing two survey estimates? Use kickstand_compare. Don't work out the margins by hand."]
        out += ["", CHECK_AGAIN]
        text = "\n".join(out)
        return text if len(text) <= LIMIT else cut_block(text)

    def has_margins(self, slug: str) -> bool:
        return slug.startswith("acs-") or slug == "census-saipe"


def cut_block(text: str) -> str:
    """Too long: drop the optional parts, never the question, the notes or the check."""
    for head in ("IT CANNOT ANSWER", "  http"):
        text = "\n".join(l for l in text.split("\n") if not l.startswith(head))
        if len(text) <= LIMIT:
            break
    return text


def open_name(name: str) -> str:
    """A pattern for one file name: digits may change, the rest may not. A copy marked (1) still matches."""
    stem, dot, ext = name.lower().partition(".")
    return re.sub(r"(?:\\?-)?\d+", r"[-\\d]*", re.escape(stem)) + r"(?: ?\(\d+\))?" + re.escape(dot + ext)


def compare(old: float, old_margin: float, new: float, new_margin: float, confidence: float = 90, margin_confidence: float = 90) -> str:
    """The Census Bureau's test of whether two independent survey estimates differ. Margins are as published."""
    z = {90: 1.645, 95: 1.96, 99: 2.576}
    if confidence not in z or margin_confidence not in z:
        raise ValueError("confidence must be 90, 95 or 99")
    if min(old_margin, new_margin) < 0:
        raise ValueError("A negative margin is a code, not a margin. Look it up in the documentation.")
    margin = math.hypot(old_margin, new_margin) * z[confidence] / z[margin_confidence]
    change = new - old
    real = abs(change) > margin + 1e-9
    return (
        f"Change: {change:.6g}. Margin of error for the change at {confidence:g} percent: {margin:.6g}. "
        + (f"The {'rise' if change > 0 else 'fall'} is larger than survey noise." if real else "The change could be survey noise. Don't report it as a rise or a fall.")
        + " This holds for surveys with separate samples; for ACS 5-year estimates, only compare periods that share no years."
    )


def headings(path: str) -> str:
    """A file's name and its first line, looking inside zips."""
    p, out = Path(path), [Path(path).name]
    try:
        if p.suffix.lower() == ".zip":
            with zipfile.ZipFile(p) as z:
                for n in z.namelist()[:60]:
                    out.append(Path(n).name)
                    if n.lower().endswith((".csv", ".txt", ".dat")) and len(out) < 30:
                        with z.open(n) as f:
                            out.append(f.read(4000).decode("latin-1").split("\n")[0])
        elif p.suffix.lower() in (".csv", ".txt", ".dat"):
            with open(p, encoding="latin-1") as f:
                out.append(f.readline(4000))
    except (OSError, zipfile.BadZipFile, RuntimeError):
        pass
    return " ".join(out)


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="From a question to the right public data, briefly.")
    a.add_argument("question")
    a.add_argument("--dataset", default="")
    a.add_argument("--offline", action="store_true")
    a.add_argument("--files", nargs="*", default=[])
    x = a.parse_args()
    print(Guide().start(x.question, x.dataset, x.offline, [headings(f) for f in x.files]))
