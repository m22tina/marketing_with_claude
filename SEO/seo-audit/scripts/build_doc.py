#!/usr/bin/env python3
"""Build the audit doc: the findings explained for anyone, then one prompt that fixes everything.

  python3 build_doc.py --report seo-audit-example.com.json --doc doc.json \
      [--sheet seo-audit-example.com.xlsx] [--report-href seo-audit-example.com.html] \
      --html seo-audit-example.com-doc.html [--md seo-audit-example.com-doc.md]

doc.json is the plain-words part, written by you (see SKILL.md, "The audit doc"):
  {
    "headline": "one sentence: the whole audit for someone who reads nothing else",
    "found": [{"label": "The big one", "text": "..."}, {"label": "The costly one", "text": "..."}, {"label": "The good news", "text": "..."}],
    "looked_at": "what the audit covered, in one sentence with numbers",
    "jobs": {"J01": {"title": "plain title", "happening": "...", "matters": "...", "do": "..."}},
    "also": "optional paragraph",
    "not_checked": ["...", "..."]
  }
Everything else (priority, who, time, pages, steps, "done when", spreadsheet rows,
the fix prompt) comes from the report JSON and the spreadsheet, so all files agree.
The HTML is one self-contained page: same look as the report (white, one orange accent,
no logos), a fix list you can filter and tick off, a card per job with its steps,
pages and links into the report and spreadsheet, and the prompt with a copy button.
"""
import argparse, html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build_workbook import collect_jobs, plain, sections  # noqa: E402
from fix_prompt import build as build_prompt, sheet_index, rows_text  # noqa: E402

E = html.escape
SEV = {"critical": "Fix today", "high": "Fix this week", "medium": "Fix this month", "low": "When you can"}


def font_css():
    try:
        t = open(os.path.join(HERE, "..", "assets", "report.html")).read()
        return "\n".join(re.findall(r"@font-face\{[^}]*\}", t))
    except OSError:
        return ""


def logo_tag(meta, px):
    u = meta.get("logo") or ""
    if not re.match(r"^data:image/(png|x-icon|vnd\.microsoft\.icon|svg\+xml|jpeg|webp|gif);base64,", u):
        return ""
    return f'<img src="{E(u)}" alt="" style="width:{px}px;height:{px}px;border-radius:{px // 4}px;object-fit:contain;vertical-align:{-px // 6}px;margin-right:{px // 3}px">'


def inline(t):
    t = E(t or "")
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    return t


def gather(a):
    report = json.load(open(a.report))
    doc = json.load(open(a.doc))
    meta = report.get("meta", {})
    files = {f.get("kind"): f for f in report.get("files", []) if isinstance(f, dict) and f.get("href")}
    sheet_name = os.path.basename(a.sheet) if a.sheet else (files.get("sheet") or {}).get("href")
    rhref = a.report_href if a.report_href is not None else os.path.basename(a.report)[:-5] + ".html"
    hero = (sections(report, "hero") or [{}])[0]
    jobs = collect_jobs(report)
    sidx = sheet_index(a.sheet)
    pages = {}
    for s in sections(report, "explorer"):
        for p in s.get("pages", []):
            for i in p.get("issues") or []:
                if i.get("job"):
                    pages.setdefault(i["job"], [])
                    if p["url"] not in pages[i["job"]]:
                        pages[i["job"]].append(p["url"])
    out = []
    for j in jobs:
        d = doc.get("jobs", {}).get(j["job"], {})
        urls = list(j.get("urls") or [])
        for u in pages.get(j["job"], []):
            if u not in urls:
                urls.append(u)
        s = sidx.get(j["job"], {})
        n = len(s.get("url_rows") or []) or len(urls)
        out.append({**j, "plain": d, "pages": urls, "n_pages": n, "sheet": s,
                    "prompt": build_prompt(a.report, a.sheet, only=[j["job"]])[0]})
    prompt = build_prompt(a.report, a.sheet)[0]
    return report, doc, meta, files, sheet_name, rhref, hero, out, prompt


