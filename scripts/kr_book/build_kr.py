#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build pipeline for 『한국 자본시장 구조 (2026년 12월 31일 기준)』
Generates BOTH:
  1. kr-capital-market.html        (Interactive, zero-CDN standalone Market Atlas edition)
  2. 한국 자본시장 구조_20261231.pdf (Publication-grade A4 PDF rendered via Playwright Chromium)
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from part1 import PART1
from part2a import PART2A_CHAPTERS
from part2b import PART2B_CHAPTERS
from part3 import PART3
from part4 import PART4
from deep_dives import DEEP_DIVES
from diagrams import KR_DIAGRAMS
from appendix import APPENDIX

PART2 = {
    "id": "kr-part2",
    "number": "파트 II.",
    "title": "시장참여자 및 핵심 자본시장 인프라",
    "subtitle": "금융위·금감원·KRX·KOFIA 감독체계, KRX vs. 넥스트레이드(NXT) 복수시장, 시세(마켓데이터)·정보이용사·Non-Display, 청산(KRX CCP), 예탁·결제(KSD), 증권금융(KSFC) 및 회원 구조",
    "chapters": PART2A_CHAPTERS + PART2B_CHAPTERS,
}

PARTS = [PART1, PART2, PART3, PART4, APPENDIX]

# Inject deep dives into each chapter cleanly (avoid duplicating if re-run)
for part in PARTS:
    for ch in part["chapters"]:
        extra = DEEP_DIVES.get(ch["id"], [])
        if extra:
            ch["blocks"] = list(ch["blocks"]) + list(extra)


def fmt_inline(text: str) -> str:
    s = html.escape(text)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", s)
    s = s.replace("\n", "<br>")
    return s


def render_block(blk: dict) -> str:
    t = blk["type"]
    if t == "p":
        return f'<p>{fmt_inline(blk["text"])}</p>'
    if t == "h3":
        return f'<h3>{fmt_inline(blk["text"])}</h3>'
    if t == "h4":
        return f'<h4>{fmt_inline(blk["text"])}</h4>'
    if t == "list":
        lis = []
        for item in blk["items"]:
            title = fmt_inline(item["title"])
            desc = fmt_inline(item["desc"])
            lis.append(f'<li><strong>{title}</strong>: {desc}</li>')
        return '<ul class="rich-list">' + "".join(lis) + "</ul>"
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
        variant = blk.get("variant", "note")
        badge = "팁" if variant == "tip" else "노트"
        raw_title = re.sub(r"^(팁|노트)\s*:\s*", "", blk["title"])
        title = fmt_inline(raw_title)
        paras = "".join(f"<p>{fmt_inline(line)}</p>" for line in blk["body"])
        return (
            f'<div class="callout callout-{variant}">'
            f'<div class="callout-head"><span class="callout-badge">{badge}</span><span class="callout-title">{title}</span></div>'
            f'<div class="callout-body">{paras}</div></div>'
        )
    if t == "diagram":
        svg = KR_DIAGRAMS.get(blk["id"], "")
        cap = fmt_inline(blk.get("caption", ""))
        return f'<figure class="diagram-box">{svg}<figcaption>{cap}</figcaption></figure>'
    return ""


def build_toc_entries() -> list[dict]:
    entries = []
    for p in PARTS:
        ch_list = []
        for ch in p["chapters"]:
            subs = [b["text"] for b in ch["blocks"] if b["type"] == "h3"]
            ch_list.append({"id": ch["id"], "number": ch["number"], "title": ch["title"], "subs": subs})
        entries.append({"id": p["id"], "number": p["number"], "title": p["title"], "chapters": ch_list})
    return entries


