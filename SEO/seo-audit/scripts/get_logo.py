#!/usr/bin/env python3
"""Find a real, working logo for the audited site and save it as a data URI.

  python3 get_logo.py example.com [--out logo.json]

Tries, in order:
  1. Google's favicon service (www.google.com/s2/favicons?domain=...&sz=128)
  2. The site's own icons: apple-touch-icon, <link rel="icon">, the web app manifest
  3. DuckDuckGo's icon service, then /favicon.ico
Every candidate is downloaded and checked: it must answer 200, be an image (by its bytes,
not just the header), and be at least 32 px (16 px as a last resort). Google answers
404 with a grey globe when it has nothing, so that never counts. The largest good one wins,
and Google's wins ties. The result is embedded as a data URI, so the report never shows
a broken image. Prints JSON: {"ok", "source", "url", "width", "height", "type", "data"}.
If nothing passes, "ok" is false: leave the logo out and show the site name only.
Standard library only; uses Pillow to read sizes when it's installed.
"""
import argparse, base64, io, json, re, struct, sys, urllib.request
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse

UA = "Mozilla/5.0 (compatible; seo-audit-logo/1.0)"


def get(url, limit=2_000_000):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    try:
        with urllib.request.urlopen(req, timeout=12) as r:
            return r.status, r.headers.get("Content-Type", ""), r.read(limit), r.geturl()
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Content-Type", ""), b"", url
    except Exception:
        return 0, "", b"", url


def sniff(b):
    """Image type and size from the bytes themselves."""
    if b[:8] == b"\x89PNG\r\n\x1a\n" and len(b) > 24:
        w, h = struct.unpack(">II", b[16:24]); return "image/png", w, h
    if b[:4] == b"\x00\x00\x01\x00" and len(b) > 6:  # ico: take the largest entry
        n = struct.unpack("<H", b[4:6])[0]; best = 0
        for i in range(min(n, 20)):
            o = 6 + 16 * i
            if len(b) < o + 16: break
            w = b[o] or 256; best = max(best, w)
        return "image/x-icon", best, best
    if b[:3] == b"\xff\xd8\xff" or b[:4] == b"RIFF" and b[8:12] == b"WEBP" or b[:6] in (b"GIF87a", b"GIF89a"):
        try:
            from PIL import Image
            im = Image.open(io.BytesIO(b)); return Image.MIME.get(im.format, "image/png"), im.width, im.height
        except Exception:
            t = "image/jpeg" if b[:3] == b"\xff\xd8\xff" else "image/webp" if b[:4] == b"RIFF" else "image/gif"
            return t, 64, 64
    head = b[:600].decode("utf-8", "ignore").lower()
    if "<svg" in head:
        m = re.search(r'viewbox="[\d.\s-]*?([\d.]+)\s+([\d.]+)"', head)
        return "image/svg+xml", 512, 512 if not m else int(float(m.group(2)) * 512 / max(float(m.group(1)), 1))
    return None, 0, 0


class Icons(HTMLParser):
    def __init__(self):
        super().__init__(); self.found = []; self.manifest = None
    def handle_starttag(self, tag, attrs):
        if tag != "link": return
        a = dict(attrs); rel = (a.get("rel") or "").lower(); href = a.get("href")
        if not href: return
        if "manifest" in rel: self.manifest = href
        elif "icon" in rel:
            m = re.match(r"(\d+)x", a.get("sizes") or ""); self.found.append((href, int(m.group(1)) if m else 0, rel))


def candidates(domain):
    yield "google", f"https://www.google.com/s2/favicons?domain={domain}&sz=128"
    base = f"https://{domain}/"
    st, ct, body, final = get(base, 600_000)
    if body:
        p = Icons(); p.feed(body.decode("utf-8", "ignore"))
        for href, size, rel in sorted(p.found, key=lambda x: (-("apple" in x[2]), -x[1])):
            yield "site", urljoin(final, href)
        if p.manifest:
            s2, c2, mb, mf = get(urljoin(final, p.manifest), 200_000)
            try:
                for ic in sorted(json.loads(mb).get("icons", []), key=lambda i: -int((i.get("sizes") or "0x").split("x")[0] or 0)):
                    yield "manifest", urljoin(mf, ic["src"])
            except Exception:
                pass
    yield "duckduckgo", f"https://icons.duckduckgo.com/ip3/{domain}.ico"
    yield "favicon.ico", urljoin(base, "/favicon.ico")


def find(domain):
    domain = urlparse(domain if "//" in domain else "https://" + domain).netloc or domain
    tried, good, seen = [], [], set()
    for source, url in candidates(domain):
        if url in seen: continue
        seen.add(url)
        st, ct, b, _ = get(url)
        typ, w, h = sniff(b) if st == 200 and b else (None, 0, 0)
        tried.append({"source": source, "url": url, "status": st, "type": typ, "width": w})
        if typ and len(b) > 90:
            good.append({"source": source, "url": url, "type": typ, "width": w, "height": h, "bytes": b})
        if source == "google" and typ and w >= 64:
            break  # Google has a proper icon: done
    rank = lambda g: (g["width"] >= 32, min(g["width"], 256), g["source"] == "google")
    good = [g for g in good if g["width"] >= 16]
    if not good:
        return {"ok": False, "domain": domain, "tried": tried}
    best = max(good, key=rank)
    if best["width"] < 32:
        best["note"] = "only a small icon exists"
    data = f"data:{best['type']};base64," + base64.b64encode(best.pop("bytes")).decode()
    return {"ok": True, "domain": domain, **best, "data": data, "tried": tried}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("domain")
    ap.add_argument("--out")
    a = ap.parse_args()
    r = find(a.domain)
    txt = json.dumps(r, indent=1)
    if a.out:
        open(a.out, "w").write(txt)
    show = {k: v for k, v in r.items() if k not in ("data", "tried")}
    print(json.dumps(show), file=sys.stderr if not a.out else sys.stdout)
    if not a.out:
        print(txt)


if __name__ == "__main__":
    main()