def to_md(a, g):
    report, doc, meta, files, sheet_name, rhref, hero, jobs, prompt = g
    site = meta.get("site") or meta.get("url")
    L = [f"# SEO audit of {site}", "", meta.get("date", ""), ""]
    links = [f"[Report]({rhref})"] if rhref else []
    links += [f"[Spreadsheet]({sheet_name})"] if sheet_name else []
    links += [f"[Fix prompt]({files['prompt']['href']})"] if files.get("prompt") else []
    if links:
        L += ["Files: " + " · ".join(links) + ". Job numbers (J01, J02...) are the same everywhere.", ""]
    L += [f"**{doc.get('headline', '')}**", ""] if doc.get("headline") else []
    L += ["## What we found", ""]
    for f in doc.get("found", []):
        L += [f"**{f['label']}.** {f['text']}", ""]
    if doc.get("looked_at"):
        L += [f"**What we looked at.** {doc['looked_at']}", ""]
    L += ["## What to fix, in order", "", "| | Fix | When | Who | Time |", "|---|---|---|---|---|"]
    for j in jobs:
        L.append(f"| {j['job']} | {j['plain'].get('title') or plain(j.get('title'))} | {SEV.get(j.get('severity'), '')} | {j.get('owner', '')} | {j.get('effort', '')} |")
    L.append("")
    for j in jobs:
        p = j["plain"]
        L += [f"### {j['job']}. {p.get('title') or plain(j.get('title'))}", "",
              f"{SEV.get(j.get('severity'), '')} · {j.get('owner', '')} · {j.get('effort', '')} · {j['n_pages']} page{'s' if j['n_pages'] != 1 else ''}", ""]
        for key, lab in (("happening", "What's happening"), ("matters", "Why it matters"), ("do", "What to do")):
            if p.get(key):
                L += [f"**{lab}.** {p[key]}", ""]
        if j.get("steps"):
            L += ["**Step by step**", ""] + [f"{n + 1}. {plain(x)}" for n, x in enumerate(j["steps"])] + [""]
        if j.get("verify"):
            L += [f"**You'll know it worked when** {plain(j['verify'])}", ""]
        s = j["sheet"]
        if sheet_name and s.get("url_rows"):
            L += [f"Every page: {sheet_name}, Job URLs tab, {rows_text(s['url_rows'])}.", ""]
    if doc.get("also"):
        L += ["## Also worth knowing", "", doc["also"], ""]
    if doc.get("not_checked"):
        L += ["## What we couldn't check", ""] + [f"- {x}" for x in doc["not_checked"]] + [""]
        if doc.get("offer"):
            L += [doc["offer"] + (f" {doc['offer_href']}" if doc.get("offer_href") else ""), ""]
    L += ["## Fix it all with your AI agent", "",
          "Put this prompt in Claude Code, Cursor or Codex, opened in the folder with the audit files. It works through the jobs in order, reads the spreadsheet for every page, and stops to ask when it needs access.", "",
          "```text", prompt, "```", ""]
    return "\n".join(L)


