#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build pipeline for 『미국-한국 자본시장 제도 비교 (2026년 12월 31일 기준)』
Generates BOTH:
  1. us-kr-comparison.html                  (Ultra-readable interactive HTML handbook, zero CDN)
  2. 미국-한국 자본시장 제도 비교_20261231.pdf  (Publication-grade A4 comparative PDF via Playwright)
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from chapters1 import CHAPTERS_1
from chapters2 import CHAPTERS_2
from diagrams import CMP_DIAGRAMS

CHAPTERS = CHAPTERS_1 + CHAPTERS_2


def fmt_inline(text: str) -> str:
    s = html.escape(text)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", s)
    s = s.replace("\n", "<br>")
    return s


def render_block(blk: dict) -> str:
    t = blk["type"]
    if t == "dna_grid":
        cards = []
        for item in blk["items"]:
            cards.append(
                f'<div class="dna-card">'
                f'<div class="dna-axis">{fmt_inline(item["axis"])}</div>'
                f'<div class="dna-us"><span class="pill-us">미국 US</span><p>{fmt_inline(item["us"])}</p></div>'
                f'<div class="dna-kr"><span class="pill-kr">한국 KR</span><p>{fmt_inline(item["kr"])}</p></div>'
                f'</div>'
            )
        return '<div class="dna-grid">' + "".join(cards) + "</div>"

    if t == "pair":
        us_lis = "".join(f"<li>{fmt_inline(x)}</li>" for x in blk["us"])
        kr_lis = "".join(f"<li>{fmt_inline(x)}</li>" for x in blk["kr"])
        tk = fmt_inline(blk["takeaway"])
        return (
            f'<div class="pair-card">'
            f'<h3 class="pair-title">{fmt_inline(blk["title"])}</h3>'
            f'<div class="pair-cols">'
            f'<div class="col-us"><div class="col-head"><span class="pill-us">미국 · US</span><span>United States</span></div><ul>{us_lis}</ul></div>'
            f'<div class="col-kr"><div class="col-head"><span class="pill-kr">한국 · KR</span><span>Republic of Korea</span></div><ul>{kr_lis}</ul></div>'
            f'</div>'
            f'<div class="pair-takeaway"><span class="tk-badge">핵심 통찰</span><p>{tk}</p></div>'
            f'</div>'
        )

    if t == "table":
        cap = f'<div class="tbl-caption">{fmt_inline(blk["caption"])}</div>' if blk.get("caption") else ""
        ths = "".join(f"<th>{fmt_inline(h)}</th>" for h in blk["headers"])
        rows_html = []
        for r in blk["rows"]:
            tds = "".join(f"<td>{fmt_inline(c)}</td>" for c in r)
            rows_html.append(f"<tr>{tds}</tr>")
        return (
            f'<div class="tbl-wrap">{cap}'
            f'<table><thead><tr>{ths}</tr></thead>'
            f'<tbody>{"".join(rows_html)}</tbody></table></div>'
        )

    if t == "callout":
        variant = blk.get("variant", "tip")
        badge = "전략 시사점" if variant == "tip" else "핵심 노트"
        title = fmt_inline(blk["title"])
        paras = "".join(f"<p>{fmt_inline(line)}</p>" for line in blk["body"])
        return (
            f'<div class="callout callout-{variant}">'
            f'<div class="callout-head"><span class="callout-badge">{badge}</span><span class="callout-title">{title}</span></div>'
            f'<div class="callout-body">{paras}</div></div>'
        )

    if t == "diagram":
        svg = CMP_DIAGRAMS.get(blk["id"], "")
        cap = fmt_inline(blk.get("caption", ""))
        return f'<figure class="diagram-box">{svg}<figcaption>{cap}</figcaption></figure>'

    return ""


