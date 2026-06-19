# -*- coding: utf-8 -*-
"""guide.md -> site/index.html (self-contained, styled).
ローカルでも GitHub Actions でも同じように動く。依存は markdown のみ。
  pip install markdown
  python build.py
"""
import markdown, re, html, pathlib

BASE = pathlib.Path(__file__).resolve().parent
SRC = BASE / "guide.md"
OUTDIR = BASE / "site"
OUTDIR.mkdir(exist_ok=True)
OUT = OUTDIR / "index.html"

md_text = SRC.read_text(encoding="utf-8")
title = "Claudeセットアップ再現ガイド"
for ln in md_text.split("\n"):
    if ln.startswith("# "):
        title = ln[2:].strip(); break

md = markdown.Markdown(extensions=["tables", "fenced_code", "attr_list", "toc"],
                       extension_configs={"toc": {"toc_depth": "2-2", "anchorlink": False}})
body_html = md.convert(md_text)
toc_html = md.toc
body_html = re.sub(r"<h1[^>]*>.*?</h1>", "", body_html, count=1, flags=re.S)

TEMPLATE = """<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__</title>
<style>
  :root{
    --ink:#1c1917; --ink-soft:#44403c; --muted:#78716c;
    --bg:#faf9f7; --panel:#ffffff; --code-bg:#f4f3f1; --line:#e7e5e4;
    --accent:#b45309; --accent-soft:#fdf3e7; --maxw:760px;
  }
  *{box-sizing:border-box}
  html{scroll-behavior:smooth}
  body{margin:0; background:var(--bg); color:var(--ink);
    font-family:-apple-system,BlinkMacSystemFont,"Hiragino Kaku Gothic ProN","Noto Sans JP","Segoe UI",sans-serif;
    line-height:1.85; font-size:17px; -webkit-font-smoothing:antialiased;}
  .wrap{max-width:1080px; margin:0 auto; padding:0 24px; display:grid; grid-template-columns:1fr;}
  @media(min-width:1000px){
    .wrap{grid-template-columns:minmax(0,var(--maxw)) 240px; gap:48px; justify-content:center;}
    .toc-col{order:2} .main-col{order:1}
  }
  .hero{padding:72px 0 36px; border-bottom:1px solid var(--line); margin-bottom:8px;}
  .hero .kicker{font-size:13px; letter-spacing:.14em; text-transform:uppercase; color:var(--accent); font-weight:700; margin:0 0 14px;}
  .hero h1{font-size:34px; line-height:1.3; margin:0 0 18px; letter-spacing:-.01em; font-weight:800;}
  .hero p.lede{color:var(--ink-soft); font-size:17px; margin:0;}
  .hero .meta{margin-top:22px; font-size:13.5px; color:var(--muted);}
  .main-col{min-width:0; padding-bottom:80px;}
  h2{font-size:24px; font-weight:800; margin:64px 0 4px; padding-top:8px; letter-spacing:-.01em; line-height:1.35;}
  h2::before{content:""; display:block; width:34px; height:3px; background:var(--accent); border-radius:2px; margin-bottom:18px;}
  h3{font-size:18px; font-weight:700; margin:34px 0 8px; color:var(--ink);}
  p{margin:14px 0;}
  a{color:var(--accent); text-underline-offset:2px;}
  strong{font-weight:700;}
  hr{border:none; border-top:1px solid var(--line); margin:48px 0;}
  ul,ol{padding-left:1.4em;}
  li{margin:7px 0;}
  code{font-family:"SF Mono",ui-monospace,Menlo,Consolas,monospace; font-size:.86em;
       background:var(--code-bg); padding:.12em .42em; border-radius:5px; color:#9a3412;}
  pre{position:relative; background:#1c1917; color:#f5f3f0; border-radius:12px; padding:18px;
      overflow:auto; margin:18px 0; font-size:14px; line-height:1.7;}
  pre code{background:none; color:inherit; padding:0; font-size:14px;}
  .copy-btn{position:absolute; top:10px; right:10px; border:1px solid #44403c; background:#292524; color:#d6d3d1;
            font-size:12px; padding:4px 10px; border-radius:7px; cursor:pointer; opacity:0; transition:.15s; font-family:inherit;}
  pre:hover .copy-btn{opacity:1;}
  .copy-btn:hover{background:#3f3a36; color:#fff;}
  .copy-btn.done{color:#86efac; border-color:#3f6212;}
  table{border-collapse:collapse; width:100%; margin:20px 0; font-size:15px;}
  th,td{border:1px solid var(--line); padding:10px 13px; text-align:left; vertical-align:top;}
  thead th{background:#f5f4f2; font-weight:700;}
  tbody tr:nth-child(even){background:#fbfaf9;}
  blockquote{margin:20px 0; padding:14px 18px; background:var(--accent-soft);
             border-left:4px solid var(--accent); border-radius:0 10px 10px 0; color:var(--ink-soft);}
  blockquote p{margin:6px 0;}
  .toc-col{padding-top:80px;}
  .toc{position:sticky; top:32px; font-size:13.5px; border-left:2px solid var(--line); padding-left:16px;}
  .toc .toc-title{font-size:11px; letter-spacing:.12em; text-transform:uppercase; color:var(--muted); font-weight:700; margin-bottom:12px;}
  .toc ul{list-style:none; padding:0; margin:0;}
  .toc li{margin:8px 0;}
  .toc a{color:var(--ink-soft); text-decoration:none; display:block; line-height:1.5;}
  .toc a:hover{color:var(--accent);}
  @media(max-width:999px){ .toc-col{display:none;} }
  .foot{border-top:1px solid var(--line); margin-top:40px; padding:28px 0 60px; color:var(--muted); font-size:13.5px;}
</style>
</head>
<body>
<div class="wrap">
  <main class="main-col">
    <header class="hero">
      <p class="kicker">Claude / Cowork セットアップ</p>
      <h1>__TITLE__</h1>
      <p class="lede">メモリー・興味プロファイル・自動日報・Codex連携・Obsidian文脈管理を、初心者がそのまま再現できる手順としてまとめた共有用ガイド。</p>
      <p class="meta">読んだら、中身をそのまま Claude に渡せます</p>
    </header>
    __BODY__
    <div class="foot">このページは guide.md から自動生成しています。内容の更新は guide.md を編集して push するだけです。</div>
  </main>
  <aside class="toc-col">
    <nav class="toc"><div class="toc-title">もくじ</div>__TOC__</nav>
  </aside>
</div>
<script>
document.querySelectorAll("pre").forEach(function(pre){
  var btn=document.createElement("button");
  btn.className="copy-btn"; btn.textContent="コピー";
  btn.addEventListener("click",function(){
    var code=pre.querySelector("code");
    navigator.clipboard.writeText(code?code.innerText:pre.innerText).then(function(){
      btn.textContent="コピー済み"; btn.classList.add("done");
      setTimeout(function(){btn.textContent="コピー"; btn.classList.remove("done");},1600);
    });
  });
  pre.appendChild(btn);
});
</script>
</body>
</html>
"""

out = (TEMPLATE.replace("__TITLE__", html.escape(title))
               .replace("__BODY__", body_html)
               .replace("__TOC__", toc_html or ""))
OUT.write_text(out, encoding="utf-8")
print("WROTE", OUT, len(out), "bytes")