CSS = """
:root{--p:#FF4F30;--pt:#C9361B;--ps:#fff4f1;--pm:#ffb4a6;--fg:#121212;--fg2:#5f5f5f;--fg3:#8f8f8f;--line:#ececec;--tray:#f6f6f7;--bg:#fff;
--font:'Geist','Inter',ui-sans-serif,system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;--mono:ui-monospace,'SF Mono',Menlo,Consolas,monospace}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:84px}
body{margin:0;background:var(--bg);color:var(--fg);font:16.5px/1.6 var(--font);-webkit-font-smoothing:antialiased}
a{color:var(--pt)}code{font-family:var(--mono);font-size:.88em;background:var(--tray);padding:1px 5px;border-radius:5px}
.top{position:sticky;top:0;z-index:10;background:rgba(255,255,255,.9);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.top .in{max-width:1180px;margin:0 auto;padding:14px 28px;display:flex;align-items:center;gap:18px}
.top .site{font-weight:600;letter-spacing:-.01em}.top .sp{flex:1}
.pill{display:inline-flex;align-items:center;gap:6px;font-size:14px;font-weight:500;color:var(--pt);text-decoration:none;border:1px solid var(--pm);background:var(--ps);padding:6px 13px;border-radius:999px}
.pill:hover{border-color:var(--p)}
.wrap{max-width:1180px;margin:0 auto;padding:0 28px;display:grid;grid-template-columns:220px minmax(0,1fr);gap:56px}
nav.toc{position:sticky;top:84px;align-self:start;padding-top:56px;font-size:14px;max-height:calc(100vh - 100px);overflow:auto}
nav.toc a{display:block;color:var(--fg2);text-decoration:none;padding:5px 0 5px 12px;border-left:2px solid var(--line)}
nav.toc a:hover,nav.toc a.on{color:var(--fg);border-left-color:var(--p)}nav.toc .sub{padding-left:22px;font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
main{padding:56px 0 120px;min-width:0}
.eyebrow{font-size:13px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--pt)}
h1{font-size:44px;line-height:1.1;letter-spacing:-.03em;font-weight:600;margin:10px 0 14px}
.lead{font-size:21px;line-height:1.45;color:var(--fg);max-width:760px;margin:0 0 30px;letter-spacing:-.01em}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:0 0 12px}
.stat{border:1px solid var(--line);border-radius:14px;padding:16px 18px}.stat b{display:block;font-size:30px;font-weight:600;letter-spacing:-.02em;line-height:1.1}
.stat span{font-size:13.5px;color:var(--fg2)}.stat.hot b{color:var(--p)}
.meter{height:6px;background:var(--tray);border-radius:9px;margin:10px 0 6px;overflow:hidden}.meter i{display:block;height:100%;background:var(--p);border-radius:9px}
section{margin-top:72px}h2{font-size:30px;letter-spacing:-.02em;font-weight:600;margin:0 0 8px}
.sub2{color:var(--fg2);margin:0 0 24px}
.found{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.fc{border:1px solid var(--line);border-radius:16px;padding:22px}.fc:first-child{border-color:var(--pm);background:var(--ps)}
.fc .k{font-size:13px;font-weight:600;color:var(--pt);text-transform:uppercase;letter-spacing:.06em}.fc p{margin:8px 0 0;font-size:15.5px}
.looked{margin-top:14px;padding:16px 20px;background:var(--tray);border-radius:14px;font-size:15px;color:var(--fg2)}.looked b{color:var(--fg)}
.bar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:0 0 14px}
.chip{font:inherit;font-size:13.5px;border:1px solid var(--line);background:#fff;color:var(--fg2);padding:6px 12px;border-radius:999px;cursor:pointer}
.chip.on{background:var(--fg);color:#fff;border-color:var(--fg)}.bar .prog{margin-left:auto;font-size:14px;color:var(--fg2)}
.list{border:1px solid var(--line);border-radius:16px;overflow:hidden;margin-bottom:12px}
.row{display:grid;grid-template-columns:34px 56px minmax(0,1fr) 140px 100px 90px;align-items:center;gap:12px;padding:13px 18px;border-top:1px solid var(--line);text-decoration:none;color:var(--fg)}
.row:first-child{border-top:0}.row:hover{background:#fcfcfc}.row .t{font-weight:500}.row .m{font-size:14px;color:var(--fg2)}
.row.done .t{text-decoration:line-through;color:var(--fg3)}
.id{font-family:var(--mono);font-size:13px;font-weight:600;color:var(--fg2)}
.sev{font-size:13.5px;font-weight:500;display:inline-flex;align-items:center;gap:6px}.sev i{width:8px;height:8px;border-radius:50%;background:var(--fg3)}
.sev.critical i{background:var(--p)}.sev.high i{background:#ff8a6f}.sev.medium i{background:#f4b740}.sev.low i{background:#c9c9c9}
input.tick{width:18px;height:18px;accent-color:var(--p);cursor:pointer;margin:0}
.job{border:1px solid var(--line);border-radius:18px;padding:30px 32px;margin-top:18px}.job.done{opacity:.55}
.jh{display:flex;gap:16px;align-items:flex-start}.num{flex:none;width:44px;height:44px;border-radius:12px;background:var(--ps);color:var(--pt);display:grid;place-items:center;font-weight:600;font-family:var(--mono);font-size:14px}
.jh h3{font-size:23px;line-height:1.25;letter-spacing:-.015em;margin:2px 0 8px;font-weight:600}
.meta{display:flex;gap:16px;flex-wrap:wrap;font-size:14px;color:var(--fg2)}
.three{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:22px}
.three h4{margin:0 0 6px;font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:var(--fg3);font-weight:600}.three p{margin:0;font-size:15.5px}
.three div:last-child h4{color:var(--pt)}
details{margin-top:18px;border-top:1px solid var(--line);padding-top:14px}
summary{cursor:pointer;font-weight:500;font-size:15px;list-style:none;display:flex;align-items:center;gap:8px}summary::-webkit-details-marker{display:none}
summary::before{content:"+";width:20px;height:20px;border-radius:6px;background:var(--tray);display:grid;place-items:center;font-size:14px;color:var(--fg2)}
details[open] summary::before{content:"-"}
.in2{padding:12px 0 0 28px}.in2 ol{margin:0;padding-left:20px}.in2 li{margin:4px 0}
.urls{list-style:none;padding:0;margin:0;font-family:var(--mono);font-size:13px}.urls li{padding:3px 0;color:var(--fg2);word-break:break-all}
.ok{margin-top:12px;padding:12px 16px;border-radius:12px;background:#f3faf5;font-size:15px}.ok b{color:#1f7a3f}
.acts{display:flex;gap:10px;flex-wrap:wrap;margin-top:20px;align-items:center}
.btn{font:inherit;font-size:14px;font-weight:500;border:1px solid var(--line);background:#fff;color:var(--fg);padding:8px 14px;border-radius:10px;cursor:pointer;text-decoration:none;display:inline-flex;gap:6px;align-items:center}
.btn:hover{border-color:var(--fg3)}.btn.p{background:var(--p);border-color:var(--p);color:#fff}.btn.p:hover{background:#e5401f}
.nc{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}.nc div{border:1px dashed var(--pm);border-radius:14px;padding:16px;font-size:15px}
.offer{margin-top:14px;font-size:15px;color:var(--fg2)}
.howto{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-bottom:16px}.howto div{background:var(--tray);border-radius:14px;padding:16px;font-size:15px}.howto b{display:block;color:var(--pt);font-size:13.5px;margin-bottom:4px}
.pbox{position:relative;border:1px solid var(--line);border-radius:16px;background:#fbfbfb}
.pbox .ph{display:flex;align-items:center;gap:10px;padding:12px 16px;border-bottom:1px solid var(--line);font-size:14px;color:var(--fg2)}.pbox .ph .sp{flex:1}
.pbox pre{margin:0;padding:18px;white-space:pre-wrap;font:13px/1.55 var(--mono);max-height:520px;overflow:auto}
@media (max-width:980px){.wrap{grid-template-columns:1fr;gap:0}nav.toc{display:none}.stats{grid-template-columns:repeat(2,1fr)}.found,.three,.howto{grid-template-columns:1fr}
.row{grid-template-columns:28px 44px minmax(0,1fr);}.row .m{display:none}h1{font-size:34px}.top .pills{display:none!important}.job{padding:22px}}
@media print{.top,nav.toc,.bar,.acts,input.tick{display:none}.wrap{display:block}.pbox pre{max-height:none}}
"""