def build_interactive_html() -> str:
    toc = build_toc_entries()

    # Sidebar TOC
    sidebar_parts = []
    for p in toc:
        links = []
        for ch in p["chapters"]:
            links.append(
                f'<a class="toc-link" href="#{ch["id"]}" data-target="{ch["id"]}">'
                f'<span class="toc-num">{html.escape(ch["number"])}</span>'
                f'<span>{html.escape(ch["title"])}</span></a>'
            )
        sidebar_parts.append(
            f'<details open><summary>{html.escape(p["number"])} {html.escape(p["title"])}</summary>'
            f'<div class="toc-group">{"".join(links)}</div></details>'
        )

    # Main content
    body_parts = []
    for p in PARTS:
        ch_html = []
        for ch in p["chapters"]:
            blocks_html = "\n".join(render_block(b) for b in ch["blocks"])
            ch_html.append(
                f'<section class="chapter" id="{ch["id"]}" data-search-section="true">'
                f'<div class="chapter-head"><span class="ch-num">{html.escape(ch["number"])}</span>'
                f'<h2>{html.escape(ch["title"])}</h2></div>'
                f'{blocks_html}</section>'
            )
        body_parts.append(
            f'<div class="part-banner" id="{p["id"]}">'
            f'<span class="part-kicker">{html.escape(p["number"])}</span>'
            f'<h1>{html.escape(p["title"])}</h1>'
            f'<p>{html.escape(p["subtitle"])}</p></div>'
            + "\n".join(ch_html)
        )

    return f"""<!DOCTYPE html>
<html lang="ko" data-theme="light">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
  <meta name="referrer" content="no-referrer">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 36 36'%3E%3Crect width='36' height='36' rx='10' fill='%23087b6b'/%3E%3Cpath d='M8 25V12l7 6v7H8zm7-7l7-7 6 6v8h-6v-5l-4 4-3-6z' fill='%23fff'/%3E%3C/svg%3E">
  <title>한국 자본시장 구조 (2026.12.31) · Market Atlas</title>
  <meta name="description" content="2026년 12월 31일 현재 기준 한국 자본시장 구조 전권 해설 — 자본시장법·KRX·넥스트레이드(NXT)·시세/정보이용사/Non-Display·청산(KRX CCP)·예탁(KSD)·증권금융(KSFC)·Order Flow·K-SOR·매매규칙">
  <style>
    :root {{
      --ink:#13223c; --navy:#0e1e38; --muted:#56677f; --body-ink:#2f4059;
      --soft:#f5f8fc; --surface:#ffffff; --page-bg:#ffffff; --line:#dfe6ef;
      --blue:#2459de; --kr:#087b6b; --kr-soft:#edf9f6; --kr-border:#99e0d2;
      --tint:#eaf2ff; --header-bg:rgba(255,255,255,.96);
      --note-bg:#edf4ff; --note-ink:#1e3a8a; --note-border:#93c5fd;
      --tip-bg:#ecfaf4; --tip-ink:#065f46; --tip-border:#6ee7b7;
      --code-bg:#eef3fa; --code-ink:#183d8f;
      --header:70px;
      font-family:-apple-system,BlinkMacSystemFont,"Pretendard","Apple SD Gothic Neo","Noto Sans KR","Malgun Gothic",Arial,sans-serif;
      color:var(--ink); line-height:1.68; letter-spacing:-.02em; word-break:keep-all; overflow-wrap:anywhere; font-size:16px;
    }}
    [data-theme="dark"] {{
      --ink:#e4edf9; --navy:#f8fbff; --muted:#93a7c4; --body-ink:#c8d6ea;
      --soft:#152137; --surface:#0f182a; --page-bg:#0a101d; --line:#23334f;
      --blue:#5e94ff; --kr:#2dd4bf; --kr-soft:#102b29; --kr-border:#1f5e57;
      --tint:#182b50; --header-bg:rgba(10,16,29,.95);
      --note-bg:#142544; --note-ink:#a8c7ff; --note-border:#2b4c8c;
      --tip-bg:#102a25; --tip-ink:#5eead4; --tip-border:#1d6b5e;
      --code-bg:#1a2a47; --code-ink:#9fc0ff;
    }}
    *,*::before,*::after {{ box-sizing:border-box; }}
    body {{ margin:0; background:var(--page-bg); color:var(--ink); }}
    a {{ color:inherit; text-decoration:none; }}
    button,input {{ font:inherit; color:inherit; }}
    header {{
      position:sticky; top:0; z-index:20; height:var(--header);
      background:var(--header-bg); backdrop-filter:blur(10px);
      border-bottom:1px solid var(--line);
    }}
    .shell {{ width:min(92%,1280px); margin:0 auto; }}
    .top {{ height:100%; display:flex; align-items:center; gap:24px; }}
    .brand {{ display:flex; align-items:center; gap:10px; font-weight:800; font-size:19px; color:var(--navy); white-space:nowrap; }}
    .brand small {{ font-size:12px; font-weight:600; color:var(--kr); background:var(--kr-soft); border:1px solid var(--kr-border); padding:2px 8px; border-radius:99px; }}
    nav {{ display:flex; align-items:center; gap:20px; height:100%; overflow-x:auto; }}
    nav a {{ font-size:14.5px; font-weight:600; color:var(--muted); white-space:nowrap; padding:6px 2px; border-bottom:2.5px solid transparent; }}
    nav a:hover {{ color:var(--kr); }}
    nav a.active {{ color:var(--kr); font-weight:800; border-bottom-color:var(--kr); }}
    .tools {{ margin-left:auto; display:flex; align-items:center; gap:10px; }}
    .pdf-btn {{
      display:inline-flex; align-items:center; gap:6px; padding:8px 14px; border-radius:9px;
      background:var(--kr); color:#fff; font-size:13.5px; font-weight:700; white-space:nowrap;
    }}
    .pdf-btn:hover {{ opacity:.9; color:#fff; }}
    .icon-btn {{
      width:38px; height:38px; border-radius:9px; border:1px solid var(--line); background:var(--surface);
      display:grid; place-items:center; cursor:pointer;
    }}
    .icon-btn:hover {{ border-color:var(--kr); color:var(--kr); }}

    .hero {{
      background:linear-gradient(135deg, var(--kr-soft) 0%, var(--soft) 100%);
      border-bottom:1px solid var(--line); padding:44px 0 38px;
    }}
    .hero-badge {{
      display:inline-flex; align-items:center; gap:8px; padding:5px 12px; border-radius:99px;
      background:var(--surface); border:1px solid var(--kr-border); color:var(--kr); font-size:13px; font-weight:700; margin-bottom:14px;
    }}
    .hero h1 {{ margin:0 0 12px; font-size:clamp(28px,3.6vw,40px); color:var(--navy); letter-spacing:-.04em; line-height:1.25; }}
    .hero p {{ margin:0 0 22px; max-width:860px; color:var(--body-ink); font-size:16.5px; }}
    .hero-stats {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(170px,1fr)); gap:12px; margin-top:20px; }}
    .stat-card {{
      background:var(--surface); border:1px solid var(--line); border-radius:12px; padding:14px 16px;
    }}
    .stat-card strong {{ display:block; font-size:18px; color:var(--kr); margin-bottom:3px; }}
    .stat-card span {{ font-size:13px; color:var(--muted); }}

    .layout {{ display:grid; grid-template-columns:280px minmax(0,1fr); gap:36px; padding:32px 0 80px; align-items:start; }}
    aside {{
      position:sticky; top:calc(var(--header) + 18px);
      max-height:calc(100vh - var(--header) - 36px); overflow-y:auto;
      border:1px solid var(--line); border-radius:14px; padding:16px 14px; background:var(--surface);
    }}
    .search-box {{ margin-bottom:12px; }}
    .search-box input {{
      width:100%; padding:9px 12px; border-radius:9px; border:1px solid var(--line);
      background:var(--soft); font-size:13.5px;
    }}
    .search-meta {{ font-size:12px; color:var(--muted); margin:6px 2px 0; min-height:16px; }}
    details {{ border-top:1px solid var(--line); padding:6px 0; }}
    details:first-of-type {{ border-top:none; }}
    summary {{ cursor:pointer; font-size:13.5px; font-weight:800; color:var(--navy); padding:8px 4px; }}
    .toc-group {{ display:flex; flex-direction:column; gap:2px; padding-bottom:6px; }}
    .toc-link {{
      display:flex; gap:8px; padding:7px 9px; border-radius:8px; font-size:13.5px; color:var(--body-ink); line-height:1.4;
    }}
    .toc-link:hover, .toc-link.active {{ background:var(--kr-soft); color:var(--kr); font-weight:700; }}
    .toc-num {{ font-weight:800; color:var(--kr); flex:none; }}

    article {{ min-width:0; }}
    .part-banner {{
      margin:44px 0 26px; padding:28px 30px; border-radius:16px;
      background:linear-gradient(135deg, var(--navy) 0%, #0a4942 100%); color:#fff;
    }}
    .part-banner:first-child {{ margin-top:0; }}
    .part-kicker {{ display:inline-block; font-size:13px; font-weight:800; letter-spacing:.05em; color:#5eead4; margin-bottom:6px; }}
    .part-banner h1 {{ margin:0 0 8px; font-size:28px; color:#fff; letter-spacing:-.03em; }}
    .part-banner p {{ margin:0; font-size:15px; color:#d1fae5; line-height:1.65; }}

    .chapter {{ margin-bottom:46px; padding-bottom:34px; border-bottom:1px solid var(--line); scroll-margin-top:88px; }}
    .chapter-head {{ display:flex; align-items:baseline; gap:12px; margin-bottom:18px; border-bottom:2px solid var(--kr); padding-bottom:10px; }}
    .ch-num {{ font-size:24px; font-weight:900; color:var(--kr); }}
    .chapter h2 {{ margin:0; font-size:24px; color:var(--navy); letter-spacing:-.035em; }}
    .chapter h3 {{ margin:28px 0 12px; font-size:18.5px; color:var(--navy); padding-left:11px; border-left:3.5px solid var(--kr); }}
    .chapter h4 {{ margin:22px 0 10px; font-size:16.5px; color:var(--kr); }}
    .chapter p {{ margin:12px 0; color:var(--body-ink); font-size:15.8px; line-height:1.82; }}
    code {{ font-family:ui-monospace,SFMono-Regular,Menlo,monospace; font-size:.87em; background:var(--code-bg); color:var(--code-ink); padding:2px 6px; border-radius:5px; }}
    .rich-list {{ margin:14px 0; padding-left:20px; display:flex; flex-direction:column; gap:10px; }}
    .rich-list li {{ color:var(--body-ink); font-size:15.5px; line-height:1.78; }}

    .tbl-wrap {{ margin:20px 0; overflow-x:auto; border:1px solid var(--line); border-radius:12px; background:var(--surface); }}
    .tbl-caption {{ padding:11px 16px; font-size:13.5px; font-weight:800; color:var(--navy); background:var(--soft); border-bottom:1px solid var(--line); }}
    table {{ width:100%; border-collapse:collapse; font-size:14.2px; }}
    th {{ text-align:left; padding:11px 14px; background:var(--soft); color:var(--navy); font-weight:800; border-bottom:1.5px solid var(--line); white-space:nowrap; }}
    td {{ padding:11px 14px; border-bottom:1px solid var(--line); color:var(--body-ink); vertical-align:top; line-height:1.65; }}
    tbody tr:last-child td {{ border-bottom:none; }}

    .callout {{ margin:22px 0; border-radius:12px; padding:16px 20px; border:1px solid; }}
    .callout-note {{ background:var(--note-bg); border-color:var(--note-border); }}
    .callout-tip {{ background:var(--tip-bg); border-color:var(--tip-border); }}
    .callout-head {{ display:flex; align-items:center; gap:9px; margin-bottom:10px; }}
    .callout-badge {{ font-size:11.5px; font-weight:800; padding:2px 9px; border-radius:99px; color:#fff; }}
    .callout-note .callout-badge {{ background:var(--blue); }}
    .callout-tip .callout-badge {{ background:var(--kr); }}
    .callout-title {{ font-size:15px; font-weight:800; }}
    .callout-note .callout-title {{ color:var(--note-ink); }}
    .callout-tip .callout-title {{ color:var(--tip-ink); }}
    .callout-body p {{ margin:7px 0; font-size:14.8px; line-height:1.75; }}

    .diagram-box {{ margin:24px 0; padding:14px; border:1px solid var(--line); border-radius:14px; background:#ffffff; }}
    .diagram-box svg {{ width:100%; height:auto; display:block; }}
    .diagram-box figcaption {{ margin-top:10px; text-align:center; font-size:13px; font-weight:700; color:#475569; }}

    mark.hl {{ background:#fde047; color:#0f172a; padding:0 2px; border-radius:3px; }}
    footer {{ border-top:1px solid var(--line); padding:26px 0 40px; font-size:13.5px; color:var(--muted); background:var(--soft); }}
    .foot-row {{ display:flex; flex-wrap:wrap; justify-content:space-between; gap:14px; align-items:center; }}

    @media (max-width: 960px) {{
      .layout {{ grid-template-columns:1fr; }}
      aside {{ position:static; max-height:none; }}
      .pdf-btn span {{ display:none; }}
    }}
  </style>
</head>
<body>
  <header>
    <div class="shell top">
      <a class="brand" href="index.html">
        <span>Market Atlas</span>
        <small>한국 자본시장</small>
      </a>
      <nav aria-label="포털 내비게이션">
        <a href="index.html#overview">포털 홈</a>
        <a href="index.html#guide/p1-legal-system">미국 자본시장</a>
        <a href="kr-capital-market.html" class="active">한국 자본시장</a>
        <a href="us-kr-comparison.html">한·미 제도 비교</a>
        <a href="index.html#labs/lab-orderbook">매칭 랩(12)</a>
        <a href="index.html#glossary">용어집</a>
      </nav>
      <div class="tools">
        <a class="pdf-btn" href="한국 자본시장 구조_20261231.pdf" download>PDF 받기 <span>(전권)</span></a>
        <button type="button" class="icon-btn" id="theme-toggle" title="라이트/다크 전환" aria-label="테마 전환">◐</button>
      </div>
    </div>
  </header>

  <section class="hero">
    <div class="shell">
      <div class="hero-badge">2026년 12월 31일 현행 · 공개 법령·KRX/NXT 규정·공시 기반</div>
      <h1>한국 자본시장 구조</h1>
      <p>자본시장법 통합 규율 체계부터 KRX·넥스트레이드(NXT) 12시간 복수시장, 시세(마켓데이터)·정보이용사·Non-Display 과금, KRX 중앙청산(CCP), 한국예탁결제원(KSD) 전자증권·DVP·2028 T+1 로드맵, 한국증권금융(KSFC) 예탁금 별도예치, Order Flow·K-SOR 및 2026년 9월 신설 KRX 애프터마켓까지 대한민국 자본시장의 전체 미시구조를 체계적으로 집대성했습니다.</p>
      <div class="hero-stats">
        <div class="stat-card"><strong>4개 파트 + 부록 · 19개 장</strong><span>법규·인프라·Order Flow·Trading Rule·용어집</span></div>
        <div class="stat-card"><strong>12시간 복수주식시장</strong><span>NXT(08~20시) × KRX 애프터(16~20시)</span></div>
        <div class="stat-card"><strong>Post-Trade 3축</strong><span>KRX CCP · KSD CSD · KSFC 증권금융</span></div>
        <div class="stat-card"><strong>시세 · Non-Display</strong><span>KRX 정보이용규정 · 코스콤 통합시세</span></div>
        <div class="stat-card"><strong>2026 최신 현행화</strong><span>증권거래세 0.20% · NSDS · T+1 로드맵</span></div>
      </div>
    </div>
  </section>

  <main class="shell layout">
    <aside aria-label="목차 및 본문 검색">
      <div class="search-box">
        <input type="search" id="doc-search" placeholder="본문 키워드 검색 (예: NXT, Non-Display, KSFC, VI)...">
        <div class="search-meta" id="search-meta">전체 19개 장 표시 중</div>
      </div>
      {"".join(sidebar_parts)}
    </aside>

    <article id="doc-body">
      {"".join(body_parts)}
    </article>
  </main>

  <footer>
    <div class="shell foot-row">
      <div><strong>한국 자본시장 구조 (2026.12.31 기준)</strong> · 공개 법령(law.go.kr), 금융위·금감원 보도자료, KRX 규정집(rule.krx.co.kr), NXT·KSD·KSFC·KOFIA·코스콤 공개 자료 기반 작성</div>
      <div style="display:flex;gap:14px;">
        <a href="한국 자본시장 구조_20261231.pdf" download>한국 자본시장 PDF</a>
        <a href="us-kr-comparison.html">미국-한국 제도 비교 →</a>
      </div>
    </div>
  </footer>

  <script>
    (function () {{
      var root = document.documentElement;
      var saved = '';
      try {{ saved = localStorage.getItem('uscm_theme_v2') || ''; }} catch (e) {{}}
      if (saved === 'dark') root.setAttribute('data-theme', 'dark');
      document.getElementById('theme-toggle').addEventListener('click', function () {{
        var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
        root.setAttribute('data-theme', next);
        try {{ localStorage.setItem('uscm_theme_v2', next); }} catch (e) {{}}
      }});

      // Active TOC highlight on scroll
      var sections = Array.from(document.querySelectorAll('section.chapter'));
      var tocLinks = Array.from(document.querySelectorAll('.toc-link'));
      if ('IntersectionObserver' in window) {{
        var io = new IntersectionObserver(function (entries) {{
          entries.forEach(function (e) {{
            if (e.isIntersecting) {{
              tocLinks.forEach(function (a) {{
                a.classList.toggle('active', a.getAttribute('data-target') === e.target.id);
              }});
            }}
          }});
        }}, {{ rootMargin: '-15% 0px -70% 0px' }});
        sections.forEach(function (s) {{ io.observe(s); }});
      }}

      // Instant section filter search
      var input = document.getElementById('doc-search');
      var meta = document.getElementById('search-meta');
      input.addEventListener('input', function () {{
        var q = input.value.trim().toLowerCase();
        var shown = 0;
        sections.forEach(function (sec) {{
          var hit = !q || sec.textContent.toLowerCase().indexOf(q) !== -1;
          sec.style.display = hit ? '' : 'none';
          if (hit) shown++;
        }});
        tocLinks.forEach(function (a) {{
          var target = document.getElementById(a.getAttribute('data-target'));
          a.style.display = target && target.style.display === 'none' ? 'none' : '';
        }});
        meta.textContent = q ? ('검색 결과: ' + shown + '개 장 일치') : ('전체 ' + sections.length + '개 장 표시 중');
      }});
    }})();
  </script>
</body>
</html>
"""


