"""Ranked, offline search over Kickstand's datasets and notes (stdlib only, no network)."""

from __future__ import annotations

import json
import math
import re
from collections import Counter
from pathlib import Path

WEBSITE = Path(__file__).resolve().parent.parent / "website"
STOP = set(
    "a an and any are as at be been but by can could did do does for from get give had has have how i if in into is it "
    "its just like many me more most much my need of on or our out over per please said say see should show some tell "
    "than that the their them then there these they this those to up us use using want was way we were what when where "
    "whether which who why will with would you your vs versus data dataset file number numbers find".split()
)


def words(text: str) -> list[str]:
    """Lowercase tokens with light suffix stripping; keeps codes such as -9999 and b25002."""
    out = []
    for w in re.findall(r"-?\d[\w.]*\w|\w+", text.lower().replace("’", "'")):
        if w in STOP or len(w) < 2:
            continue
        if w.isalpha() and len(w) > 4:
            for suffix in ("ies", "ing", "ed", "es", "s"):
                if w.endswith(suffix) and len(w) - len(suffix) >= 3 and not w.endswith("ss"):
                    w = w[: -len(suffix)] + ("y" if suffix == "ies" else "")
                    break
            w = w.rstrip("e") if len(w) > 4 else w
        out.append(w)
    return out


class BM25:
    def __init__(self, docs: list[str], k1: float = 1.2, b: float = 0.75):
        self.tf = [Counter(words(d)) for d in docs]
        self.len = [sum(t.values()) for t in self.tf]
        self.avg = (sum(self.len) / len(docs)) if docs else 1
        df = Counter(w for t in self.tf for w in t)
        self.idf = {w: math.log(1 + (len(docs) - n + 0.5) / (n + 0.5)) for w, n in df.items()}
        self.k1, self.b = k1, b

    def scores(self, query: str) -> list[float]:
        q = set(words(query))
        out = []
        for t, n in zip(self.tf, self.len):
            norm = self.k1 * (1 - self.b + self.b * n / self.avg)
            out.append(sum(self.idf[w] * t[w] * (self.k1 + 1) / (t[w] + norm) for w in q if w in t))
        return out


def _load(name: str, default):
    path = WEBSITE / name
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else default


class Index:
    def __init__(self) -> None:
        self.corpus = _load("corpus-data.json", [])
        self.packs = {p["slug"]: p for p in _load("packs-data.json", [])}
        roadmap = {r["slug"]: r for r in _load("roadmap-data.json", [])}
        live = {d["slug"]: d for d in self.corpus}
        self.datasets, texts = [], []
        for slug in list(live) + [s for s in roadmap if s not in live]:
            d, r, p = live.get(slug), roadmap.get(slug, {}), self.packs.get(slug, {})
            title = (d or r)["title"]
            head = f"{slug.replace('-', ' ')} {title} {(d or r)['publisher']} {(d or r)['domain']}"
            asks = " ".join((r.get("civic_questions") or {}).values())
            asks += " " + " ".join(a["question"] + " " + a["use"] for a in p.get("answers", []))
            traps = " ".join(i["observation"] for i in d["items"]) if d else r.get("known_gotcha_hint", "")
            # Names count three times, the questions a dataset answers twice, its notes once.
            texts.append(" ".join([head] * 3 + [asks] * 2 + [traps]))
            self.datasets.append(
                {
                    "slug": slug,
                    "title": title,
                    "publisher": (d or r)["publisher"],
                    "official_url": p.get("route", {}).get("start_page") or (d or {}).get("home_url") or r.get("official_url"),
                    "coverage": "tested" if p else "notes" if d else "listed only",
                }
            )
        self.by_dataset = BM25(texts, b=0.4)
        self.notes = [(d, i) for d in self.corpus for i in d["items"]]
        self.by_note = BM25(
            [f"{d['slug'].replace('-', ' ')} {d['title']} {i['issue_type'].replace('-', ' ')} {i['observation']} {i['action']}" for d, i in self.notes]
        )

    def find_datasets(self, question: str, limit: int = 3) -> list[dict]:
        ranked = sorted(zip(self.by_dataset.scores(question), self.datasets), key=lambda x: (-x[0], x[1]["slug"]))
        return [d for s, d in ranked if s > 0][:limit]

    def find_notes(self, query: str = "", dataset: str = "", family: str = "", limit: int = 8) -> list[dict]:
        scores = self.by_note.scores(query) if query else [1.0] * len(self.notes)
        # Unscoped searches stay inside the datasets the words point to; otherwise a question about
        # something we do not cover returns confident notes about something else.
        near = {d["slug"] for d in self.find_datasets(query, 3)} if query and not dataset else None
        exact = any(d["slug"] == dataset.lower() for d in self.corpus)
        rows = []
        for n, (s, (d, i)) in enumerate(zip(scores, self.notes)):
            if s <= 0 or (family and i["family"] != family) or (near is not None and d["slug"] not in near):
                continue
            if dataset and (d["slug"] != dataset.lower() if exact else dataset.lower() not in f"{d['slug']} {d['title']}".lower()):
                continue
            # A note tried on the real file outranks an equal match that was only read.
            rows.append((-(s * (1.15 if i.get("tested") else 1)), n, d, i))
        rows.sort(key=lambda x: x[:2])
        return [{"dataset": d["slug"], **note_view(i)} for _, _, d, i in rows[:limit]]

    def start(self, question: str, limit: int = 3) -> list[dict]:
        out = []
        for d in self.find_datasets(question, limit):
            view, p = dict(d), self.packs.get(d["slug"])
            if p:
                r = p["route"]
                view["get_the_file"] = {k: r[k] for k in ("access", "steps", "breaks", "latest_check")}
                view["get_the_file"]["files_we_downloaded"] = [f["url"] for f in r["files"]]
                view["edition_tested"] = p["edition"]
                view["one_row_is"] = p["shape"]["grain"]
                view["read_as"] = p["shape"]["read_as"]
                view["check_your_total"] = [
                    {k: c[k] for k in ("what", "computed", "published", "unit", "published_url", "difference") if c.get(k) not in (None, "")}
                    for c in p["check_figures"]
                ]
                view["cannot_answer"] = p["not_for"]
            view["notes"] = [] if d["coverage"] == "listed only" else (
                self.find_notes(question, dataset=d["slug"], limit=4) or self.find_notes(dataset=d["slug"], limit=4)
            )
            if d["coverage"] == "listed only":
                view["warning"] = "Kickstand has not examined this dataset. The link is a starting point, not an endorsement."
            out.append(view)
        return out


def note_view(i: dict) -> dict:
    keys = ("id", "family", "issue_type", "observation", "action", "source_url", "retrieved")
    out = {k: i.get(k) for k in keys}
    if i.get("tested"):
        out["measured"] = i["tested"]["says"]
    out["checked"] = "tried on the real file" if i.get("reproduced") == "yes" else "read in the source, not tried on data"
    return out