def build_interactive_html() -> str:
    categories = ["전체"] + list(dict.fromkeys(ch["category"] for ch in CHAPTERS))
    cat_pills = "".join(
        f'<button type="button" class="cat-pill{" active" if c == "전체" else ""}" data-cat="{html.escape(c)}">{html.escape(c)}</button>'
        for c in categories
    )

    toc_links = "".join(
        f'<a class="toc-link" href="#{ch["id"]}" data-cat="{html.escape(ch["category"])}" data-target="{ch["id"]}">'
        f'<span class="toc-num">{html.escape(ch["number"])}</span>'
        f'<span>{html.escape(ch["title"])}</span></a>'
        for ch in CHAPTERS
    )

    ch_sections = []
    for ch in CHAPTERS:
        blocks_html = "\n".join(render_block(b) for b in ch["blocks"])
        ch_sections.append(
            f'<section class="cmp-chapter" id="{ch["id"]}" data-cat="{html.escape(ch["category"])}">'
            f'<div class="ch-meta"><span class="ch-cat">{html.escape(ch["category"])}</span>'
            f'<span class="ch-num">{html.escape(ch["number"])}</span></div>'
            f'<h2>{html.escape(ch["title"])}</h2>'
            f'<p class="ch-lead">{fmt_inline(ch["lead"])}</p>'
            f'{blocks_html}</section>'
        )

    return f"""<!DOCTYPE html>
<html lang="ko" data-theme="light">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
  <meta name="referrer" content="no-referrer">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 36 36'%3E%3Crect width='36' height='36' rx='10' fill='%23174c8f'/%3E%3Cpath d='M8 25V12l7 6v7H8zm7-7l7-7 6 6v8h-6v-5l-4 4-3-6z' fill='%235eead4'/%3E%3C/svg%3E">
  <title>미국-한국 자본시장 제도 비교 (2026.12.31) · Market Atlas</title>
  <meta name="description" content="미국 자본시장 구조(2026.12.23)와 한국 자본시장 구조(2026.12.31)를 바탕으로 법규·거래소/ATS·시세/정보이용사·청산/예탁/증권금융·Order Flow·가격안정화·종가경매·2027~2028 로드맵까지 24대 축으로 정밀 비교한 종합 리포트">
  <style>
    :root {{
      --ink:#13223c; --navy:#0e1e38; --muted:#56677f; --body-ink:#2f4059;
      --soft:#f5f8fc; --surface:#ffffff; --page-bg:#ffffff; --line:#dfe6ef;
      --us:#2459de; --us-bg:#f2f6fe; --us-border:#bfd4ff; --us-ink:#1a46b8;
      --kr:#087b6b; --kr-bg:#edf9f6; --kr-border:#9ce2d3; --kr-ink:#066053;
      --tk-bg:#fffbeb; --tk-border:#fcd34d; --tk-ink:#92400e;
      --code-bg:#eef3fa; --code-ink:#183d8f;
      --header-bg:rgba(255,255,255,.96);
      --header:70px;
      font-family:-apple-system,BlinkMacSystemFont,"Pretendard","Apple SD Gothic Neo","Noto Sans KR","Malgun Gothic",Arial,sans-serif;
      color:var(--ink); line-height:1.68; letter-spacing:-.02em; word-break:keep-all; overflow-wrap:anywhere; font-size:16px;
    }}
    [data-theme="dark"] {{
      --ink:#e4edf9; --navy:#f8fbff; --muted:#93a7c4; --body-ink:#c8d6ea;
      --soft:#152137; --surface:#0f182a; --page-bg:#0a101d; --line:#23334f;
      --us:#689bff; --us-bg:#132342; --us-border:#294985; --us-ink:#8eb6ff;
      --kr:#34d399; --kr-bg:#0f2b27; --kr-border:#1f5e53; --kr-ink:#5eead4;
      --tk-bg:#2a2011; --tk-border:#855c18; --tk-ink:#fcd34d;
      --code-bg:#1a2a47; --code-ink:#9fc0ff;
      --header-bg:rgba(10,16,29,.95);
    }}
    *,*::before,*::after {{ box-sizing:border-box; }}
    body {{ margin:0; background:var(--page-bg); color:var(--ink); }}
    a {{ color:inherit; text-decoration:none; }}
    button,input {{ font:inherit; color:inherit; }}

    header {{
      position:sticky; top:0; z-index:20; height:var(--header);
      background:var(--header-bg); backdrop-filter:blur(10px); border-bottom:1px solid var(--line);
    }}
    .shell {{ width:min(92%,1280px); margin:0 auto; }}
    .top {{ height:100%; display:flex; align-items:center; gap:24px; }}
    .brand {{ display:flex; align-items:center; gap:10px; font-weight:800; font-size:19px; color:var(--navy); white-space:nowrap; }}
    .brand small {{ font-size:12px; font-weight:700; color:#fff; background:linear-gradient(90deg,var(--us),var(--kr)); padding:2px 9px; border-radius:99px; }}
    nav {{ display:flex; align-items:center; gap:20px; height:100%; overflow-x:auto; }}
    nav a {{ font-size:14.5px; font-weight:600; color:var(--muted); white-space:nowrap; padding:6px 2px; border-bottom:2.5px solid transparent; }}
    nav a:hover {{ color:var(--us); }}
    nav a.active {{ color:var(--navy); font-weight:800; border-bottom-color:var(--us); }}
    .tools {{ margin-left:auto; display:flex; align-items:center; gap:10px; }}
    .pdf-btn {{
      display:inline-flex; align-items:center; gap:6px; padding:8px 14px; border-radius:9px;
      background:linear-gradient(90deg,var(--us),var(--kr)); color:#fff; font-size:13.5px; font-weight:700; white-space:nowrap;
    }}
    .pdf-btn:hover {{ opacity:.92; color:#fff; }}
    .icon-btn {{
      width:38px; height:38px; border-radius:9px; border:1px solid var(--line); background:var(--surface);
      display:grid; place-items:center; cursor:pointer;
    }}

    .hero {{
      background:linear-gradient(120deg, var(--us-bg) 0%, var(--surface) 50%, var(--kr-bg) 100%);
      border-bottom:1px solid var(--line); padding:44px 0 36px;
    }}
    .hero-badges {{ display:flex; flex-wrap:wrap; gap:8px; margin-bottom:14px; }}
    .hb-us {{ padding:4px 11px; border-radius:99px; font-size:12.5px; font-weight:800; background:var(--us); color:#fff; }}
    .hb-kr {{ padding:4px 11px; border-radius:99px; font-size:12.5px; font-weight:800; background:var(--kr); color:#fff; }}
    .hb-dt {{ padding:4px 11px; border-radius:99px; font-size:12.5px; font-weight:700; background:var(--surface); border:1px solid var(--line); color:var(--muted); }}
    .hero h1 {{ margin:0 0 12px; font-size:clamp(28px,3.6vw,40px); color:var(--navy); letter-spacing:-.04em; line-height:1.25; }}
    .hero p {{ margin:0 0 20px; max-width:880px; color:var(--body-ink); font-size:16.5px; }}
    .filter-bar {{ display:flex; flex-wrap:wrap; gap:8px; align-items:center; margin-top:16px; }}
    .cat-pill {{
      padding:7px 14px; border-radius:99px; border:1px solid var(--line); background:var(--surface);
      font-size:13.5px; font-weight:700; color:var(--body-ink); cursor:pointer;
    }}
    .cat-pill:hover {{ border-color:var(--us); color:var(--us); }}
    .cat-pill.active {{ background:var(--navy); border-color:var(--navy); color:#fff; }}
    [data-theme="dark"] .cat-pill.active {{ background:var(--us); border-color:var(--us); }}

    .layout {{ display:grid; grid-template-columns:270px minmax(0,1fr); gap:36px; padding:32px 0 80px; align-items:start; }}
    aside {{
      position:sticky; top:calc(var(--header) + 18px);
      max-height:calc(100vh - var(--header) - 36px); overflow-y:auto;
      border:1px solid var(--line); border-radius:14px; padding:16px 14px; background:var(--surface);
    }}
    .search-box input {{
      width:100%; padding:9px 12px; border-radius:9px; border:1px solid var(--line);
      background:var(--soft); font-size:13.5px;
    }}
    .search-meta {{ font-size:12px; color:var(--muted); margin:6px 2px 12px; }}
    .toc-link {{
      display:flex; gap:8px; padding:8px 9px; border-radius:8px; font-size:13.5px; color:var(--body-ink); line-height:1.4; margin-bottom:2px;
    }}
    .toc-link:hover, .toc-link.active {{ background:var(--us-bg); color:var(--us-ink); font-weight:700; }}
    .toc-num {{ font-weight:800; color:var(--us); flex:none; }}

    article {{ min-width:0; }}
    .cmp-chapter {{ margin-bottom:52px; padding-bottom:38px; border-bottom:1.5px solid var(--line); scroll-margin-top:88px; }}
    .ch-meta {{ display:flex; align-items:center; gap:10px; margin-bottom:6px; }}
    .ch-cat {{ font-size:12px; font-weight:800; color:var(--kr-ink); background:var(--kr-bg); border:1px solid var(--kr-border); padding:2px 9px; border-radius:99px; }}
    .ch-num {{ font-size:15px; font-weight:900; color:var(--us); }}
    .cmp-chapter h2 {{ margin:0 0 12px; font-size:26px; color:var(--navy); letter-spacing:-.035em; }}
    .ch-lead {{ margin:0 0 24px; font-size:16px; color:var(--body-ink); line-height:1.8; padding-left:14px; border-left:3.5px solid var(--us); }}

    /* DNA Grid */
    .dna-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(280px,1fr)); gap:14px; margin:20px 0 28px; }}
    .dna-card {{ border:1px solid var(--line); border-radius:14px; overflow:hidden; background:var(--surface); }}
    .dna-axis {{ padding:10px 14px; background:var(--soft); font-weight:800; font-size:14px; color:var(--navy); border-bottom:1px solid var(--line); }}
    .dna-us {{ padding:12px 14px; background:var(--us-bg); border-bottom:1px solid var(--line); }}
    .dna-kr {{ padding:12px 14px; background:var(--kr-bg); }}
    .dna-us p, .dna-kr p {{ margin:6px 0 0; font-size:13.8px; line-height:1.62; color:var(--body-ink); }}

    .pill-us, .pill-kr {{
      display:inline-block; font-size:11.5px; font-weight:800; padding:2px 8px; border-radius:99px; color:#fff;
    }}
    .pill-us {{ background:var(--us); }}
    .pill-kr {{ background:var(--kr); }}

    /* Side-by-side Pair Card */
    .pair-card {{
      margin:24px 0; border:1px solid var(--line); border-radius:16px; overflow:hidden; background:var(--surface);
      box-shadow:0 2px 10px rgba(15,23,42,.04);
    }}
    .pair-title {{
      margin:0; padding:15px 20px; font-size:17.5px; font-weight:800; color:var(--navy);
      background:var(--soft); border-bottom:1px solid var(--line);
    }}
    .pair-cols {{ display:grid; grid-template-columns:1fr 1fr; }}
    .col-us {{ padding:18px 20px; background:var(--us-bg); border-right:1px solid var(--line); }}
    .col-kr {{ padding:18px 20px; background:var(--kr-bg); }}
    .col-head {{ display:flex; align-items:center; justify-content:space-between; margin-bottom:12px; font-size:12.5px; font-weight:700; color:var(--muted); }}
    .pair-cols ul {{ margin:0; padding-left:18px; display:flex; flex-direction:column; gap:10px; }}
    .pair-cols li {{ font-size:14.7px; line-height:1.74; color:var(--body-ink); }}
    .pair-takeaway {{
      padding:14px 20px; background:var(--tk-bg); border-top:1px solid var(--tk-border);
      display:flex; gap:12px; align-items:flex-start;
    }}
    .tk-badge {{
      flex:none; font-size:11.5px; font-weight:800; padding:3px 9px; border-radius:99px;
      background:#d97706; color:#fff; margin-top:2px;
    }}
    .pair-takeaway p {{ margin:0; font-size:14.5px; line-height:1.7; color:var(--tk-ink); font-weight:500; }}

    code {{ font-family:ui-monospace,SFMono-Regular,Menlo,monospace; font-size:.86em; background:var(--code-bg); color:var(--code-ink); padding:2px 6px; border-radius:5px; }}

    .tbl-wrap {{ margin:22px 0; overflow-x:auto; border:1px solid var(--line); border-radius:12px; background:var(--surface); }}
    .tbl-caption {{ padding:11px 16px; font-size:13.8px; font-weight:800; color:var(--navy); background:var(--soft); border-bottom:1px solid var(--line); }}
    table {{ width:100%; border-collapse:collapse; font-size:14px; }}
    th {{ text-align:left; padding:11px 14px; background:var(--soft); color:var(--navy); font-weight:800; border-bottom:1.5px solid var(--line); }}
    td {{ padding:10px 14px; border-bottom:1px solid var(--line); color:var(--body-ink); vertical-align:top; line-height:1.65; }}
    td:first-child {{ font-weight:700; color:var(--navy); }}
    tbody tr:last-child td {{ border-bottom:none; }}

    .callout {{ margin:22px 0; border-radius:14px; padding:18px 22px; background:var(--tk-bg); border:1px solid var(--tk-border); }}
    .callout-head {{ display:flex; align-items:center; gap:9px; margin-bottom:10px; }}
    .callout-badge {{ font-size:11.5px; font-weight:800; padding:3px 9px; border-radius:99px; background:#d97706; color:#fff; }}
    .callout-title {{ font-size:15.5px; font-weight:800; color:var(--tk-ink); }}
    .callout-body p {{ margin:8px 0; font-size:14.7px; line-height:1.76; color:var(--body-ink); }}

    .diagram-box {{ margin:24px 0; padding:14px; border:1px solid var(--line); border-radius:14px; background:#ffffff; }}
    .diagram-box svg {{ width:100%; height:auto; display:block; }}
    .diagram-box figcaption {{ margin-top:10px; text-align:center; font-size:13px; font-weight:700; color:#475569; }}

    footer {{ border-top:1px solid var(--line); padding:26px 0 40px; font-size:13.5px; color:var(--muted); background:var(--soft); }}
    .foot-row {{ display:flex; flex-wrap:wrap; justify-content:space-between; gap:14px; align-items:center; }}

    @media (max-width: 960px) {{
      .layout {{ grid-template-columns:1fr; }}
      aside {{ position:static; max-height:none; }}
      .pair-cols {{ grid-template-columns:1fr; }}
      .col-us {{ border-right:none; border-bottom:1px solid var(--line); }}
      .pdf-btn span {{ display:none; }}
    }}
  </style>
</head>
<body>
  <header>
    <div class="shell top">
      <a class="brand" href="index.html">
        <span>Market Atlas</span>
        <small>US vs KR 비교</small>
      </a>
      <nav aria-label="포털 내비게이션">
        <a href="index.html#overview">포털 홈</a>
        <a href="index.html#guide/p1-legal-system">미국 자본시장</a>
        <a href="kr-capital-market.html">한국 자본시장</a>
        <a href="us-kr-comparison.html" class="active">한·미 제도 비교</a>
        <a href="index.html#labs/lab-orderbook">매칭 랩(12)</a>
        <a href="index.html#glossary">용어집</a>
      </nav>
      <div class="tools">
        <a class="pdf-btn" href="미국-한국 자본시장 제도 비교_20261231.pdf" download>비교 리포트 PDF <span>받기</span></a>
        <button type="button" class="icon-btn" id="theme-toggle" title="라이트/다크 전환" aria-label="테마 전환">◐</button>
      </div>
    </div>
  </header>

  <section class="hero">
    <div class="shell">
      <div class="hero-badges">
        <span class="hb-us">미국 US · 2026.12.23 기준</span>
        <span class="hb-kr">한국 KR · 2026.12.31 기준</span>
        <span class="hb-dt">9개 장 · 6종 비교 도식 · 24대 축 마스터 대조표</span>
      </div>
      <h1>미국 · 한국 자본시장 제도 비교</h1>
      <p>『미국 자본시장 구조(2026.12.23)』와 『한국 자본시장 구조(2026.12.31)』를 바탕으로, 양국의 법규·감독체계, 거래소·ATS 경쟁, 시세(SIP vs 정보이용사·Non-Display), 청산·예탁·증권금융(DTCC vs KRX·KSD·KSFC), Order Flow·PFOF·SOR, 가격안정화(LULD vs VI), 시·종가 경매 및 2027~2028년 수렴 로드맵을 직관적 좌우 대조(US 블루 vs KR 에메랄드)와 구조적 통찰로 정리했습니다.</p>
      <div class="filter-bar" role="group" aria-label="영역별 필터">
        {cat_pills}
      </div>
    </div>
  </section>

  <main class="shell layout">
    <aside aria-label="목차 및 검색">
      <div class="search-box">
        <input type="search" id="cmp-search" placeholder="비교 키워드 검색 (예: PFOF, T+1, SIP, KSFC, LULD)...">
        <div class="search-meta" id="cmp-meta">전체 9개 장 표시 중</div>
      </div>
      {toc_links}
    </aside>

    <article id="cmp-body">
      {"".join(ch_sections)}
    </article>
  </main>

  <footer>
    <div class="shell foot-row">
      <div><strong>미국-한국 자본시장 제도 비교 (2026.12.31)</strong> · 공개 법령·규정 및 두 자본시장 구조 보고서 기반 종합 비교</div>
      <div style="display:flex;gap:14px;">
        <a href="미국-한국 자본시장 제도 비교_20261231.pdf" download>비교 리포트 PDF</a>
        <a href="kr-capital-market.html">한국 자본시장 구조 →</a>
        <a href="index.html">미국 Market Atlas →</a>
      </div>
    </div>
  </footer>

  <script>
    (function () {{
      var root = document.documentElement;
      try {{ if (localStorage.getItem('uscm_theme_v2') === 'dark') root.setAttribute('data-theme', 'dark'); }} catch (e) {{}}
      document.getElementById('theme-toggle').addEventListener('click', function () {{
        var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
        root.setAttribute('data-theme', next);
        try {{ localStorage.setItem('uscm_theme_v2', next); }} catch (e) {{}}
      }});

      var sections = Array.from(document.querySelectorAll('.cmp-chapter'));
      var tocLinks = Array.from(document.querySelectorAll('.toc-link'));
      var pills = Array.from(document.querySelectorAll('.cat-pill'));
      var searchInput = document.getElementById('cmp-search');
      var meta = document.getElementById('cmp-meta');
      var activeCat = '전체';

      function applyFilter() {{
        var q = searchInput.value.trim().toLowerCase();
        var shown = 0;
        sections.forEach(function (sec) {{
          var catOk = activeCat === '전체' || sec.getAttribute('data-cat') === activeCat;
          var qOk = !q || sec.textContent.toLowerCase().indexOf(q) !== -1;
          var visible = catOk && qOk;
          sec.style.display = visible ? '' : 'none';
          if (visible) shown++;
        }});
        tocLinks.forEach(function (a) {{
          var target = document.getElementById(a.getAttribute('data-target'));
          a.style.display = target && target.style.display === 'none' ? 'none' : '';
        }});
        meta.textContent = (activeCat === '전체' && !q)
          ? ('전체 ' + sections.length + '개 장 표시 중')
          : ('필터 결과: ' + shown + '개 장 표시 중');
      }}

      pills.forEach(function (btn) {{
        btn.addEventListener('click', function () {{
          activeCat = btn.getAttribute('data-cat');
          pills.forEach(function (b) {{ b.classList.toggle('active', b === btn); }});
          applyFilter();
        }});
      }});
      searchInput.addEventListener('input', applyFilter);
    }})();
  </script>
</body>
</html>
"""


