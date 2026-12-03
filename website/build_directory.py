"""Build a browsable reading layer over a reviewed public directory snapshot."""

import json
import re
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

SITE_URL = "https://lavallee.github.io/kickstand"
DIRECTORY_REPO = "https://github.com/lavallee/kickstand-directory"


def fill(template: str, **fields: str) -> str:
    return re.sub(r"\{\{([a-z_]+)\}\}", lambda match: fields[match[1]], template)


def public_url(url: str) -> str:
    parsed = urlsplit(url)
    if parsed.scheme not in {"http", "https"} or not parsed.hostname or parsed.username:
        raise ValueError(f"Expected a public report link, got {url!r}")
    return escape(url, quote=True)


def build_directory(artifact: Path, site: Path) -> None:
    snapshot = json.loads((artifact / "directory-data.json").read_text(encoding="utf-8"))
    directory_template = (artifact / "directory.html").read_text(encoding="utf-8")
    report_template = (artifact / "directory-report.html").read_text(encoding="utf-8")
    entries = snapshot["entries"]
    slugs = [entry["slug"] for entry in entries]
    if len(set(slugs)) != len(slugs) or not all(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug) for slug in slugs):
        raise ValueError("Directory report slugs must be unique and kebab-case.")

    reports = site / "directory" / "reports"
    reports.mkdir(parents=True, exist_ok=True)
    cards = []
    for entry in entries:
        slug = entry["slug"]
        title = escape(entry["title"])
        takeaway = escape(entry["takeaway"])
        search = escape(" ".join((entry["search_terms"], entry["subject"], entry["publisher"], slug)))
        cards.append(f"""    <li data-search="{search}">
      <h2><a href="reports/{slug}.html">{title}</a></h2>
      <p>{takeaway}</p>
    </li>""")

        other_reports = [
            f'<li><a href="{other["slug"]}.html">{escape(other["title"])}</a></li>'
            for other in entries
            if other["subject_key"] == entry["subject_key"] and other["slug"] != slug
        ]
        related = ""
        if other_reports:
            related = f"<h2>Other reports on this source</h2><ul>{''.join(other_reports)}</ul>"

        facts = {
            "Report maintained by": entry["maintainer"],
            "Coverage in the report": entry["coverage"] or "See the original report for scope.",
            "Original report updated": entry["updated"] or "Date unavailable.",
            "Latest check listed in the report": entry["evidence_date"] or "The report lists no dated validation.",
            "Summary reviewed": snapshot["reviewed"],
        }
        fact_list = "".join(f"<dt>{label}</dt><dd>{escape(value)}</dd>" for label, value in facts.items())
        corrections = (
            f'<p><a href="{public_url(entry["corrections"])}">Report a correction to the original maintainer</a>.</p>'
            if entry["corrections"]
            else "<p>The original report does not list a public correction route.</p>"
        )
        corrections += f'<p>For a broken listing link or a mistake in this summary, <a href="{DIRECTORY_REPO}/issues">contact the Kickstand directory</a>.</p>'
        (reports / f"{slug}.html").write_text(
            fill(
                report_template, title=title, publisher=escape(entry["publisher"]), takeaway=takeaway,
                facts=f'<dl class="directory-facts">{fact_list}</dl>', related=related, corrections=corrections,
                report=public_url(entry["report"]), subject=public_url(entry["subject"]),
                canonical=f"{SITE_URL}/directory/reports/{slug}.html",
            ),
            encoding="utf-8",
        )

    for old_report in reports.glob("*.html"):
        if old_report.stem not in slugs:
            old_report.unlink()

    (site / "directory" / "index.html").write_text(
        fill(directory_template, reports="\n".join(cards), collection=escape(snapshot["collection"]),
             canonical=f"{SITE_URL}/directory/"),
        encoding="utf-8",
    )
    sitemap = fill((artifact / "sitemap.xml").read_text(encoding="utf-8"), site_url=SITE_URL)
    report_urls = "".join(
        f"  <url><loc>{SITE_URL}/directory/reports/{slug}.html</loc></url>\n"
        for slug in slugs
    )
    (site / "sitemap.xml").write_text(sitemap.replace("</urlset>", f"{report_urls}</urlset>"), encoding="utf-8")
    robots = fill((artifact / "robots.txt").read_text(encoding="utf-8"), site_url=SITE_URL)
    (site / "robots.txt").write_text(robots, encoding="utf-8")
