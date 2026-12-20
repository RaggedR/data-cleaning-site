#!/usr/bin/env python3
"""Build a self-contained style gallery of every blog post with switchable CSS
themes, so we can see our own content wearing each look and pick one.

Run:  python build_gallery.py   ->   site/gallery.html  (open in a browser)
"""
import html
import pathlib

import markdown

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "site" / "gallery.html"

# (file, short kind-label for the nav)
POSTS = [
    ("blog/13-horrors-of-dirty-data.md", "Blog · Authority"),
    ("blog/pillar-what-is-data-cleaning.md", "Pillar"),
    ("blog/customer/01-crm.md", "Customer · CRM"),
    ("blog/customer/02-product-catalog.md", "Customer · Catalog"),
    ("blog/customer/03-lead-list.md", "Customer · Leads"),
    ("blog/customer/04-transactions.md", "Customer · Transactions"),
    ("blog/customer/05-survey.md", "Customer · Survey"),
    ("blog/customer/06-resume.md", "Customer · Résumé"),
]

# (id, display name, one-line descriptor) — blue family, leaning dark.
THEMES = [
    ("navy", "Navy Trust", "Dark blue, warm & calm — the trustworthy dark"),
    ("ink", "Ink Terminal", "Near-black, electric blue, mono — exacting"),
    ("oxford", "Oxford", "Deep royal blue, serif headings — premium"),
    ("daylight", "Daylight", "Light blue on white — airy, the light option"),
]
DEFAULT_THEME = "navy"


def title_of(text: str) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return "Untitled"


def build() -> None:
    md = markdown.Markdown(
        extensions=["tables", "fenced_code", "sane_lists", "attr_list"]
    )
    toc, articles = [], []
    for i, (rel, kind) in enumerate(POSTS):
        raw = (ROOT / rel).read_text(encoding="utf-8")
        t = title_of(raw)
        md.reset()
        body = md.convert(raw)
        aid = f"post-{i}"
        toc.append(
            f'<a class="toc-link" href="#{aid}">'
            f'<span class="toc-kind">{html.escape(kind)}</span>'
            f'<span class="toc-title">{html.escape(t)}</span></a>'
        )
        articles.append(
            f'<article id="{aid}" class="post">'
            f'<div class="post-kind">{html.escape(kind)}</div>{body}</article>'
        )

    btns = "".join(
        f'<button class="theme-btn" data-set="{tid}">{html.escape(name)}</button>'
        for tid, name, _ in THEMES
    )
    descs = "".join(
        f'<span class="theme-desc" data-for="{tid}">{html.escape(desc)}</span>'
        for tid, _, desc in THEMES
    )

    page = (
        TEMPLATE.replace("__BTNS__", btns)
        .replace("__DESCS__", descs)
        .replace("__TOC__", "".join(toc))
        .replace("__ARTICLES__", "".join(articles))
        .replace("__DEFAULT__", DEFAULT_THEME)
    )
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(page, encoding="utf-8")
    print(f"wrote {OUT}  ({len(page):,} bytes, {len(POSTS)} posts, {len(THEMES)} themes)")


TEMPLATE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Data Cleaning — style gallery</title>
<style>
/* ---------- fonts ---------- */
:root{
  --sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
  --serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,ui-serif,serif;
  --mono:ui-monospace,"SF Mono","JetBrains Mono",Menlo,Consolas,monospace;
}
/* ---------- theme token blocks (blue family) ---------- */
body[data-theme="navy"]{            /* dark blue, warm, calm — the trustworthy dark */
  --bg:#0d1b2a;--panel:#152a40;--fg:#e8eef6;--muted:#8fa6bd;--border:#20394f;
  --accent:#5ea9ff;--accent-soft:#132a42;--before:#ff8a8a;--after:#55d6a0;
  --body-font:var(--sans);--head-font:var(--sans);--data-font:var(--mono);
  --radius:12px;--measure:740px;--head-weight:700;--head-track:-0.015em;--pad:clamp(1.3rem,4vw,3rem);
}
body[data-theme="ink"]{             /* near-black, electric blue, mono, dense, sharp */
  --bg:#070a0f;--panel:#0f141c;--fg:#cdd6e3;--muted:#6f7d90;--border:#1b2430;
  --accent:#58a6ff;--accent-soft:#0d1620;--before:#ff6b6b;--after:#3fe0a0;
  --body-font:var(--sans);--head-font:var(--mono);--data-font:var(--mono);
  --radius:4px;--measure:760px;--head-weight:600;--head-track:-0.005em;--pad:clamp(1.3rem,4vw,3rem);
}
body[data-theme="oxford"]{          /* deep royal/indigo dark, serif headings, premium, airy */
  --bg:#0a1026;--panel:#121a3a;--fg:#e9ecf7;--muted:#9aa3c7;--border:#232c52;
  --accent:#9bb4ff;--accent-soft:#141c3c;--before:#ffa0a0;--after:#7fe0b0;
  --body-font:var(--sans);--head-font:var(--serif);--data-font:var(--mono);
  --radius:6px;--measure:700px;--head-weight:600;--head-track:-0.01em;--pad:clamp(1.5rem,5vw,3.6rem);
}
body[data-theme="daylight"]{        /* light blue on white — the light contender */
  --bg:#ffffff;--panel:#eff5fe;--fg:#0a2540;--muted:#5a6b7b;--border:#dbe6f3;
  --accent:#2563eb;--accent-soft:#e8f0fe;--before:#d4453d;--after:#1a8a5a;
  --body-font:var(--sans);--head-font:var(--sans);--data-font:var(--mono);
  --radius:12px;--measure:740px;--head-weight:700;--head-track:-0.015em;--pad:clamp(1.3rem,4vw,3rem);
}