def build_print_html() -> str:
    toc_rows = "".join(
        f'<div class="toc-row"><span class="toc-num">{html.escape(ch["number"])}</span>'
        f'<span class="toc-title">{html.escape(ch["title"])}</span>'
        f'<span class="toc-cat">{html.escape(ch["category"])}</span></div>'
        for ch in CHAPTERS
    )

    body_html = []
    for idx, ch in enumerate(CHAPTERS):
        blocks_html = "\n".join(render_block(b) for b in ch["blocks"])
        br = "chapter-break" if idx > 0 else ""
        body_html.append(
            f'<section class="pdf-chapter {br}">'
            f'<div class="pdf-ch-head"><span class="pdf-cat">{html.escape(ch["category"])}</span>'
            f'<span class="pdf-num">{html.escape(ch["number"])}</span></div>'
            f'<h2>{html.escape(ch["title"])}</h2>'
            f'<p class="pdf-lead">{fmt_inline(ch["lead"])}</p>'
            f'{blocks_html}</section>'
        )

    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <title>미국-한국 자본시장 제도 비교 (2026년 12월 31일 기준)</title>
  <style>
    @page {{
      size: A4;
      margin: 20mm 16mm 20mm 16mm;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: "Apple SD Gothic Neo", "Pretendard", "Noto Sans KR", "Malgun Gothic", sans-serif;
      color: #16243b;
      font-size: 9.4pt;
      line-height: 1.66;
      word-break: keep-all;
      overflow-wrap: break-word;
    }}

    /* Cover */
    .cover {{
      height: 248mm;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      page-break-after: always;
    }}
    .cover-bar {{
      height: 4mm;
      border-radius: 3px;
      background: linear-gradient(90deg, #2459de 0%, #2459de 50%, #087b6b 50%, #087b6b 100%);
      margin-bottom: 14mm;
    }}
    .cover-kicker {{
      font-size: 9.5pt;
      font-weight: 800;
      letter-spacing: 0.08em;
      color: #475569;
      margin-bottom: 4mm;
    }}
    .cover-title {{
      font-size: 28pt;
      font-weight: 900;
      color: #0e1e38;
      letter-spacing: -0.04em;
      line-height: 1.22;
      margin-bottom: 4mm;
    }}
    .cover-sub {{
      font-size: 11.5pt;
      color: #475569;
      line-height: 1.65;
      margin-bottom: 10mm;
    }}
    .cover-dual {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 5mm;
      margin-bottom: 8mm;
    }}
    .cd-us {{
      padding: 5mm; border-radius: 8px; background: #f2f6fe; border: 1pt solid #93c5fd; border-top: 3pt solid #2459de;
    }}
    .cd-kr {{
      padding: 5mm; border-radius: 8px; background: #edf9f6; border: 1pt solid #6ee7b7; border-top: 3pt solid #087b6b;
    }}
    .cd-us strong {{ display:block; font-size:11pt; color:#1e40af; margin-bottom:2mm; }}
    .cd-kr strong {{ display:block; font-size:11pt; color:#065f46; margin-bottom:2mm; }}
    .cd-us p, .cd-kr p {{ margin:0; font-size:8.7pt; color:#334155; line-height:1.58; }}

    .cover-toc {{
      border: 0.7pt solid #cbd5e1;
      border-radius: 8px;
      padding: 4.5mm 5.5mm;
      background: #f8fafc;
    }}
    .cover-toc-title {{ font-size: 10pt; font-weight: 900; color: #0e1e38; margin-bottom: 2.5mm; }}
    .toc-row {{
      display: flex; align-items: baseline; gap: 3mm; padding: 1.3mm 0; border-bottom: 0.4pt dashed #cbd5e1; font-size: 8.6pt;
    }}
    .toc-row:last-child {{ border-bottom: none; }}
    .toc-num {{ font-weight: 900; color: #2459de; width: 12mm; flex-shrink: 0; }}
    .toc-title {{ font-weight: 700; color: #0e1e38; flex: 1; }}
    .toc-cat {{ font-size: 7.5pt; font-weight: 700; color: #087b6b; background: #edf9f6; padding: 0.5mm 2mm; border-radius: 99px; }}

    .cover-foot {{
      border-top: 0.8pt solid #cbd5e1;
      padding-top: 4mm;
      display: flex;
      justify-content: space-between;
      gap: 6mm;
      font-size: 8.4pt;
      color: #475569;
    }}

    /* Chapters */
    .chapter-break {{ page-break-before: always; }}
    .pdf-ch-head {{ display: flex; align-items: center; gap: 2.5mm; margin-bottom: 1.5mm; }}
    .pdf-cat {{ font-size: 7.8pt; font-weight: 800; color: #065f46; background: #edf9f6; border: 0.6pt solid #6ee7b7; padding: 0.6mm 2.2mm; border-radius: 99px; }}
    .pdf-num {{ font-size: 10.5pt; font-weight: 900; color: #2459de; }}
    h2 {{
      margin: 0 0 3mm;
      font-size: 17pt;
      font-weight: 900;
      color: #0e1e38;
      letter-spacing: -0.03em;
      border-bottom: 1.4pt solid #0e1e38;
      padding-bottom: 2.2mm;
    }}
    .pdf-lead {{
      margin: 0 0 4.5mm;
      font-size: 9.3pt;
      color: #334155;
      padding-left: 3mm;
      border-left: 2.5pt solid #2459de;
      line-height: 1.68;
    }}

    /* DNA Grid */
    .dna-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 3.5mm;
      margin: 4mm 0 5mm;
    }}
    .dna-card {{
      border: 0.6pt solid #cbd5e1;
      border-radius: 6px;
      overflow: hidden;
      page-break-inside: avoid;
      break-inside: avoid;
    }}
    .dna-axis {{ padding: 1.8mm 3mm; background: #f1f5f9; font-size: 8.6pt; font-weight: 800; color: #0e1e38; border-bottom: 0.5pt solid #cbd5e1; }}
    .dna-us {{ padding: 2mm 3mm; background: #f2f6fe; border-bottom: 0.5pt solid #dbeafe; }}
    .dna-kr {{ padding: 2mm 3mm; background: #edf9f6; }}
    .dna-us p, .dna-kr p {{ margin: 1mm 0 0; font-size: 8.1pt; line-height: 1.5; color: #1e293b; }}

    .pill-us, .pill-kr {{
      display: inline-block; font-size: 7pt; font-weight: 800; color: #fff; padding: 0.4mm 2mm; border-radius: 99px;
    }}
    .pill-us {{ background: #2459de; }}
    .pill-kr {{ background: #087b6b; }}

    /* Pair Card */
    .pair-card {{
      margin: 4.2mm 0;
      border: 0.7pt solid #cbd5e1;
      border-radius: 7px;
      overflow: hidden;
      page-break-inside: avoid;
      break-inside: avoid;
    }}
    .pair-title {{
      margin: 0;
      padding: 2.4mm 3.6mm;
      font-size: 10.2pt;
      font-weight: 800;
      color: #0e1e38;
      background: #f1f5f9;
      border-bottom: 0.6pt solid #cbd5e1;
    }}
    .pair-cols {{
      display: grid;
      grid-template-columns: 1fr 1fr;
    }}
    .col-us {{ padding: 3mm 3.6mm; background: #f5f8ff; border-right: 0.6pt solid #cbd5e1; }}
    .col-kr {{ padding: 3mm 3.6mm; background: #f0faf7; }}
    .col-head {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 1.8mm; font-size: 7.4pt; font-weight: 700; color: #64748b; }}
    .pair-cols ul {{ margin: 0; padding-left: 4mm; }}
    .pair-cols li {{ font-size: 8.35pt; line-height: 1.56; color: #1e293b; margin-bottom: 1.5mm; }}
    .pair-takeaway {{
      padding: 2.4mm 3.6mm;
      background: #fffbeb;
      border-top: 0.6pt solid #fcd34d;
      display: flex;
      gap: 2.5mm;
      align-items: flex-start;
    }}
    .tk-badge {{
      flex-shrink: 0;
      font-size: 7.2pt;
      font-weight: 800;
      background: #d97706;
      color: #fff;
      padding: 0.5mm 2mm;
      border-radius: 99px;
      margin-top: 0.4mm;
    }}
    .pair-takeaway p {{ margin: 0; font-size: 8.4pt; line-height: 1.55; color: #78350f; font-weight: 600; }}

    code {{
      font-family: Menlo, Consolas, monospace;
      font-size: 8pt;
      background: #eef3fa;
      color: #183d8f;
      padding: 0.3pt 2.5pt;
      border-radius: 3px;
    }}

    /* Tables */
    .tbl-wrap {{ margin: 4mm 0 5mm; page-break-inside: auto; }}
    .tbl-caption {{ font-size: 8.8pt; font-weight: 800; color: #0e1e38; margin-bottom: 1.6mm; page-break-after: avoid; }}
    table {{ width: 100%; border-collapse: collapse; font-size: 8pt; line-height: 1.48; }}
    thead {{ display: table-header-group; }}
    tr {{ page-break-inside: avoid; break-inside: avoid; }}
    th {{
      background: #eef2ff;
      color: #0e1e38;
      font-weight: 800;
      text-align: left;
      padding: 2mm 2.4mm;
      border-top: 1.2pt solid #2459de;
      border-bottom: 0.8pt solid #2459de;
    }}
    td {{
      padding: 1.9mm 2.4mm;
      border-bottom: 0.45pt solid #cbd5e1;
      vertical-align: top;
      color: #1e293b;
    }}
    td:first-child {{ font-weight: 700; color: #0e1e38; min-width: 14mm; }}

    .callout {{
      margin: 4.5mm 0;
      padding: 3.5mm 4.5mm;
      border-radius: 6px;
      background: #fffbeb;
      border: 0.7pt solid #fcd34d;
      border-left: 3pt solid #d97706;
      page-break-inside: avoid;
    }}
    .callout-head {{ display: flex; align-items: center; gap: 2.5mm; margin-bottom: 2mm; }}
    .callout-badge {{ font-size: 7.4pt; font-weight: 800; background: #d97706; color: #fff; padding: 0.5mm 2mm; border-radius: 99px; }}
    .callout-title {{ font-size: 9.4pt; font-weight: 800; color: #78350f; }}
    .callout-body p {{ margin: 1.4mm 0; font-size: 8.5pt; line-height: 1.58; color: #1e293b; }}

    .diagram-box {{
      margin: 4.5mm 0;
      padding: 2.4mm;
      border: 0.6pt solid #cbd5e1;
      border-radius: 6px;
      background: #ffffff;
      page-break-inside: avoid;
    }}
    .diagram-box svg {{ width: 100%; height: auto; display: block; }}
    .diagram-box figcaption {{ margin-top: 1.8mm; text-align: center; font-size: 8pt; font-weight: 700; color: #475569; }}
  </style>
</head>
<body>
  <!-- Cover + Integrated TOC -->
  <section class="cover">
    <div>
      <div class="cover-bar"></div>
      <div class="cover-kicker">US vs. KOREA CAPITAL MARKETS COMPARATIVE HANDBOOK · 2026.12.31</div>
      <div class="cover-title">미국 · 한국 자본시장 제도 비교</div>
      <div class="cover-sub">법규·감독 · 거래소/ATS · 시세/정보이용사 · 청산/예탁/증권금융 · Order Flow · 가격안정화 · 종가경매 · 2027~2028 로드맵</div>

      <div class="cover-dual">
        <div class="cd-us">
          <strong>미국 자본시장 (US · 2026.12.23 기준)</strong>
          <p>분법주의(’33/’34) · SEC/CFTC/FINRA · 16+ 거래소 &amp; 40+ ATS(다크풀 허용) · 공적 SIP/NBBO · DTCC 통합(T+1) · Wholesaler/PFOF · Rule 611(폐지 제안) · 23시간 거래 · LULD 5분 정지 · 접속병행 경매</p>
        </div>
        <div class="cd-kr">
          <strong>한국 자본시장 (KR · 2026.12.31 기준)</strong>
          <p>통합 자본시장법 · FSC/FSS/KRX/KOFIA · KRX+NXT 2원 Lit(15%/30% 비조치 유예) · 코스콤 통합시세·Non-Display · KRX CCP/KSD/KSFC 3축(2028 T+1) · 100% Lit·K-SOR · NSDS · 12시간 거래(KRX 애프터) · ±30%·VI · 접속중단 단일가</p>
        </div>
      </div>

      <div class="cover-toc">
        <div class="cover-toc-title">보고서 구성 (전 9개 장 · 6종 비교 아키텍처 도식 · 24대 축 마스터 대조표)</div>
        {toc_rows}
      </div>
    </div>

    <div class="cover-foot">
      <span><strong>작성 기준일:</strong> 2026년 12월 31일</span>
      <span><strong>기초 문헌:</strong> 『미국 자본시장 구조(2026.12.23)』 · 『한국 자본시장 구조(2026.12.31)』</span>
    </div>
  </section>

  {"".join(body_html)}
</body>
</html>
"""


def main() -> None:
    html_out = ROOT / "us-kr-comparison.html"
    html_out.write_text(build_interactive_html(), encoding="utf-8")
    print(f"[OK] Wrote {html_out.name} ({html_out.stat().st_size / 1024:.1f} KB)")

    scratch_dir = Path("/Users/jamin/.gemini/antigravity/brain/08a36f49-c7c2-401e-80e2-4c275ea5a225/scratch")
    scratch_dir.mkdir(parents=True, exist_ok=True)
    print_html_path = scratch_dir / "us_kr_comparison_print.html"
    print_html_path.write_text(build_print_html(), encoding="utf-8")

    pdf_out = ROOT / "미국-한국 자본시장 제도 비교_20261231.pdf"

    from playwright.sync_api import sync_playwright

    chrome_path = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    with sync_playwright() as p:
        launch_kwargs = {"headless": True}
        if Path(chrome_path).exists():
            launch_kwargs["executable_path"] = chrome_path
        browser = p.chromium.launch(**launch_kwargs)
        page = browser.new_page()
        page.goto(print_html_path.as_uri(), wait_until="load")
        page.pdf(
            path=str(pdf_out),
            format="A4",
            print_background=True,
            display_header_footer=True,
            margin={"top": "20mm", "bottom": "20mm", "left": "16mm", "right": "16mm"},
            header_template=(
                '<div style="width:100%;font-size:8px;color:#64748b;padding:0 16mm;'
                'font-family:Apple SD Gothic Neo,sans-serif;display:flex;justify-content:space-between;'
                'border-bottom:0.5px solid #e2e8f0;padding-bottom:3px;">'
                '<span>미국 · 한국 자본시장 제도 비교 (2026년 12월 31일 기준)</span>'
                '<span>US (Blue) vs. KR (Emerald) · Market Atlas</span></div>'
            ),
            footer_template=(
                '<div style="width:100%;font-size:8px;color:#64748b;padding:0 16mm;'
                'font-family:Apple SD Gothic Neo,sans-serif;display:flex;justify-content:space-between;">'
                '<span>미국 자본시장 구조(2026.12.23) × 한국 자본시장 구조(2026.12.31) 통합 대조</span>'
                '<span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>'
            ),
        )
        browser.close()

    print(f"[OK] Rendered {pdf_out.name} ({pdf_out.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