def build_print_html() -> str:
    toc = build_toc_entries()

    # Build formal book TOC
    toc_rows = []
    for p in toc:
        toc_rows.append(
            f'<div class="toc-part"><span>{html.escape(p["number"])} {html.escape(p["title"])}</span></div>'
        )
        for ch in p["chapters"]:
            toc_rows.append(
                f'<div class="toc-ch"><span>{html.escape(ch["number"])} {html.escape(ch["title"])}</span></div>'
            )
            for s in ch["subs"]:
                toc_rows.append(f'<div class="toc-sub">{html.escape(s)}</div>')

    # Build Parts & Chapters
    content_html = []
    for p in PARTS:
        content_html.append(
            f'<div class="part-cover">'
            f'<div class="part-cover-rule"></div>'
            f'<div class="part-cover-num">{html.escape(p["number"])}</div>'
            f'<div class="part-cover-title">{html.escape(p["title"])}</div>'
            f'<div class="part-cover-sub">{html.escape(p["subtitle"])}</div>'
            f'</div>'
        )
        for idx, ch in enumerate(p["chapters"]):
            blocks_html = "\n".join(render_block(b) for b in ch["blocks"])
            page_cls = "chapter-start" if idx > 0 else "chapter-first"
            content_html.append(
                f'<section class="pdf-chapter {page_cls}">'
                f'<div class="pdf-ch-num">{html.escape(ch["number"])}</div>'
                f'<h2 class="pdf-ch-title">{html.escape(ch["title"])}</h2>'
                f'<div class="pdf-ch-rule"></div>'
                f'{blocks_html}</section>'
            )

    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <title>한국 자본시장 구조 (2026년 12월 31일 기준)</title>
  <style>
    @page {{
      size: A4;
      margin: 22mm 18mm 22mm 18mm;
    }}
    @page :first {{
      margin: 24mm 20mm 24mm 20mm;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: "Apple SD Gothic Neo", "Pretendard", "Noto Sans KR", "Malgun Gothic", sans-serif;
      color: #16243b;
      font-size: 9.8pt;
      line-height: 1.72;
      word-break: keep-all;
      overflow-wrap: anywhere;
    }}

    /* Cover Page (mirroring US PDF clean minimalist authority) */
    .cover {{
      height: 244mm;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      page-break-after: always;
    }}
    .cover-top {{
      padding-top: 26mm;
      border-bottom: 1.8pt solid #0e1e38;
      padding-bottom: 8mm;
      text-align: right;
    }}
    .cover-kicker {{
      font-size: 10pt;
      font-weight: 700;
      color: #087b6b;
      letter-spacing: 0.08em;
      margin-bottom: 4mm;
    }}
    .cover-title {{
      font-size: 30pt;
      font-weight: 900;
      color: #0e1e38;
      letter-spacing: -0.04em;
      line-height: 1.2;
    }}
    .cover-sub {{
      margin-top: 5mm;
      font-size: 11.5pt;
      color: #475569;
      font-weight: 500;
    }}
    .cover-mid {{
      margin-top: 18mm;
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 6mm;
    }}
    .cover-box {{
      border: 0.8pt solid #cbd5e1;
      border-left: 3pt solid #087b6b;
      border-radius: 6px;
      padding: 4.5mm 5.5mm;
      background: #f8fafc;
    }}
    .cover-box strong {{ display: block; font-size: 10pt; color: #0e1e38; margin-bottom: 1.5mm; }}
    .cover-box span {{ font-size: 8.6pt; color: #475569; line-height: 1.5; }}
    .cover-foot {{
      border-top: 0.8pt solid #cbd5e1;
      padding-top: 5mm;
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      gap: 8mm;
      font-size: 8.6pt;
      color: #475569;
    }}
    .cover-foot span:first-child {{ white-space: nowrap; flex-shrink: 0; }}

    /* TOC Page */
    .toc-page {{ page-break-after: always; }}
    .toc-heading {{
      font-size: 20pt;
      font-weight: 900;
      color: #0e1e38;
      border-bottom: 1.5pt solid #0e1e38;
      padding-bottom: 4mm;
      margin-bottom: 6mm;
    }}
    .toc-part {{
      font-size: 11.2pt;
      font-weight: 900;
      color: #087b6b;
      margin-top: 5.5mm;
      margin-bottom: 2mm;
      padding-bottom: 1mm;
      border-bottom: 0.6pt solid #cbd5e1;
    }}
    .toc-ch {{
      font-size: 9.8pt;
      font-weight: 700;
      color: #0e1e38;
      margin-left: 4mm;
      margin-top: 1.6mm;
    }}
    .toc-sub {{
      font-size: 8.7pt;
      color: #475569;
      margin-left: 10mm;
      line-height: 1.45;
    }}

    /* Part Cover */
    .part-cover {{
      page-break-before: always;
      page-break-after: always;
      padding-top: 28mm;
    }}
    .part-cover-rule {{
      border-top: 2pt solid #0e1e38;
      margin-bottom: 8mm;
    }}
    .part-cover-num {{
      font-size: 17pt;
      font-weight: 900;
      color: #087b6b;
      margin-bottom: 3mm;
    }}
    .part-cover-title {{
      font-size: 26pt;
      font-weight: 900;
      color: #0e1e38;
      letter-spacing: -0.04em;
      margin-bottom: 7mm;
    }}
    .part-cover-sub {{
      font-size: 11pt;
      color: #475569;
      line-height: 1.75;
      max-width: 155mm;
    }}

    /* Chapters */
    .chapter-start {{ page-break-before: always; }}
    .pdf-ch-num {{ font-size: 16pt; font-weight: 900; color: #087b6b; line-height: 1.2; }}
    .pdf-ch-title {{
      font-size: 19pt;
      font-weight: 900;
      color: #0e1e38;
      margin: 1mm 0 3mm;
      letter-spacing: -0.03em;
    }}
    .pdf-ch-rule {{
      border-bottom: 1.2pt solid #087b6b;
      margin-bottom: 6mm;
    }}
    h3 {{
      font-size: 12pt;
      font-weight: 800;
      color: #0e1e38;
      margin: 6.5mm 0 2.5mm;
      padding-left: 3mm;
      border-left: 2.5pt solid #087b6b;
      page-break-after: avoid;
      break-after: avoid;
    }}
    h4 {{
      font-size: 10.5pt;
      font-weight: 800;
      color: #087b6b;
      margin: 4.5mm 0 2mm;
      page-break-after: avoid;
      break-after: avoid;
    }}
    p {{ margin: 2.6mm 0; text-align: left; }}
    code {{
      font-family: Menlo, Consolas, monospace;
      font-size: 8.6pt;
      background: #eef3fa;
      color: #183d8f;
      padding: 0.5pt 3pt;
      border-radius: 3px;
    }}
    .rich-list {{ margin: 3mm 0; padding-left: 5.5mm; }}
    .rich-list li {{ margin-bottom: 2.2mm; }}

    /* Tables */
    .tbl-wrap {{
      margin: 4.5mm 0 5.5mm;
      page-break-inside: auto;
    }}
    .tbl-caption {{
      font-size: 9pt;
      font-weight: 800;
      color: #0e1e38;
      margin-bottom: 1.8mm;
      page-break-after: avoid;
      break-after: avoid;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 8.4pt;
      line-height: 1.52;
    }}
    thead {{ display: table-header-group; }}
    tr {{ page-break-inside: avoid; break-inside: avoid; }}
    th {{
      background: #eef5f4;
      color: #0e1e38;
      font-weight: 800;
      text-align: left;
      padding: 2.4mm 2.8mm;
      border-top: 1.2pt solid #087b6b;
      border-bottom: 0.9pt solid #087b6b;
    }}
    td {{
      padding: 2.3mm 2.8mm;
      border-bottom: 0.5pt solid #cbd5e1;
      vertical-align: top;
      color: #1e293b;
      word-break: keep-all;
      overflow-wrap: break-word;
    }}
    td:first-child {{
      min-width: 26mm;
      font-weight: 700;
      color: #0e1e38;
    }}

    /* Callouts (mirroring US PDF 팁/노트 boxes) */
    .callout {{
      margin: 4.5mm 0;
      padding: 3.5mm 4.5mm;
      border-radius: 5px;
      page-break-inside: avoid;
      break-inside: avoid;
    }}
    .callout-note {{
      background: #f3f7fe;
      border: 0.7pt solid #bfdbfe;
      border-left: 3pt solid #2459de;
    }}
    .callout-tip {{
      background: #f0faf7;
      border: 0.7pt solid #a7f3d0;
      border-left: 3pt solid #087b6b;
    }}
    .callout-head {{
      display: flex;
      align-items: center;
      gap: 2.5mm;
      margin-bottom: 2mm;
    }}
    .callout-badge {{
      font-size: 7.5pt;
      font-weight: 800;
      color: #fff;
      padding: 0.6mm 2.2mm;
      border-radius: 99px;
    }}
    .callout-note .callout-badge {{ background: #2459de; }}
    .callout-tip .callout-badge {{ background: #087b6b; }}
    .callout-title {{ font-size: 9.4pt; font-weight: 800; color: #0e1e38; }}
    .callout-body p {{ margin: 1.4mm 0; font-size: 8.8pt; line-height: 1.6; color: #1e293b; }}

    /* SVG Diagrams */
    .diagram-box {{
      margin: 5mm 0;
      padding: 2.5mm;
      border: 0.6pt solid #cbd5e1;
      border-radius: 6px;
      background: #ffffff;
      page-break-inside: avoid;
      break-inside: avoid;
    }}
    .diagram-box svg {{ width: 100%; height: auto; display: block; }}
    .diagram-box figcaption {{
      margin-top: 2mm;
      text-align: center;
      font-size: 8.4pt;
      font-weight: 700;
      color: #475569;
    }}
  </style>
</head>
<body>
  <!-- Cover Page -->
  <section class="cover">
    <div>
      <div class="cover-top">
        <div class="cover-kicker">KOREA CAPITAL MARKET ARCHITECTURE · 2026.12.31 EDITION</div>
        <div class="cover-title">한국 자본시장 구조</div>
        <div class="cover-sub">법규 체계 · 시장참여자 및 핵심 인프라 · Order Flow · 주요 Trading Rule</div>
      </div>
      <div class="cover-mid">
        <div class="cover-box">
          <strong>파트 I. 자본시장 관련 법규</strong>
          <span>4계층 위임 구조, 자본시장법 포괄주의·공시·최선집행의무(제68조), ATS 15%/30% 룰·비조치의견서, NSDS 공매도 전산화, 2026 증권거래세(0.20%)</span>
        </div>
        <div class="cover-box">
          <strong>파트 II. 시장참여자 및 인프라</strong>
          <span>FSC·FSS·KRX·KOFIA, KRX vs. 넥스트레이드(NXT), 시세·정보이용사·Non-Display·코스콤, KRX CCP 청산, KSD 전자증권·DVP·T+1, 한국증권금융(KSFC)</span>
        </div>
        <div class="cover-box">
          <strong>파트 III. Order Flow</strong>
          <span>100% Lit 개인 경합, 다크풀 부재 환경의 기관 대량집행, MM/LP·프로그램·NSDS 공매도 흐름, 복수시장 통합시세 및 K-SOR 분할 라우팅</span>
        </div>
        <div class="cover-box">
          <strong>파트 IV. 주요 Trading Rule</strong>
          <span>12시간 복수시장(KRX 애프터마켓 2026.9 신설)·파생 자체 야간거래, 7구간 호가단위·중간가/스톱지정가, ±30%·CB·사이드카·VI, 시/종가 단일가·임의종료</span>
        </div>
      </div>
    </div>
    <div class="cover-foot">
      <span><strong>기준 시점:</strong> 2026년 12월 31일 현행</span>
      <span><strong>근거 자료:</strong> 국가법령정보센터(law.go.kr) · KRX 법규포털(rule.krx.co.kr) · 금융위/금감원·NXT·KSD·KSFC·KOFIA 공개 공시</span>
    </div>
  </section>

  <!-- TOC Page -->
  <section class="toc-page">
    <div class="toc-heading">차례</div>
    {"".join(toc_rows)}
  </section>

  <!-- Body -->
  {"".join(content_html)}
</body>
</html>
"""


def main() -> None:
    # 1. Write interactive HTML
    html_out = ROOT / "kr-capital-market.html"
    html_out.write_text(build_interactive_html(), encoding="utf-8")
    print(f"[OK] Wrote {html_out.name} ({html_out.stat().st_size / 1024:.1f} KB)")

    # 2. Write temporary print HTML & render PDF via Playwright Chromium
    scratch_dir = Path("/Users/jamin/.gemini/antigravity/brain/08a36f49-c7c2-401e-80e2-4c275ea5a225/scratch")
    scratch_dir.mkdir(parents=True, exist_ok=True)
    print_html_path = scratch_dir / "kr_capital_market_print.html"
    print_html_path.write_text(build_print_html(), encoding="utf-8")

    pdf_out = ROOT / "한국 자본시장 구조_20261231.pdf"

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
            margin={"top": "22mm", "bottom": "22mm", "left": "18mm", "right": "18mm"},
            header_template=(
                '<div style="width:100%;font-size:8px;color:#64748b;padding:0 18mm;'
                'font-family:Apple SD Gothic Neo,sans-serif;display:flex;justify-content:space-between;'
                'border-bottom:0.5px solid #e2e8f0;padding-bottom:3px;">'
                '<span>한국 자본시장 구조 (2026년 12월 31일 기준)</span>'
                '<span>Market Atlas · Public Edition</span></div>'
            ),
            footer_template=(
                '<div style="width:100%;font-size:8px;color:#64748b;padding:0 18mm;'
                'font-family:Apple SD Gothic Neo,sans-serif;display:flex;justify-content:space-between;">'
                '<span>law.go.kr · rule.krx.co.kr · FSC/FSS · NXT · KSD · KSFC 공개 규정 기반</span>'
                '<span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>'
            ),
        )
        browser.close()

    print(f"[OK] Rendered {pdf_out.name} ({pdf_out.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