/* ---------- base layout ---------- */
*{box-sizing:border-box}
html{scroll-behavior:smooth;color-scheme:dark}
body{margin:0;background:var(--bg);color:var(--fg);font-family:var(--body-font);
  line-height:1.65;-webkit-font-smoothing:antialiased;transition:background .2s,color .2s;
  scrollbar-width:thin;scrollbar-color:var(--border) var(--bg)}
/* themed scrollbars (WebKit) so they don't glare white on the dark themes */
::-webkit-scrollbar{width:12px;height:12px}
::-webkit-scrollbar-track{background:var(--bg)}
::-webkit-scrollbar-thumb{background:var(--border);border-radius:8px;border:3px solid var(--bg)}
::-webkit-scrollbar-thumb:hover{background:var(--muted)}
.toc::-webkit-scrollbar-track,.post pre::-webkit-scrollbar-track{background:var(--panel)}
.topbar{position:sticky;top:0;z-index:20;background:color-mix(in srgb,var(--bg) 85%,transparent);
  backdrop-filter:saturate(1.3) blur(8px);border-bottom:1px solid var(--border);
  padding:.7rem clamp(1rem,4vw,2.2rem)}
.topbar-row{display:flex;align-items:center;gap:1rem;flex-wrap:wrap}
.brand{font-family:var(--head-font);font-weight:var(--head-weight);letter-spacing:var(--head-track);
  font-size:1.05rem;white-space:nowrap}
.brand .dot{color:var(--accent)}
.switch{display:flex;gap:.4rem;flex-wrap:wrap;margin-left:auto}
.theme-btn{font-family:var(--body-font);font-size:.82rem;cursor:pointer;
  padding:.4rem .8rem;border-radius:999px;border:1px solid var(--border);
  background:var(--panel);color:var(--muted);transition:all .15s}
