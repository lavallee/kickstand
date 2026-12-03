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

The Pages settings use the `gh-pages` branch and its root directory. The default
Pages URL is [lavallee.github.io/kickstand](https://lavallee.github.io/kickstand/).
To attach the custom domain, set `kickstand.fyi` in the repository’s Pages
settings. The Cloudflare DNS records at the apex use GitHub Pages’ four IPv4
addresses with proxying disabled. Confirm that Pages accepts the DNS records and
has issued the certificate, then enable HTTPS enforcement. Set `SITE_URL` in
`website/build_directory.py` to the new origin, rebuild and deploy. Check the
public routes and sitemap on the custom domain. See the [GitHub Pages custom-domain guide](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site).

## Refresh public dataset summaries

`website/directory-data.json` records the reviewed directory commit and the
SHA-256 of each public report used. When a listing changes, fetch that revision
of the directory and the canonical Markdown. Use the existing validator’s
`export` command to confirm scope, dates and correction routes. Review the
human takeaway against the report, then update the snapshot. Keep the
original maintainer’s correction route separate from issues with the directory
or its summaries. The site builds offline from the checked-in snapshot.
