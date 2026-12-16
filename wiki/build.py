#!/usr/bin/env python3
"""Build the Capture wiki: render content/*.md into a branded static site at out/."""
import markdown, os, re

ROOT = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(ROOT, "content")
OUT = os.path.join(ROOT, "out")

PAGES = [
    ("index",       "Home"),
    ("overview",    "Overview"),
    ("how-it-works","How It Works"),
    ("reviewing",   "Reviewing"),
    ("bond-token",  "Bond & Token"),
    ("models",      "Models & Benchmarks"),
    ("architecture","Architecture & Privacy"),
    ("glossary",    "Glossary"),
    ("faq",         "FAQ"),
]

CSS = """
:root{--ink:#181626;--cream:#FFF3D6;--blue:#3B82F6;--action:#005FEA;--coral:#F26762;--muted:#6b6578;--line:#e4dcbf;}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,Roboto,Helvetica,Arial,sans-serif;
  background:var(--cream);color:var(--ink);line-height:1.6;font-size:16px}
a{color:var(--action);text-decoration:none}
a:hover{text-decoration:underline}
.wrap{display:flex;min-height:100vh}
/* Sidebar */
.side{width:270px;flex:0 0 270px;background:var(--ink);color:var(--cream);padding:28px 0 40px}
.side .brand{padding:0 24px 20px;border-bottom:1px solid rgba(255,243,214,.18);margin-bottom:16px}
.side .brand .logo{font-family:Georgia,serif;font-weight:800;font-size:22px;letter-spacing:.5px;color:var(--cream);margin:0}
.side .brand .sub{font-size:12px;color:var(--coral);letter-spacing:.14em;text-transform:uppercase;margin-top:3px}
.side nav a{display:block;padding:9px 24px;color:var(--cream);font-size:14.5px;border-left:3px solid transparent}
.side nav a:hover{background:rgba(255,243,214,.07);text-decoration:none}
.side nav a.active{border-left-color:var(--coral);background:rgba(255,243,214,.12);font-weight:700}
.side .foot{padding:20px 24px 0;font-size:11.5px;color:rgba(255,243,214,.55);line-height:1.5}
.side .foot a{color:var(--blue)}
/* Content */
.main{flex:1;min-width:0;padding:40px 48px 80px;max-width:860px}
.breadcrumb{font-size:12.5px;color:var(--muted);margin-bottom:6px;letter-spacing:.06em;text-transform:uppercase}
.main h1{font-size:32px;margin:0 0 6px;letter-spacing:-.5px;line-height:1.15}
.main h2{font-size:21px;margin:34px 0 10px;padding-top:6px;letter-spacing:-.2px}
.main h3{font-size:17px;margin:24px 0 8px}
.main p{margin:12px 0}
.main ul,.main ol{margin:12px 0;padding-left:24px}
.main li{margin:5px 0}
.main blockquote{border-left:3px solid var(--blue);margin:16px 0;padding:6px 18px;background:rgba(59,130,246,.06);color:#33303f}
.main code{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:.9em;
  background:rgba(24,22,38,.06);padding:1px 6px;border-radius:4px}
.main pre{background:var(--ink);color:var(--cream);padding:16px 18px;border-radius:8px;overflow:auto;font-size:13.5px}
.main pre code{background:none;padding:0;color:var(--cream)}
.main table{border-collapse:collapse;width:100%;margin:16px 0;font-size:14.5px}
.main th,.main td{border:1px solid var(--line);padding:8px 12px;text-align:left}
.main th{background:rgba(24,22,38,.05);font-weight:700}
.main tr:nth-child(even) td{background:rgba(255,243,214,.4)}
.main hr{border:none;border-top:1px solid var(--line);margin:28px 0}
.trybar{margin:18px 0 30px;background:var(--ink);color:var(--cream);border-radius:10px;padding:16px 20px}
.trybar a{color:var(--coral);font-weight:700}
@media(max-width:760px){.wrap{flex-direction:column}.side{width:100%;flex:none}.main{padding:24px 20px 60px}}
"""

def render_body(md_text: str) -> str:
    return markdown.markdown(
        md_text,
        extensions=["tables", "fenced_code", "sane_lists"],
        output_format="html5",
    )

def build():
    os.makedirs(OUT, exist_ok=True)
    for slug, title in PAGES:
        with open(os.path.join(CONTENT, f"{slug}.md"), "r", encoding="utf-8") as f:
            body = render_body(f.read())
        nav = "".join(
            f'<a href="{s}.html" {"class=\"active\"" if s == slug else ""}>{t}</a>'
            for s, t in PAGES
        )
        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Capture Wiki</title>
<meta name="description" content="Capture — decentralized robot-navigation review network. Documentation wiki.">
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
<aside class="side">
  <div class="brand">
    <div class="logo">CAPTURE</div>
    <div class="sub">Wiki</div>
  </div>
  <nav>{nav}</nav>
  <div class="foot">
    Test tokens on Solana devnet.<br>No production money, no production claims.
    <div style="margin-top:12px">
      <a href="https://capture.fun">capture.fun</a> · <a href="https://github.com/chunli0x/capture_public">GitHub</a><br>
      <a href="https://capture.fun/terms.html">Terms</a> · <a href="https://capture.fun/privacy.html">Privacy</a>
    </div>
  </div>
</aside>
<main class="main">
<div class="breadcrumb">Capture · Documentation</div>
{body}
</main>
</div>
</body>
</html>
"""
        with open(os.path.join(OUT, f"{slug}.html"), "w", encoding="utf-8") as f:
            f.write(html)
        print(f"  wrote {slug}.html")

if __name__ == "__main__":
    build()
    print("done")