.theme-btn:hover{color:var(--fg);border-color:var(--accent)}
.theme-btn[aria-pressed="true"]{background:var(--accent);color:#06121f;border-color:var(--accent);font-weight:600}
.hint{width:100%;margin-top:.45rem;font-size:.8rem;color:var(--muted)}
.hint .theme-desc{display:none}.hint .theme-desc.on{display:inline;color:var(--fg)}

.layout{display:grid;grid-template-columns:250px 1fr;gap:clamp(1rem,3vw,2.5rem);
  max-width:1180px;margin:0 auto;padding:0 clamp(1rem,4vw,2.2rem)}
.toc{position:sticky;top:5.2rem;align-self:start;height:calc(100vh - 6rem);overflow:auto;
  padding:1.4rem 0;font-size:.85rem}
.toc-head{font-size:.72rem;text-transform:uppercase;letter-spacing:.12em;color:var(--muted);margin:0 0 .6rem}
.toc-link{display:block;padding:.4rem .6rem;border-radius:var(--radius);color:var(--fg);
  text-decoration:none;border:1px solid transparent}
.toc-link:hover{background:var(--panel);border-color:var(--border)}
.toc-kind{display:block;font-size:.68rem;text-transform:uppercase;letter-spacing:.08em;color:var(--muted)}
.toc-title{font-weight:600}
.content{min-width:0;padding:2rem 0 6rem}

/* ---------- posts ---------- */
.post{max-width:var(--measure);margin:0 auto 5rem;padding:var(--pad);
  background:var(--bg);border:1px solid var(--border);border-radius:var(--radius)}
/* raised cards for the dark themes */
body[data-theme="navy"] .post{background:#102234}
body[data-theme="ink"] .post{background:#0b0f16}
body[data-theme="oxford"] .post{background:#0e1630}
body[data-theme="daylight"] .post{box-shadow:0 1px 3px rgba(10,37,64,.06)}

.post-kind{font-size:.72rem;text-transform:uppercase;letter-spacing:.14em;color:var(--accent);
  font-family:var(--data-font);margin-bottom:1.2rem}
.post h1{font-family:var(--head-font);font-weight:var(--head-weight);letter-spacing:var(--head-track);
  line-height:1.12;font-size:clamp(1.8rem,4.5vw,2.7rem);margin:.2rem 0 1rem}
.post h2{font-family:var(--head-font);font-weight:var(--head-weight);letter-spacing:var(--head-track);
  line-height:1.2;font-size:clamp(1.25rem,3vw,1.6rem);margin:2.4rem 0 .8rem}
.post h3{font-family:var(--head-font);font-weight:var(--head-weight);font-size:1.12rem;margin:1.8rem 0 .5rem}
.post p,.post li{font-size:1.02rem}
.post a{color:var(--accent);text-decoration:none;border-bottom:1px solid color-mix(in srgb,var(--accent) 35%,transparent)}
.post a:hover{border-bottom-color:var(--accent)}
.post em{font-style:italic}.post strong{font-weight:700}
body[data-theme="oxford"] .post h1{font-size:clamp(2.1rem,6vw,3.3rem)}
body[data-theme="ink"] .post h1,body[data-theme="ink"] .post h2{text-transform:none}

/* code + data = the money-shot surfaces */
.post :not(pre)>code{font-family:var(--data-font);font-size:.86em;background:var(--accent-soft);
  color:var(--fg);padding:.12em .4em;border-radius:5px;border:1px solid var(--border)}
.post pre{background:var(--panel);border:1px solid var(--border);border-radius:var(--radius);
  padding:1rem 1.1rem;overflow:auto;font-family:var(--data-font);font-size:.86rem;line-height:1.5}
.post pre code{font-family:var(--data-font)}
body[data-theme="ink"] .post pre{background:#05080c}
body[data-theme="navy"] .post pre{background:#0c1a2a}
body[data-theme="oxford"] .post pre{background:#0a1430}
.post blockquote{margin:1.4rem 0;padding:.4rem 0 .4rem 1.2rem;border-left:3px solid var(--accent);
  color:var(--muted);font-style:italic}
.post hr{border:none;border-top:1px solid var(--border);margin:2.6rem 0}

/* tables — where before/after shines */
.post table{width:100%;border-collapse:collapse;margin:1.4rem 0;font-family:var(--data-font);
  font-size:.86rem;border:1px solid var(--border);border-radius:var(--radius);overflow:hidden}
.post th{background:var(--panel);text-align:left;font-weight:700;padding:.6rem .8rem;
  border-bottom:1px solid var(--border);text-transform:uppercase;letter-spacing:.06em;font-size:.72rem;color:var(--muted)}
.post td{padding:.55rem .8rem;border-bottom:1px solid var(--border);vertical-align:top}
.post tr:last-child td{border-bottom:none}
.post ul,.post ol{padding-left:1.3rem}.post li{margin:.3rem 0}

@media(max-width:860px){
  .layout{grid-template-columns:1fr}
  .toc{position:static;height:auto;border-bottom:1px solid var(--border)}
  .switch{margin-left:0}
}
</style>
</head>
<body data-theme="__DEFAULT__">
<header class="topbar">
  <div class="topbar-row">
    <div class="brand">clean<span class="dot">.</span>data</div>
    <div class="switch">__BTNS__</div>
    <div class="hint">Style: __DESCS__ &nbsp;·&nbsp; same content, four looks — flip and compare.</div>
  </div>
</header>
<div class="layout">
  <nav class="toc">
    <p class="toc-head">Posts</p>
    __TOC__
  </nav>
  <main class="content">__ARTICLES__</main>
</div>
<script>
(function(){
  var body=document.body, buttons=[].slice.call(document.querySelectorAll('.theme-btn'));
  var descs=[].slice.call(document.querySelectorAll('.theme-desc'));
  function apply(id){
    body.dataset.theme=id;
    document.documentElement.style.colorScheme = (id==='daylight') ? 'light' : 'dark';
    buttons.forEach(function(b){b.setAttribute('aria-pressed', b.dataset.set===id);});
    descs.forEach(function(d){d.classList.toggle('on', d.dataset.for===id);});
    try{localStorage.setItem('dc-theme',id);}catch(e){}
  }
  buttons.forEach(function(b){b.addEventListener('click',function(){apply(b.dataset.set);});});
  var saved=null; try{saved=localStorage.getItem('dc-theme');}catch(e){}
  apply(saved||body.dataset.theme||'__DEFAULT__');
})();
</script>
</body>
</html>
"""


if __name__ == "__main__":
    build()