JS = r"""
const KEY = "audit-done:" + document.body.dataset.site;
let saved = []; try { saved = JSON.parse(localStorage.getItem(KEY) || "[]"); } catch {}
const done = new Set(saved);
const sync = () => {
  document.querySelectorAll("[data-job]").forEach(el => el.classList.toggle("done", done.has(el.dataset.job)));
  document.querySelectorAll("input.tick").forEach(c => c.checked = done.has(c.dataset.id));
  document.querySelector(".prog").textContent = `${done.size} of ${document.querySelectorAll(".job").length} done`;
  try { localStorage.setItem(KEY, JSON.stringify([...done])); } catch {}
};
document.addEventListener("change", e => { if (e.target.matches("input.tick")) { e.target.checked ? done.add(e.target.dataset.id) : done.delete(e.target.dataset.id); sync(); } });
document.querySelectorAll(".row input.tick").forEach(c => c.addEventListener("click", e => e.stopPropagation()));
document.querySelectorAll(".chip").forEach(ch => ch.addEventListener("click", () => {
  document.querySelectorAll(".chip").forEach(x => x.classList.toggle("on", x === ch));
  const f = ch.dataset.f;
  document.querySelectorAll(".row,.job").forEach(el => el.style.display = (f === "all" || el.dataset.who === f) ? "" : "none");
}));
document.querySelectorAll("[data-copy]").forEach(b => b.addEventListener("click", async () => {
  const t = document.getElementById(b.dataset.copy).textContent;
  try { await navigator.clipboard.writeText(t); } catch { const a = document.createElement("textarea"); a.value = t; document.body.append(a); a.select(); document.execCommand("copy"); a.remove(); }
  const o = b.textContent; b.textContent = "Copied"; setTimeout(() => b.textContent = o, 1600);
}));
const links = [...document.querySelectorAll("nav.toc a")];
if ("IntersectionObserver" in window) {
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) links.forEach(l => l.classList.toggle("on", l.getAttribute("href") === "#" + e.target.id)); }), { rootMargin: "-20% 0px -70% 0px" });
  document.querySelectorAll("section[id],.job[id]").forEach(s => io.observe(s));
}
sync();
"""


