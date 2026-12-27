"""FORMEIA の頁を作る。 python src/build.py → index.html と en/index.html
文は text_ja.py と text_en.py、見た目は site.css、動きは errata.js。"""
import html, json, pathlib, shutil, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from text_ja import S as JA
from text_en import S as EN
SRC = pathlib.Path(__file__).parent; OUT = SRC.parent
GH = "https://github.com/"
e = html.escape

def links(t, xs): return '<p class="ln">' + "".join(f'<a href="{u}">{e(n)}</a>' for n, u in xs) + "</p>"

def rows(t, rs, first, bad, good):
    """rs の行を並べる。first なら1行目を開いておく。bad と good は狭い画面で出す見出し。"""
    o = []; q = "" if first else " q"
    for i, r in enumerate(rs):
        o.append(f'''<details id="{r['id']}"{' open' if i == 0 else ''}>
<summary data-gh="{r['gh']}"><span class="nm"><b>{r['name']}</b><span>{r['what']}</span></span>
<span class="lab{' b' if first else ''}" aria-hidden="true">{bad}</span><span class="v{' bad' if first else ''}"><span class="sr">{bad}{t['colon']}</span>{r['bad']}</span>
<span class="lab" aria-hidden="true">{good}</span><span class="v"><span class="sr">{good}{t['colon']}</span>{r['good']}</span>
<span class="st{' on' if r.get('on') else ''}">{r['st']}</span><span class="pm" aria-hidden="true"></span></summary>
<div class="body"><div class="t">{''.join(f'<p>{p}</p>' for p in r['text'])}{''.join(f'<p class="lim">{p}</p>' for p in r.get('lim', []))}{links(t, r['links'])}</div>
{r['x']}</div>
</details>''')
    return "\n".join(o)

def page(t):
    p = t["p"]
    own = "".join(f'<li><span class="nm"><b>{a}</b></span><span class="lab b" aria-hidden="true">{t["bad"]}</span><span class="v bad"><span class="sr">{t["bad"]}{t["colon"]}</span>{b}</span><span class="lab" aria-hidden="true">{t["good"]}</span><span class="v"><span class="sr">{t["good"]}{t["colon"]}</span>{c}</span><span class="st"><a href="{u}">{n}</a></span></li>' for a, b, c, n, u in t["own"])
    tools = "".join(f'<li><a href="{u}">{n}</a><span>{d}</span></li>' for n, u, d in t["tools"])
    ld = {"@context": "https://schema.org", "@type": "WebSite", "name": "FORMEIA", "url": "https://troroorosi.github.io/" + t["path"], "inLanguage": t["lang"], "description": t["desc"]}
    return f'''<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{e(t['desc'])}">
<link rel="canonical" href="https://troroorosi.github.io/{t['path']}">
<link rel="alternate" hreflang="ja" href="https://troroorosi.github.io/">
<link rel="alternate" hreflang="en" href="https://troroorosi.github.io/en/">
<link rel="icon" href="{p}favicon.svg" type="image/svg+xml">
<meta property="og:type" content="website"><meta property="og:site_name" content="FORMEIA">
<meta property="og:title" content="{e(t['title'])}"><meta property="og:description" content="{e(t['desc'])}">
<meta property="og:url" content="https://troroorosi.github.io/{t['path']}"><meta property="og:image" content="https://troroorosi.github.io/{t['og']}">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="stylesheet" href="{p}assets/site.css">
</head>
<body>
<header class="w top"><a class="brand" href="{t['home']}">FORMEIA</a><nav aria-label="{t['navl']}">{''.join(f'<a href="{u}"{x}>{n}</a>' for n, u, x in t['nav'])}</nav></header>
<main class="w">
<h1>{t['h1']}</h1>
<p class="lead">{t['lead']}</p>
<section aria-label="{t['sheet']}" id="fixed"><h2>{t['sheet']}</h2>
<div class="tally"><p>{t['tally']}</p><button type="button" id="live">{t['live']}</button></div>
<div class="er q"><div class="hd" aria-hidden="true"><span>{t['where']}</span><span>{t['before']}</span><span>{t['now']}</span><span>{t['who']}</span><span></span></div>
{rows(t, t['rows'], False, t['before'], t['now'])}
</div>
<p class="note" style="margin-top:14px">{t['note']}</p>
<noscript><p class="note">{t['nojs']}</p></noscript>
</section>
<section id="status"><h2>{t['wkh']}</h2><div class="sec">{''.join(f'<p>{x}</p>' for x in t['wk'])}</div></section>
<section id="tools"><h2>{t['toolh']}</h2><div class="sec"><p>{t['toolp']}</p></div><ul class="tools">{tools}</ul><p class="note" style="margin-top:14px">{t['toolmore']}</p></section>
<section id="kit"><h2>{t['kith']}</h2><div class="sec"><p>{t['kitp']}</p></div>
<div class="kit"><div><h3>{t['kitwhy']}</h3><ul>{''.join(f'<li>{x}</li>' for x in t['kitli'])}</ul></div>
<div><div class="bs"><button type="button" data-copy="#kittext">{t['copy']}</button></div><pre id="kittext">{e(t['kit'])}</pre></div></div></section>
<section id="own"><h2>{t['ownh']}</h2><div class="sec"><p>{t['ownp']}</p></div>
<div class="hd o" aria-hidden="true"><span>{t['where']}</span><span class="b">{t['bad']}</span><span>{t['good']}</span><span>{t['proof']}</span></div>
<ul class="own">{own}</ul></section>
<section id="about"><h2>{t['abh']}</h2><div class="sec">{''.join(f'<p>{x}</p>' for x in t['ab'])}</div></section>
</main>
<footer class="w"><span>{t['foot']}</span><nav aria-label="{t['footl']}">{''.join(f'<a href="{u}">{n}</a>' for n, u in t['footn'])}</nav></footer>
<script>window.ERRATA_TEXT={json.dumps(t['js'], ensure_ascii=False)}</script>
<script src="{p}assets/errata.js"></script>
</body>
</html>
'''

if __name__ == "__main__":
    (OUT / "en").mkdir(parents=True, exist_ok=True); (OUT / "assets").mkdir(exist_ok=True)
    (OUT / "index.html").write_text(page(JA), encoding="utf-8")
    (OUT / "en/index.html").write_text(page(EN), encoding="utf-8")
    for f in ("site.css", "errata.js"): shutil.copy(SRC / f, OUT / "assets" / f)
    print("ok")
