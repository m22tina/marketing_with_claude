#!/usr/bin/env python3
"""Write the copy-paste prompt that hands every job to an AI coding agent.

Usage:
  python3 fix_prompt.py --report seo-audit-example.com.json [--sheet seo-audit-example.com.xlsx] [--crawl crawl/] [--out prompt.txt]

Reads the jobs (J01, J02...) from the report JSON and writes one prompt in fix order:
where the audit files are and how to read them, how to work, then each job with why,
pages, evidence, the exact spreadsheet rows to open, steps and the check that proves it's done.
With --sheet, every job points at its rows in the spreadsheet (Jobs, Job URLs, Checks).
The audit doc puts this prompt under its plain-language part (build_doc.py).
"""
import argparse, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_workbook import collect_jobs, plain, sections  # noqa: E402

RULES = """How to work:
- Do the jobs in order. Finish and check one job before starting the next.
- Before you change anything for a job, open its rows in the spreadsheet (listed under "In the spreadsheet") so you see every page it touches, not only the examples here.
- For each job, first find where the problem comes from (CMS setting, theme or template, CDN or redirect rules, code) and say so in one line.
- Make the smallest change that fixes every page listed. Don't touch pages that aren't listed.
- Never change the URL of a page that already gets search traffic, and never redirect removed pages to the homepage.
- Before pointing a link or redirect at a page, open it and make sure it returns 200 and serves the same purpose.
- If you can't reach the system a job needs (for example the CDN or the site builder), stop that job, say exactly what access you need, and go on to the next.
- When you finish, report for each job: what you changed, where, and the result of its "Done when" check."""


def sheet_index(path):
    """Row numbers per job in the spreadsheet: Jobs row, Job URLs rows, Checks rows."""
    idx = {}
    if not path or not os.path.exists(path):
        return idx
    try:
        import openpyxl
    except ImportError:
        return idx
    wb = openpyxl.load_workbook(path, read_only=True)
    def rows(tab):
        if tab not in wb.sheetnames:
            return []
        ws = wb[tab]
        it = ws.iter_rows(values_only=True)
        head = list(next(it, []) or [])
        return [(i, dict(zip(head, r))) for i, r in enumerate(it, 2)]
    for i, r in rows("Jobs"):
        if r.get("Job"):
            idx.setdefault(r["Job"], {})["jobs_row"] = i
    for i, r in rows("Job URLs"):
        j = r.get("Job")
        if j:
            d = idx.setdefault(j, {})
            d.setdefault("url_rows", []).append(i)
    for i, r in rows("Checks"):
        j = r.get("Job")
        if j:
            idx.setdefault(j, {}).setdefault("checks", []).append((r.get("Check"), i, r.get("Result")))
    return idx


def files_block(report, report_path, sheet):
    files = {f.get("kind"): f.get("href") for f in report.get("files", []) if isinstance(f, dict)}
    sheet_name = os.path.basename(sheet) if sheet else files.get("sheet")
    data = os.path.basename(report_path)
    L = ["The audit files (they sit in the same folder as this prompt; if you can't find them, ask me before you start):"]
    if sheet_name:
        L += [f"- {sheet_name}: the spreadsheet with every detail. Tabs:",
              "    Jobs: one row per job, with steps and \"Done when\".",
              "    Job URLs: every page each job touches. Column A is the job id, so filter on it.",
              "    All URLs: everything the crawler recorded per URL (status, canonical, title, words, links in).",
              "    Page checks: each page against each check; the last column, Fails, lists what fails on that page.",
              "    Checks: every check the audit ran, its result, what was seen, and the job it belongs to.",
              "    Search data: Google clicks, impressions and position per page.",
              f"  Read it with Python: import pandas as pd; pd.read_excel(\"{sheet_name}\", sheet_name=\"Job URLs\") (or openpyxl)."]
    L += [f"- {data}: the same findings as JSON. Jobs are the items with a \"job\" field inside sections[].items[]."]
    if files.get("doc"):
        L += [f"- {files['doc']}: the audit explained in plain words, if you need the background."]
    return "\n".join(L)


def rows_text(rows):
    rows = sorted(rows)
    if not rows:
        return ""
    if rows == list(range(rows[0], rows[-1] + 1)):
        return f"row {rows[0]}" if len(rows) == 1 else f"rows {rows[0]} to {rows[-1]}"
    return "rows " + ", ".join(map(str, rows))


