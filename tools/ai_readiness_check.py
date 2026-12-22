#!/usr/bin/env python3
"""Check whether AI assistants can find, read and quote a website.

One plain fetch per URL, without running JavaScript, which is how most AI
crawlers read a page. For one domain it reports:

  1. robots.txt   which AI crawlers may fetch the homepage, plus any
                  Content-Signal lines (search / ai-input / ai-train)
  2. llms.txt     whether /llms.txt and /llms-full.txt exist, with sections and links
  3. facts page   whether the site has an "AI info" page, as Tally does (/ai-info)
  4. homepage     title, meta description, canonical, H1, JSON-LD types, and how
                  many words a crawler can read without running JavaScript
  5. sitemaps     the sitemap addresses robots.txt lists

Usage:
  python3 ai_readiness_check.py tally.so
  python3 ai_readiness_check.py https://www.example.com --json ../data/example.json

Standard library only. Read-only: about seven requests to public URLs.

Limits: robots.txt is read with Python's robotparser (prefix rules, no
wildcard paths). A crawler that robots.txt allows can still be stopped by a
firewall or bot shield (Cloudflare and others), which this check can't see.
llms.txt is a proposed convention; there is no public evidence that it changes
AI answers, and Google says it doesn't use it.
"""
import argparse
import datetime as dt
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
from html.parser import HTMLParser

VERSION = "0.2"
UA = f"Mozilla/5.0 (compatible; ai-readiness-check/{VERSION})"

# (robots.txt token, company, what the crawler is for)
# search: builds the index an assistant searches; user: fetches a page when a
# person asks about it; training: collects data for model training.
AGENTS = [
    ("OAI-SearchBot", "OpenAI", "search"),
    ("ChatGPT-User", "OpenAI", "user"),
    ("GPTBot", "OpenAI", "training"),
    ("Claude-SearchBot", "Anthropic", "search"),
    ("Claude-User", "Anthropic", "user"),
    ("ClaudeBot", "Anthropic", "training"),
    ("PerplexityBot", "Perplexity", "search"),
    ("Perplexity-User", "Perplexity", "user"),
    ("Googlebot", "Google", "search"),          # Google Search, AI Overviews, AI Mode
    ("Google-Extended", "Google", "training"),  # Gemini training and grounding control
    ("Bingbot", "Microsoft", "search"),         # Bing and Copilot
    ("Applebot-Extended", "Apple", "training"),
    ("CCBot", "Common Crawl", "training"),
    ("Meta-ExternalAgent", "Meta", "training"),
]
MIN_WORDS = 150  # fewer readable words than this: the page probably needs JavaScript


