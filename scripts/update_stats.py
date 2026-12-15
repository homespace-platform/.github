"""Refresh the live statistics block in the organization profile READMEs.

Uses only the Python standard library and the public GitHub REST API.
Set GITHUB_TOKEN to raise the rate limit (the workflow does this).
Usage: python scripts/update_stats.py [--dry-run]
"""
import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timezone

ORG = "homespace-platform"
FILES = {"profile/README.md": "en", "profile/README.vi.md": "vi"}
START, END = "<!--STATS:START-->", "<!--STATS:END-->"
API = "https://api.github.com"

T = {
    "en": dict(repos="Repositories", commits="Commits", stars="Stars", langs="Languages", repo="Repository", lang="Main language",
               push="Last push", pie_c="Commits by repository", pie_l="Code by language", upd="Updated automatically"),
    "vi": dict(repos="Repo", commits="Commit", stars="Sao", langs="Ngôn ngữ", repo="Repo", lang="Ngôn ngữ chính",
               push="Push gần nhất", pie_c="Commit theo repo", pie_l="Mã nguồn theo ngôn ngữ", upd="Cập nhật tự động"),
}


def get(path):
    req = urllib.request.Request(API + path, headers={"Accept": "application/vnd.github+json", "User-Agent": "hs-profile-stats"})
    tok = os.environ.get("GITHUB_TOKEN")
    if tok:
        req.add_header("Authorization", f"Bearer {tok}")
    return urllib.request.urlopen(req, timeout=30)


def commit_count(repo, branch):
    # per_page=1 makes the "last" page number equal the commit count
    r = get(f"/repos/{ORG}/{repo}/commits?sha={branch}&per_page=1")
    m = re.search(r'[?&]page=(\d+)>; rel="last"', r.headers.get("Link", ""))
    return int(m.group(1)) if m else len(json.load(r))


def collect():
    repos = json.load(get(f"/orgs/{ORG}/repos?per_page=100&type=public"))
    rows, langs = [], {}
    for r in repos:
        if r["name"] == ".github" or r["archived"]:
            continue
        rows.append(dict(name=r["name"], lang=r["language"] or "-", stars=r["stargazers_count"],
                         pushed=r["pushed_at"][:10], commits=commit_count(r["name"], r["default_branch"])))
        for k, v in json.load(get(f"/repos/{ORG}/{r['name']}/languages")).items():
            langs[k] = langs.get(k, 0) + v
    rows.sort(key=lambda x: -x["commits"])
    return rows, langs


def render(rows, langs, lang):
    t = T[lang]
    total = sum(r["commits"] for r in rows)
    lsum = sum(langs.values()) or 1
    top = sorted(langs.items(), key=lambda kv: -kv[1])[:8]
    other = lsum - sum(v for _, v in top)
    out = [f"| {t['repos']} | {t['commits']} | {t['stars']} | {t['langs']} |", "|:-:|:-:|:-:|:-:|",
           f"| **{len(rows)}** | **{total:,}** | **{sum(r['stars'] for r in rows)}** | **{len(langs)}** |", "",
           f"| {t['repo']} | {t['lang']} | {t['commits']} | {t['push']} |", "|---|---|--:|---|"]
    out += [f"| [`{r['name']}`](https://github.com/{ORG}/{r['name']}) | {r['lang']} | {r['commits']} | {r['pushed']} |" for r in rows]
    out += ["", "```mermaid", f"pie showData title {t['pie_c']}"] + [f'    "{r["name"]}" : {r["commits"]}' for r in rows] + ["```", "",
            "```mermaid", f"pie title {t['pie_l']}"] + [f'    "{k}" : {round(v * 100 / lsum, 1)}' for k, v in top]
    if other > 0:
        out.append(f'    "Other" : {round(other * 100 / lsum, 1)}')
    out += ["```", "", f"<sub>{t['upd']} · {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC</sub>"]
    return "\n".join(out)


def main():
    dry = "--dry-run" in sys.argv
    rows, langs = collect()
    for path, lang in FILES.items():
        if not os.path.exists(path):
            continue
        txt = open(path, encoding="utf-8").read()
        if START not in txt or END not in txt:
            sys.exit(f"markers missing in {path}")
        txt = re.sub(r"(?<=/badge/repositories-)\d+", str(len(rows)), txt)
        new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: f"{START}\n{render(rows, langs, lang)}\n{END}", txt, flags=re.S)
        if dry:
            print(render(rows, langs, lang))
        else:
            open(path, "w", encoding="utf-8", newline="\n").write(new)


if __name__ == "__main__":
    main()