def to_html(a, g):
    report, doc, meta, files, sheet_name, rhref, hero, jobs, prompt = g
    site = meta.get("site") or meta.get("url")
    sc = hero.get("scores") or []
    sev_n = sum(1 for j in jobs if j.get("severity") in ("critical", "high"))
    crawl = next((c.get("text") for c in hero.get("coverage", []) if "crawl" in (c.get("text") or "").lower()), "")
    n_pages = re.match(r"\d[\d,]*", crawl or "")
    pills = []
    if rhref:
        pills.append(f'<a class="pill" href="{E(rhref)}">Report</a>')
    if sheet_name:
        pills.append(f'<a class="pill" href="{E(sheet_name)}">Spreadsheet</a>')
    pills.append('<a class="pill" href="#prompt">Fix prompt</a>')
    stats = []
    for x in sc[:2]:
        v = x.get("value")
        stats.append(f'<div class="stat{" hot" if isinstance(v, (int, float)) and v < 50 else ""}"><b>{E(str(v))}<small style="font-size:15px;color:var(--fg3);font-weight:500"> /100</small></b>'
                     f'<div class="meter"><i style="width:{max(0, min(100, v or 0))}%"></i></div><span>{E(x.get("label", ""))}{", " + E(x.get("grade", "").lower()) if x.get("grade") else ""}</span></div>')
    stats.append(f'<div class="stat"><b>{len(jobs)}</b><span>fixes, {sev_n} of them urgent</span></div>')
    stats.append(f'<div class="stat"><b>{E(n_pages.group(0) if n_pages else "-")}</b><span>pages checked, the whole site</span></div>')
    found = "".join(f'<div class="fc"><span class="k">{E(f["label"])}</span><p>{inline(f["text"])}</p></div>' for f in doc.get("found", []))
    whos = sorted({j.get("owner", "") for j in jobs if j.get("owner")})
    chips = '<button class="chip on" data-f="all">All</button>' + "".join(f'<button class="chip" data-f="{E(w)}">{E(w)}</button>' for w in whos)
    rows, cards, toc_jobs = [], [], []
    for j in jobs:
        p, jid = j["plain"], j["job"]
        title = p.get("title") or plain(j.get("title"))
        sev = j.get("severity", "")
        rows.append(f'<a class="row" href="#{jid}" data-job="{jid}" data-who="{E(j.get("owner", ""))}"><input type="checkbox" class="tick" data-id="{jid}" aria-label="Mark {jid} done">'
                    f'<span class="id">{jid}</span><span class="t">{E(title)}</span><span class="m sev {sev}"><i></i>{SEV.get(sev, "")}</span>'
                    f'<span class="m">{E(j.get("owner", ""))}</span><span class="m">{E(j.get("effort", ""))}</span></a>')
        toc_jobs.append(f'<a class="sub" href="#{jid}"><b class="id" style="font-size:12px;margin-right:6px">{jid}</b>{E(title)}</a>')
        three = "".join(f'<div><h4>{lab}</h4><p>{inline(p[k])}</p></div>' for k, lab in (("happening", "What's happening"), ("matters", "Why it matters"), ("do", "What to do")) if p.get(k))
        if not three:
            three = f'<div><h4>Why it matters</h4><p>{inline(plain(j.get("why")))}</p></div><div></div><div><h4>What to do</h4><p>{inline(plain(j.get("fix")))}</p></div>'
        steps = ""
        if j.get("steps") or j.get("verify"):
            ol = ("<ol>" + "".join(f"<li>{inline(plain(x))}</li>" for x in j.get("steps") or []) + "</ol>") if j.get("steps") else ""
            ok = f'<div class="ok"><b>You\'ll know it worked when</b> {inline(plain(j["verify"]))}</div>' if j.get("verify") else ""
            steps = f'<details><summary>Step by step, for whoever does it</summary><div class="in2">{ol}{ok}</div></details>'
        pg = ""
        if j["pages"]:
            shown = min(len(j["pages"]), 12)
            more = j["n_pages"] - shown
            s = j["sheet"]
            where = f'The full list is in the spreadsheet, Job URLs tab, {rows_text(s["url_rows"])}.' if sheet_name and s.get("url_rows") else ""
            pg = (f'<details><summary>Pages ({j["n_pages"]})</summary><div class="in2"><ul class="urls">'
                  + "".join(f"<li>{E(u)}</li>" for u in j["pages"][:12]) + (f"<li>and {more} more</li>" if more > 0 else "") + f'</ul><p style="font-size:14px;color:var(--fg2)">{E(where)}</p></div></details>')
        code_id = f"pr-{jid}"
        acts = [f'<button class="btn p" data-copy="{code_id}">Copy the fix prompt for {jid}</button>']
        if rhref and j.get("id") is not None:
            acts.append(f'<a class="btn" href="{E(rhref)}#iss-{E(str(j["id"]))}">See it in the report</a>')
        if sheet_name:
            acts.append(f'<a class="btn" href="{E(sheet_name)}">Open the spreadsheet</a>')
        acts.append(f'<label class="btn"><input type="checkbox" class="tick" data-id="{jid}"> Done</label>')
        meta_line = f'<span class="sev {sev}"><i></i>{SEV.get(sev, "")}</span><span>{E(j.get("owner", ""))}</span><span>{E(j.get("effort", ""))}</span><span>{j["n_pages"]} page{"s" if j["n_pages"] != 1 else ""}</span>'
        cards.append(f'<article class="job" id="{jid}" data-job="{jid}" data-who="{E(j.get("owner", ""))}"><div class="jh"><span class="num">{jid}</span><div><h3>{E(title)}</h3><div class="meta">{meta_line}</div></div></div>'
                     f'<div class="three">{three}</div>{steps}{pg}<div class="acts">{"".join(acts)}</div><pre id="{code_id}" hidden>{E(j["prompt"])}</pre></article>')
    also = f'<section id="also"><h2>Also worth knowing</h2><p>{inline(doc["also"])}</p></section>' if doc.get("also") else ""
    nc = ""
    if doc.get("not_checked"):
        nc = ('<section id="not-checked"><h2>What we couldn\'t check</h2><p class="sub2">These need account data the audit didn\'t have.</p><div class="nc">'
              + "".join(f"<div>{inline(x)}</div>" for x in doc["not_checked"]) + "</div>"
              + ((f'<p class="offer">{inline(doc["offer"])}' + (f' <a href="{E(doc["offer_href"])}">See the offer</a>' if doc.get("offer_href") else "") + "</p>") if doc.get("offer") else "") + "</section>")
    howto = ('<div class="howto"><div><b>1. Open your agent</b>Claude Code, Cursor or Codex, in your site\'s code, with the audit files in the same folder.</div>'
             '<div><b>2. Paste the prompt</b>It works through the jobs in order and reads the spreadsheet rows for every page.</div>'
             '<div><b>3. Check its table</b>It ends with what it changed and each check\'s result. It stops and asks when it needs access.</div></div>')
    toc = ('<a href="#found">What we found</a><a href="#fixes">What to fix</a>' + "".join(toc_jobs)
           + ('<a href="#also">Also worth knowing</a>' if also else "") + ('<a href="#not-checked">What we couldn\'t check</a>' if nc else "") + '<a href="#prompt">Fix it with your AI agent</a>')
    looked = f'<div class="looked"><b>What we looked at.</b> {inline(doc["looked_at"])}</div>' if doc.get("looked_at") else ""
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>SEO audit of {E(site)}</title><style>{font_css()}{CSS}</style></head>
<body data-site="{E(site)}"><header class="top"><div class="in">{logo_tag(meta, 22)}<span class="site">{E(site)}</span><span style="color:var(--fg3);font-size:14px">SEO audit · {E(meta.get("date", ""))}</span><span class="sp"></span><span class="pills" style="display:flex;gap:8px">{"".join(pills)}</span></div></header>
<div class="wrap"><nav class="toc">{toc}</nav><main>
<div class="eyebrow">SEO audit · {E(meta.get("date", ""))}</div><h1>{logo_tag(meta, 44)}{E(site)}</h1><p class="lead">{inline(doc.get("headline") or plain(hero.get("title")))}</p>
<div class="stats">{"".join(stats)}</div>
<section id="found"><h2>What we found</h2><div class="found">{found}</div>{looked}</section>
<section id="fixes"><h2>What to fix, in order</h2><p class="sub2">Most important first. The numbers (J01, J02...) match the report and the spreadsheet. Tick a fix when it's done and this page remembers.</p>
<div class="bar">{chips}<span class="prog"></span></div><div class="list">{"".join(rows)}</div>{"".join(cards)}</section>
{also}{nc}
<section id="prompt"><h2>Fix it all with your AI agent</h2><p class="sub2">One prompt with every job: its pages, what the audit saw, the change, how to check it, and the exact spreadsheet rows to open.</p>{howto}
<div class="pbox"><div class="ph"><span>Fix prompt · {len(jobs)} jobs · {len(prompt):,} characters</span><span class="sp"></span><button class="btn p" data-copy="pr-all">Copy prompt</button></div><pre id="pr-all">{E(prompt)}</pre></div></section>
</main></div><script>{JS}</script></body></html>
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", required=True)
    ap.add_argument("--doc", required=True, help="doc.json: the plain-words part you wrote")
    ap.add_argument("--sheet", help="the audit spreadsheet, for page counts and row links")
    ap.add_argument("--report-href", help="link to the HTML report; defaults to the report JSON's name with .html, empty to leave out")
    ap.add_argument("--html", required=True)
    ap.add_argument("--md")
    a = ap.parse_args()
    g = gather(a)
    open(a.html, "w").write(to_html(a, g))
    if a.md:
        open(a.md, "w").write(to_md(a, g))
    print(f"wrote {a.html}" + (f" and {a.md}" if a.md else ""))


if __name__ == "__main__":
    main()