def fetch(url, limit=3_000_000):
    """GET a URL. Returns status, final URL, content type and text."""
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Accept": "text/html,text/plain;q=0.9,*/*;q=0.8",
        "Accept-Language": "en",
    })
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            body = r.read(limit)
            charset = r.headers.get_content_charset() or "utf-8"
            return {"status": r.status, "url": r.geturl(),
                    "type": r.headers.get_content_type(),
                    "text": body.decode(charset, "replace")}
    except urllib.error.HTTPError as e:
        return {"status": e.code, "url": url, "type": "", "text": ""}
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        return {"status": None, "url": url, "type": "", "text": "",
                "error": str(getattr(e, "reason", e))}


def looks_like_html(r):
    head = r["text"].lstrip()[:20].lower()
    return r["type"] == "text/html" or head.startswith(("<!doctype", "<html"))


def origin_of(url):
    p = urllib.parse.urlsplit(url)
    return f"{p.scheme}://{p.netloc}"


class PageReader(HTMLParser):
    """Collects what a crawler that doesn't run JavaScript can read."""
    SKIP = {"script", "style", "noscript", "template", "svg"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title, self.meta_description, self.canonical = "", None, None
        self.h1, self.jsonld, self.links, self.words = [], [], [], 0
        self._skip = 0
        self._in_title = self._in_h1 = self._in_jsonld = False
        self._buf, self._href, self._link_text = [], None, []

    def handle_starttag(self, tag, attrs):
        if self._skip:
            if tag in self.SKIP:
                self._skip += 1
            return
        a = {k: (v or "") for k, v in attrs}
        if tag == "title" and not self.title:
            self._in_title = True
        elif tag == "meta" and a.get("name", "").lower() == "description":
            self.meta_description = a.get("content", "")
        elif tag == "link" and "canonical" in a.get("rel", "").lower().split():
            self.canonical = a.get("href")
        elif tag == "script" and a.get("type", "").lower() == "application/ld+json":
            self._in_jsonld, self._buf = True, []
        elif tag in self.SKIP:
            self._skip += 1
        elif tag == "h1":
            self._in_h1, self._buf = True, []
        elif tag == "a":
            self._href, self._link_text = a.get("href"), []

    def handle_endtag(self, tag):
        if self._skip:
            if tag in self.SKIP:
                self._skip -= 1
            return
        if tag == "title":
            self._in_title = False
        elif tag == "script" and self._in_jsonld:
            self.jsonld.append("".join(self._buf))
            self._in_jsonld = False
        elif tag == "h1" and self._in_h1:
            self.h1.append(" ".join("".join(self._buf).split()))
            self._in_h1 = False
        elif tag == "a" and self._href is not None:
            self.links.append((self._href, " ".join("".join(self._link_text).split())))
            self._href = None

    def handle_data(self, data):
        if self._in_jsonld:
            self._buf.append(data)
            return
        if self._skip:
            return
        if self._in_title:
            self.title += data
            return
        self.words += len(re.findall(r"[^\W\d_]{2,}", data))
        if self._in_h1:
            self._buf.append(data)
        if self._href is not None:
            self._link_text.append(data)


def jsonld_types(blocks):
    """Every schema.org @type in the page's JSON-LD, in order, without repeats."""
    found, bad = [], 0

    def walk(x):
        if isinstance(x, dict):
            t = x.get("@type")
            for item in ([t] if isinstance(t, str) else t if isinstance(t, list) else []):
                if str(item) not in found:
                    found.append(str(item))
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)

    for block in blocks:
        try:
            walk(json.loads(block))
        except ValueError:
            bad += 1
    return found, bad


def check_robots(origin):
    r = fetch(origin + "/robots.txt")
    out = {"status": r["status"], "agents": [], "sitemaps": [], "content_signals": []}
    if r["status"] == 200 and not looks_like_html(r):
        lines = r["text"].splitlines()
        rp = urllib.robotparser.RobotFileParser()
        rp.parse(lines)
        out["sitemaps"] = rp.site_maps() or []
        out["content_signals"] = [ln.split(":", 1)[1].strip() for ln in lines
                                  if ln.strip().lower().startswith("content-signal:")]
        for token, company, purpose in AGENTS:
            out["agents"].append({"agent": token, "company": company, "purpose": purpose,
                                  "allowed": rp.can_fetch(token, origin + "/")})
    else:
        # Google treats a 4xx robots.txt as "no rules"; 5xx or no answer is unknown.
        allowed = True if r["status"] and 400 <= r["status"] < 500 else None
        out["note"] = ("no robots.txt, so every crawler is allowed" if allowed
                       else "robots.txt could not be read")
        out["agents"] = [{"agent": t, "company": c, "purpose": p, "allowed": allowed}
                         for t, c, p in AGENTS]
    return out


def check_llms(origin):
    out = {}
    for path, limit in (("/llms.txt", 1_000_000), ("/llms-full.txt", 200_000)):
        r = fetch(origin + path, limit=limit)
        ok = r["status"] == 200 and not looks_like_html(r) and r["text"].strip() != ""
        entry = {"status": r["status"], "found": ok}
        if ok and path == "/llms.txt":
            text = r["text"]
            entry["title"] = next((ln[2:].strip() for ln in text.splitlines()
                                   if ln.startswith("# ")), None)
            entry["sections"] = [ln[3:].strip() for ln in text.splitlines()
                                 if ln.startswith("## ")]
            entry["links"] = len(re.findall(r"\[[^\]]*\]\([^)\s]+\)", text))
        out[path] = entry
    return out


def page_title(text):
    """The <title> of an HTML page, whitespace collapsed ("" if none)."""
    reader = PageReader()
    reader.feed(text or "")
    return " ".join(reader.title.split())


def check_facts_page(origin, links, home_title=""):
    for href, text in links:
        h, t = (href or "").lower(), text.lower()
        if "ai-info" in h or "llm-info" in h or t in ("ai info", "ai information", "info for ai"):
            url = urllib.parse.urljoin(origin + "/", href)
            r = fetch(url, limit=500_000)
            return {"found": r["status"] == 200, "url": url, "status": r["status"],
                    "linked_from_homepage": True}
    r = fetch(origin + "/ai-info", limit=500_000)
    landed = urllib.parse.urlsplit(r.get("url") or "").path.rstrip("/")
    found = r["status"] == 200 and landed.endswith("/ai-info")
    out = {"found": found, "url": origin + "/ai-info", "status": r["status"],
           "linked_from_homepage": False}
    # Many sites answer every path with the homepage (catch-all routing), so a
    # 200 at /ai-info proves nothing. Count it only if its title differs.
    if found and home_title and looks_like_html(r) and page_title(r["text"]) == home_title:
        out.update(found=False, catch_all=True)
    return out


def check(site):
    start = site if "://" in site else "https://" + site
    home = fetch(origin_of(start) + "/")
    result = {
        "site": site,
        "checked_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "tool": f"ai_readiness_check.py {VERSION}",
        "homepage": {"status": home["status"], "url": home["url"]},
    }
    if home.get("error"):
        result["homepage"]["error"] = home["error"]
    origin = origin_of(home["url"]) if home["status"] else origin_of(start)
    result["origin"] = origin

    page = PageReader()
    if home["status"] == 200 and home["text"]:
        page.feed(home["text"])
        types, bad = jsonld_types(page.jsonld)
        result["homepage"].update({
            "title": " ".join(page.title.split()),
            "meta_description_chars": len(page.meta_description) if page.meta_description else None,
            "canonical": page.canonical,
            "h1": page.h1,
            "jsonld_types": types,
            "jsonld_invalid_blocks": bad,
            "words_without_javascript": page.words,
        })
    result["robots"] = check_robots(origin)
    result["llms"] = check_llms(origin)
    result["facts_page"] = check_facts_page(origin, page.links,
                                           result["homepage"].get("title", ""))
    return result


def mark(ok):
    return "yes" if ok else ("NO" if ok is False else "unknown")


def render(res):
    lines = [f"AI readiness: {res['origin']}   ({res['checked_at']}, no JavaScript)", ""]
    home = res["homepage"]
    if home["status"] != 200:
        lines.append(f"Homepage answered {home['status']} {home.get('error', '')}".rstrip())
        lines.append("")

    rb = res["robots"]
    lines.append(f"1. AI crawlers in robots.txt (HTTP {rb['status']})")
    if rb.get("note"):
        lines.append(f"   {rb['note']}")
    for purpose, label in (("search", "search"), ("user", "on request"), ("training", "training")):
        row = [f"{a['agent']} {'allowed' if a['allowed'] else 'BLOCKED' if a['allowed'] is False else '?'}"
               for a in rb["agents"] if a["purpose"] == purpose]
        lines.append(f"   {label:<11} " + " · ".join(row))
    for sig in rb["content_signals"]:
        lines.append(f"   Content-Signal: {sig}")

    lt, lf = res["llms"]["/llms.txt"], res["llms"]["/llms-full.txt"]
    lines.append("")
    if lt["found"]:
        lines.append(f"2. llms.txt          yes: {len(lt['sections'])} sections, {lt['links']} links"
                     f" (llms-full.txt: {mark(lf['found'])})")
        if lt["sections"]:
            lines.append(f"   sections: {', '.join(lt['sections'])}")
    else:
        lines.append(f"2. llms.txt          NO (HTTP {lt['status']}; llms-full.txt: {mark(lf['found'])})")

    fp = res["facts_page"]
    where = "linked from the homepage" if fp["linked_from_homepage"] else "not linked from the homepage"
    if fp.get("catch_all"):
        where += "; the address just shows the homepage"
    lines.append(f"3. AI facts page     {mark(fp['found'])}: {fp['url']} ({where}, HTTP {fp['status']})")

    if "title" in home:
        words = home["words_without_javascript"]
        lines += [
            f"4. Homepage          title: {home['title'][:70]!r}",
            f"   meta description: {home['meta_description_chars'] or 'NONE'} chars · "
            f"canonical: {mark(bool(home['canonical']))} · H1s: {len(home['h1'])}",
            f"   JSON-LD types: {', '.join(home['jsonld_types']) or 'NONE'}"
            + (f" ({home['jsonld_invalid_blocks']} invalid block)" if home["jsonld_invalid_blocks"] else ""),
            f"   readable without JavaScript: {words:,} words"
            + ("" if words >= MIN_WORDS else "  <- AI crawlers may see an almost empty page"),
        ]
    lines.append(f"5. Sitemaps          {', '.join(rb['sitemaps']) or 'none listed in robots.txt'}")

    blocked = [a["agent"] for a in rb["agents"] if a["purpose"] != "training" and a["allowed"] is False]
    lines += ["", "Summary: " + "; ".join([
        f"{len(blocked)} search or on-request AI crawlers blocked" + (f" ({', '.join(blocked)})" if blocked else ""),
        f"llms.txt {mark(lt['found'])}",
        f"facts page {mark(fp['found'])}",
        f"structured data {mark(bool(home.get('jsonld_types')))}",
    ])]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("site", help="a domain or URL, e.g. tally.so")
    ap.add_argument("--json", metavar="FILE", help="also save the full result as JSON")
    args = ap.parse_args()
    res = check(args.site)
    print(render(res))
    if args.json:
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump(res, f, indent=2)
            f.write("\n")
        print(f"\nSaved {args.json}")


if __name__ == "__main__":
    sys.exit(main())