def job_block(j, by_job, sidx, sheet_name, max_urls=40):
    L = ["=" * 60, f"{j['job']}: {plain(j.get('title'))}",
         f"Priority: {j.get('severity', '').capitalize()}. Who: {j.get('owner', '')}. Time: {j.get('effort', '')}."]
    if j.get("why"):
        L += ["", "Why it matters: " + plain(j["why"])]
    urls = list(j.get("urls") or [])
    for e in j.get("evidence") or []:
        if e.get("url") and e["url"] not in urls:
            urls.append(e["url"])
    for u in by_job.get(j["job"], []):
        if u not in urls:
            urls.append(u)
    s = sidx.get(j["job"], {})
    if sheet_name and s:
        L += ["", f"In the spreadsheet ({sheet_name}):"]
        if s.get("jobs_row"):
            L.append(f"- Jobs tab, row {s['jobs_row']}: the full job.")
        if s.get("url_rows"):
            L.append(f"- Job URLs tab, {rows_text(s['url_rows'])} ({len(s['url_rows'])} pages): every page to fix.")
        if s.get("checks"):
            L.append("- Checks tab: " + "; ".join(f"{c} (row {r}, {res})" for c, r, res in s["checks"]) + ".")
    if urls:
        L += ["", f"Pages ({len(urls)}):"] + [f"- {u}" for u in urls[:max_urls]]
        if len(urls) > max_urls:
            L.append(f"- and {len(urls) - max_urls} more in the Job URLs tab, rows for {j['job']}")
    ev = [e for e in j.get("evidence") or [] if e.get("code") or e.get("text")]
    if ev:
        L += ["", "What the audit saw:"]
        for e in ev:
            L += [f"{plain(e.get('label') or 'Evidence')}" + (f" ({e['url']})" if e.get("url") else "") + ":", plain(e.get("code") or e.get("text"))]
    if j.get("fix"):
        L += ["", "What to change: " + plain(((j.get("fix_title") or "").rstrip(".") + ". " if j.get("fix_title") else "") + j["fix"])]
    if j.get("code"):
        L += ["", (j.get("codeLabel") or "Use this") + ":", j["code"]]
    if j.get("steps"):
        L += ["", "Steps:"] + [f"{n + 1}. {plain(x)}" for n, x in enumerate(j["steps"])]
    if j.get("verify"):
        L += ["", "Done when: " + plain(j["verify"])]
    return "\n".join(L)


def build(report_path, sheet=None, max_urls=40, only=None):
    report = json.load(open(report_path))
    meta = report.get("meta", {})
    site = meta.get("url") or meta.get("site") or "the site"
    jobs = collect_jobs(report)
    if only:
        jobs = [j for j in jobs if j["job"] in only]
    files = {f.get("kind"): f.get("href") for f in report.get("files", []) if isinstance(f, dict)}
    sheet_name = os.path.basename(sheet) if sheet else files.get("sheet")
    sidx = sheet_index(sheet)
    by_job = {}
    for s in sections(report, "explorer"):
        for p in s.get("pages", []):
            for i in p.get("issues") or []:
                if i.get("job"):
                    by_job.setdefault(i["job"], [])
                    if p["url"] not in by_job[i["job"]]:
                        by_job[i["job"]].append(p["url"])
    n = f"There are {len(jobs)} jobs, in the order to do them." if len(jobs) > 1 else "This is one job from it."
    L = [f"Fix the SEO problems found in an audit of {site}. {n}", "", files_block(report, report_path, sheet), "", RULES]
    for j in jobs:
        L += ["", job_block(j, by_job, sidx, sheet_name, max_urls)]
    L += ["", "=" * 60, "When every job is done or blocked, give me a short table: job, what changed, where, check result, anything still blocked."]
    return "\n".join(L), jobs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", required=True)
    ap.add_argument("--sheet", help="the audit spreadsheet, so each job points at its rows")
    ap.add_argument("--crawl", help="unused, kept for older commands")
    ap.add_argument("--max-urls", type=int, default=40, help="pages listed per job before pointing to the spreadsheet")
    ap.add_argument("--out")
    a = ap.parse_args()
    text, jobs = build(a.report, a.sheet, a.max_urls)
    if a.out:
        open(a.out, "w").write(text)
        print(f"wrote {a.out} ({len(text):,} characters, {len(jobs)} jobs)")
    else:
        print(text)


if __name__ == "__main__":
    main()
