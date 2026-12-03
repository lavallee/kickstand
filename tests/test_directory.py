import json
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

WEBSITE = Path(__file__).resolve().parents[1] / "website"
sys.path.insert(0, str(WEBSITE))

from build_directory import SITE_URL, build_directory, public_url


class DirectoryTest(unittest.TestCase):
    def test_reports_have_stable_links_and_preserve_correction_context(self):
        entries = json.loads((WEBSITE / "directory-data.json").read_text())["entries"]
        with TemporaryDirectory() as tmp:
            site = Path(tmp)
            build_directory(WEBSITE, site)
            listing = (site / "directory" / "index.html").read_text()
            sitemap = (site / "sitemap.xml").read_text()
            robots = (site / "robots.txt").read_text()
            self.assertIn(f"Sitemap: {SITE_URL}/sitemap.xml", robots)
            for entry in entries:
                report = f'reports/{entry["slug"]}.html'
                html = (site / "directory" / report).read_text()
                self.assertIn(report, listing)
                self.assertIn(f"<loc>{SITE_URL}/directory/{report}</loc>", sitemap)
                self.assertIn(f'rel="canonical" href="{SITE_URL}/directory/{report}"', html)
                self.assertIn(public_url(entry["report"]), html)
                self.assertIn(public_url(entry["subject"]), html)
                if entry["corrections"]:
                    self.assertIn("Report a correction to the original maintainer", html)
                else:
                    self.assertIn("does not list a public correction route", html)
                self.assertNotIn("{{", html)
            spr = (site / "directory/reports/spr.html").read_text()
            self.assertIn('href="spr-discipline-safety.html"', spr)

    def test_external_links_reject_active_schemes_and_user_info(self):
        for url in ("javascript:alert(1)", "https://someone:secret@public.example/report"):
            with self.assertRaises(ValueError):
                public_url(url)
