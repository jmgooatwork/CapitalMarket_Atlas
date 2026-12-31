# -*- coding: utf-8 -*-
"""
6 bespoke side-by-side comparative vector SVG diagrams for
『미국-한국 자본시장 제도 비교 (2026년 12월 31일 기준)』
US = Blue (#2459de), KR = Emerald (#087b6b), Takeaway/Alert = Amber (#d97706)
"""

CMP_DIAGRAMS = {
    "cmp_hours": """
<svg viewBox="0 0 820 280" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="미국 23시간 vs 한국 12시간 주식 거래시간 비교">
  <rect x="4" y="4" width="812" height="272" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
  <text x="24" y="32" font-size="14" font-weight="800" fill="#0e1e38">미국(23시간) vs. 한국(12시간) 주식시장 거래시간 및 연장세션 구조 비교 (각 현지 시각)</text>

  <!-- US Block -->
  <rect x="22" y="48" width="776" height="96" rx="10" fill="#f2f6fe" stroke="#93c5fd" stroke-width="1.3"/>
  <text x="36" y="70" font-size="12" font-weight="800" fill="#1e40af">미국 (US · ET 기준 · 하루 23시간 체제 — 2026.12.6 정규거래소 야간장 개시)</text>
  <!-- Timeline bars: 04:00 to 04:00 next day = 24h -> 740px -> ~30.8px/h -->
  <rect x="36" y="82" width="166" height="36" rx="5" fill="#60a5fa"/>
  <text x="119" y="99" text-anchor="middle" font-size="9.8" font-weight="800" fill="#fff">Pre-Market</text>
  <text x="119" y="112" text-anchor="middle" font-size="8.6" fill="#eff6ff">04:00 ~ 09:30</text>

  <rect x="204" y="82" width="204" height="36" rx="5" fill="#2459de"/>
  <text x="306" y="99" text-anchor="middle" font-size="10.2" font-weight="800" fill="#fff">Regular Market (정규장)</text>
  <text x="306" y="112" text-anchor="middle" font-size="8.6" fill="#dbeafe">09:30 ~ 16:00 (Rule 611 · LULD)</text>

  <rect x="410" y="82" width="124" height="36" rx="5" fill="#3b82f6"/>
  <text x="472" y="99" text-anchor="middle" font-size="9.8" font-weight="800" fill="#fff">After-Market</text>
  <text x="472" y="112" text-anchor="middle" font-size="8.6" fill="#eff6ff">16:00 ~ 20:00</text>

  <rect x="536" y="82" width="30" height="36" rx="4" fill="#cbd5e1"/>
  <text x="551" y="103" text-anchor="middle" font-size="8" font-weight="700" fill="#334155">휴장</text>

  <rect x="568" y="82" width="216" height="36" rx="5" fill="#1e3a8a"/>
  <text x="676" y="99" text-anchor="middle" font-size="9.8" font-weight="800" fill="#fff">Overnight Session (21:00 ~ 04:00)</text>
  <text x="676" y="112" text-anchor="middle" font-size="8.4" fill="#bfdbfe">일~목 · ±20% · 지정가 · Nasdaq/Arca/EDGX/ATS</text>
  <text x="36" y="135" font-size="9.3" fill="#1e3a8a">※ 09:30 시가·16:00 종가 경매 중에도 접속체결 병행 (NYSE Tape A 시가 제외) | 프리·애프터·야간장은 Rule 611·LULD 미적용</text>

  <!-- KR Block -->
  <rect x="22" y="156" width="776" height="104" rx="10" fill="#edf9f6" stroke="#6ee7b7" stroke-width="1.3"/>
  <text x="36" y="178" font-size="12" font-weight="800" fill="#065f46">한국 (KR · KST 기준 · 하루 12시간 복수주식시장 — 2026.9.14 KRX 애프터마켓 신설)</text>

  <rect x="36" y="190" width="96" height="36" rx="5" fill="#34d399"/>
  <text x="84" y="206" text-anchor="middle" font-size="9.3" font-weight="800" fill="#064e3b">NXT 프리</text>
  <text x="84" y="219" text-anchor="middle" font-size="8.3" fill="#064e3b">08:00~08:50</text>

  <rect x="134" y="190" width="44" height="36" rx="4" fill="#f59e0b"/>
  <text x="156" y="206" text-anchor="middle" font-size="8.6" font-weight="800" fill="#fff">시가</text>
  <text x="156" y="219" text-anchor="middle" font-size="7.6" fill="#fef3c7">~09:00</text>

  <rect x="180" y="190" width="262" height="36" rx="5" fill="#087b6b"/>
  <text x="311" y="206" text-anchor="middle" font-size="10.2" font-weight="800" fill="#fff">정규 접속매매 (KRX · NXT 메인 동시 경쟁)</text>
  <text x="311" y="219" text-anchor="middle" font-size="8.5" fill="#d1fae5">09:00(09:00:30) ~ 15:20 (±30% · VI · CB)</text>

  <rect x="444" y="190" width="38" height="36" rx="4" fill="#dc2626"/>
  <text x="463" y="206" text-anchor="middle" font-size="8.6" font-weight="800" fill="#fff">종가</text>
  <text x="463" y="219" text-anchor="middle" font-size="7.6" fill="#fee2e2">~15:30</text>

  <rect x="484" y="190" width="54" height="36" rx="4" fill="#64748b"/>
  <text x="511" y="206" text-anchor="middle" font-size="8.4" font-weight="800" fill="#fff">종가매매</text>
  <text x="511" y="219" text-anchor="middle" font-size="7.6" fill="#e2e8f0">~16:00</text>

  <rect x="540" y="190" width="244" height="36" rx="5" fill="#0f766e"/>
  <text x="662" y="206" text-anchor="middle" font-size="9.8" font-weight="800" fill="#fff">KRX(16~20시) · NXT(15:40~20시) 애프터</text>
  <text x="662" y="219" text-anchor="middle" font-size="8.4" fill="#ccfbf1">실시간 접속 · ±30% · VI · 지정가 · ETF 제외</text>

  <text x="36" y="246" font-size="9.3" fill="#064e3b">※ 시/종가 단일가 중 NXT 전면 중단 | KRX 프리마켓 2027년 말 목표 | KRX 파생상품은 자체 야간거래(18:00~06:00, 19시간) 별도 가동</text>
</svg>
""",

    "cmp_order_flow": """
<svg viewBox="0 0 820 315" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="미국 Wholesaler/Dark vs 한국 100% Lit Order Flow 비교">
  <defs>
    <marker id="cf-b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9z" fill="#2459de"/></marker>
    <marker id="cf-g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9z" fill="#087b6b"/></marker>
  </defs>
  <rect x="4" y="4" width="812" height="307" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
  <text x="24" y="32" font-size="14" font-weight="800" fill="#0e1e38">주문 흐름(Order Flow) 구조 대비: 미국 다층 장외/다크풀 vs. 한국 100% Lit 경합</text>

  <!-- Left Panel: US -->
  <rect x="20" y="46" width="382" height="250" rx="11" fill="#f2f6fe" stroke="#93c5fd" stroke-width="1.4"/>
  <text x="34" y="68" font-size="12" font-weight="800" fill="#1e40af">미국 (US) · Off-Exchange 약 50% (OTC 35~38% + ATS 11~14%)</text>

  <rect x="34" y="80" width="110" height="44" rx="7" fill="#2459de"/>
  <text x="89" y="100" text-anchor="middle" font-size="10.5" font-weight="800" fill="#fff">Retail 주문</text>
  <text x="89" y="114" text-anchor="middle" font-size="8.8" fill="#dbeafe">수수료 0원 · PFOF</text>
  <line x1="144" y1="102" x2="174" y2="102" stroke="#2459de" stroke-width="1.7" marker-end="url(#cf-b)"/>
  <rect x="178" y="78" width="210" height="50" rx="7" fill="#ffffff" stroke="#2459de"/>
  <text x="283" y="96" text-anchor="middle" font-size="10.3" font-weight="800" fill="#1e3a8a">Wholesaler (Citadel · Virtu)</text>
  <text x="283" y="111" text-anchor="middle" font-size="8.8" fill="#334155">독성 평가 → Clean 장외 내부화(Sub-Penny)</text>
  <text x="283" y="123" text-anchor="middle" font-size="8.5" font-weight="700" fill="#dc2626">Toxic 주문만 Lit 거래소로 외부화</text>

  <rect x="34" y="142" width="110" height="46" rx="7" fill="#1e3a8a"/>
  <text x="89" y="162" text-anchor="middle" font-size="10.5" font-weight="800" fill="#fff">기관 주문</text>
  <text x="89" y="177" text-anchor="middle" font-size="8.8" fill="#bfdbfe">Slicing · Waterfall</text>
  <line x1="144" y1="165" x2="174" y2="165" stroke="#2459de" stroke-width="1.7" marker-end="url(#cf-b)"/>
  <rect x="178" y="138" width="210" height="54" rx="7" fill="#ffffff" stroke="#6366f1"/>
  <text x="283" y="155" text-anchor="middle" font-size="10.3" font-weight="800" fill="#4338ca">① Dark-First (40+ ATS 다크풀)</text>
  <text x="283" y="170" text-anchor="middle" font-size="8.8" fill="#334155">Midpoint Peg · MinQty · 주문 세그멘테이션</text>
  <text x="283" y="184" text-anchor="middle" font-size="8.6" font-weight="700" fill="#4f46e5">② 잔량 → 16+ Lit 거래소 ISO 동시 스윕</text>

  <rect x="34" y="204" width="354" height="78" rx="8" fill="#ffffff" stroke="#93c5fd"/>
  <text x="48" y="223" font-size="10.2" font-weight="800" fill="#1e40af">미국 Order Flow 핵심 미시구조 특성</text>
  <text x="48" y="240" font-size="9.2" fill="#334155">• Rule 611 기계적 Trade-through 금지 (ISO · Price Display Sliding 필수)</text>
  <text x="48" y="256" font-size="9.2" fill="#334155">• Maker-Taker 리베이트(마이너스 요율) / Inverted / Speed Bump(IEX) 분화</text>
  <text x="48" y="272" font-size="9.2" font-weight="700" fill="#b45309">• 거래세 0% → HFT 초단타 회전·리베이트 채굴 극대화, Lit 독성 오염 딜레마</text>

  <!-- Right Panel: KR -->
  <rect x="418" y="46" width="382" height="250" rx="11" fill="#edf9f6" stroke="#6ee7b7" stroke-width="1.4"/>
  <text x="432" y="68" font-size="12" font-weight="800" fill="#065f46">한국 (KR) · 100% 공개 호가창(Lit Market) 양강 경합</text>

  <rect x="432" y="80" width="110" height="44" rx="7" fill="#087b6b"/>
  <text x="487" y="100" text-anchor="middle" font-size="10.5" font-weight="800" fill="#fff">개인 주문</text>
  <text x="487" y="114" text-anchor="middle" font-size="8.8" fill="#d1fae5">PFOF·내부화 금지</text>
  <line x1="542" y1="102" x2="572" y2="102" stroke="#087b6b" stroke-width="1.7" marker-end="url(#cf-g)"/>
  <rect x="576" y="78" width="210" height="50" rx="7" fill="#ffffff" stroke="#087b6b"/>
  <text x="681" y="96" text-anchor="middle" font-size="10.3" font-weight="800" fill="#065f46">증권사 OMS · K-SOR (제68조)</text>
  <text x="681" y="111" text-anchor="middle" font-size="8.8" fill="#334155">Taker(총비용) · Maker(체결가능성) 배분</text>
  <text x="681" y="123" text-anchor="middle" font-size="8.5" font-weight="700" fill="#047857">전량 KRX 또는 NXT 공개 오더북 직행</text>

  <rect x="432" y="142" width="110" height="46" rx="7" fill="#064e3b"/>
  <text x="487" y="162" text-anchor="middle" font-size="10.5" font-weight="800" fill="#fff">기관·외국인</text>
  <text x="487" y="177" text-anchor="middle" font-size="8.8" fill="#a7f3d0">다크풀 불허</text>
  <line x1="542" y1="165" x2="572" y2="165" stroke="#087b6b" stroke-width="1.7" marker-end="url(#cf-g)"/>
  <rect x="576" y="138" width="210" height="54" rx="7" fill="#ffffff" stroke="#0d9488"/>
  <text x="681" y="155" text-anchor="middle" font-size="10.3" font-weight="800" fill="#0f766e">장중 분할 + 대량/바스켓 + 종가단일가</text>
  <text x="681" y="170" text-anchor="middle" font-size="8.8" fill="#334155">VWAP/TWAP · 중간가 호가(0.5틱)</text>
  <text x="681" y="184" text-anchor="middle" font-size="8.6" font-weight="700" fill="#087b6b">공매도: 기관 잔고시스템 + KRX NSDS 검증</text>

  <rect x="432" y="204" width="354" height="78" rx="8" fill="#ffffff" stroke="#6ee7b7"/>
  <text x="446" y="223" font-size="10.2" font-weight="800" fill="#065f46">한국 Order Flow 핵심 미시구조 특성</text>
  <text x="446" y="240" font-size="9.2" fill="#334155">• 기계적 Rule 611 없음 → 증권사 최선집행의무(제68조 · 3개월 점검)</text>
  <text x="446" y="256" font-size="9.2" fill="#334155">• 양(+) 요율 내 NXT 차등수수료 경쟁 (리베이트 환급 없음)</text>
  <text x="446" y="272" font-size="9.2" font-weight="700" fill="#b45309">• 매도 거래세 0.20%(2026) → 현물 HFT 억제, 파생·ETF LP·개인 유동성 중심</text>
</svg>
""",

    "cmp_post_trade": """
<svg viewBox="0 0 820 295" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="미국 DTCC 통합지배 vs 한국 KRX/KSD/KSFC 3축 분업 Post-Trade 비교">
  <rect x="4" y="4" width="812" height="287" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
  <text x="24" y="32" font-size="14" font-weight="800" fill="#0e1e38">사후처리(Post-Trade) 아키텍처 대비: 미국 DTCC 통합 지배 vs. 한국 3축 전문화</text>

  <!-- US Side -->
  <rect x="20" y="46" width="382" height="230" rx="11" fill="#f2f6fe" stroke="#93c5fd" stroke-width="1.4"/>
  <text x="34" y="68" font-size="12" font-weight="800" fill="#1e40af">미국 (US) · 민간 지주회사 DTCC 산하 수직 통합</text>

  <rect x="34" y="78" width="354" height="34" rx="7" fill="#1e3a8a"/>
  <text x="211" y="99" text-anchor="middle" font-size="11.2" font-weight="800" fill="#fff">DTCC (User-Owned, User-Governed 민간 지주사)</text>

  <rect x="34" y="120" width="112" height="72" rx="7" fill="#ffffff" stroke="#2459de"/>
  <text x="90" y="138" text-anchor="middle" font-size="10.5" font-weight="800" fill="#1e40af">NSCC (CCP)</text>
  <text x="90" y="154" text-anchor="middle" font-size="8.8" fill="#334155">주식·ETF·회사채</text>
  <text x="90" y="168" text-anchor="middle" font-size="8.8" fill="#334155">CNS 순상계 ~98%</text>
  <text x="90" y="182" text-anchor="middle" font-size="8.6" font-weight="700" fill="#2563eb">T+1 완료 (2024.5)</text>

  <rect x="154" y="120" width="114" height="72" rx="7" fill="#ffffff" stroke="#2459de"/>
  <text x="211" y="138" text-anchor="middle" font-size="10.5" font-weight="800" fill="#1e40af">DTC (CSD)</text>
  <text x="211" y="154" text-anchor="middle" font-size="8.8" fill="#334155">중앙예탁·장부대체</text>
  <text x="211" y="168" text-anchor="middle" font-size="8.8" fill="#334155">DVP 최종결제</text>
  <text x="211" y="182" text-anchor="middle" font-size="8.6" font-weight="700" fill="#2563eb">Cede &amp; Co 명의</text>

  <rect x="276" y="120" width="112" height="72" rx="7" fill="#ffffff" stroke="#2459de"/>
  <text x="332" y="138" text-anchor="middle" font-size="10.5" font-weight="800" fill="#1e40af">FICC (국채)</text>
  <text x="332" y="154" text-anchor="middle" font-size="8.8" fill="#334155">미국 국채·MBS</text>
  <text x="332" y="168" text-anchor="middle" font-size="8.8" fill="#334155">Repo 청산 전담</text>
  <text x="332" y="182" text-anchor="middle" font-size="8.6" fill="#475569">단일 증금기관 없음</text>

  <rect x="34" y="202" width="354" height="62" rx="7" fill="#dbeafe" stroke="#60a5fa"/>
  <text x="48" y="220" font-size="9.8" font-weight="800" fill="#1e3a8a">• 청산회원 3계층 분업 발달: GCM(Apex·Pershing 대행) / DCM / NCM</text>
  <text x="48" y="237" font-size="9.6" fill="#1e40af">• 증권금융: 단일 전담기관 부재 → 프라임브로커·은행·SIPC/Rule 15c3-3 분산</text>
  <text x="48" y="253" font-size="9.6" font-weight="700" fill="#1d4ed8">• 결제주기: 2024년 5월 28일 T+1 전면 시행 완료</text>

  <!-- KR Side -->
  <rect x="418" y="46" width="382" height="230" rx="11" fill="#edf9f6" stroke="#6ee7b7" stroke-width="1.4"/>
  <text x="432" y="68" font-size="12" font-weight="800" fill="#065f46">한국 (KR) · KRX(청산) · KSD(예탁) · KSFC(증권금융) 3축 분업</text>

  <rect x="432" y="82" width="114" height="110" rx="8" fill="#fef3c7" stroke="#d97706" stroke-width="1.3"/>
  <text x="489" y="102" text-anchor="middle" font-size="10.8" font-weight="800" fill="#92400e">KRX (CCP)</text>
  <text x="489" y="120" text-anchor="middle" font-size="8.8" fill="#78350f">거래소+청산 통합</text>
  <text x="489" y="135" text-anchor="middle" font-size="8.8" fill="#78350f">KRX+NXT 통합차감</text>
  <text x="489" y="150" text-anchor="middle" font-size="8.8" fill="#78350f">장외 KRW IRS 청산</text>
  <text x="489" y="166" text-anchor="middle" font-size="8.6" font-weight="700" fill="#b45309">공동기금+결제적립금</text>
  <text x="489" y="182" text-anchor="middle" font-size="8.4" fill="#92400e">체결 즉시 Novation</text>

  <rect x="553" y="82" width="114" height="110" rx="8" fill="#dcfce7" stroke="#16a34a" stroke-width="1.3"/>
  <text x="610" y="102" text-anchor="middle" font-size="10.8" font-weight="800" fill="#166534">KSD (CSD)</text>
  <text x="610" y="120" text-anchor="middle" font-size="8.8" fill="#14532d">유일 전자등록기관</text>
  <text x="610" y="135" text-anchor="middle" font-size="8.8" fill="#14532d">전자증권법 2계층</text>
  <text x="610" y="150" text-anchor="middle" font-size="8.8" fill="#14532d">한은망 연동 DVP1/3</text>
  <text x="610" y="166" text-anchor="middle" font-size="8.6" font-weight="700" fill="#15803d">외화증권·대차·펀드넷</text>
  <text x="610" y="182" text-anchor="middle" font-size="8.4" fill="#166534">2028 하반기 T+1</text>

  <rect x="674" y="82" width="112" height="110" rx="8" fill="#fce7f3" stroke="#db2777" stroke-width="1.3"/>
  <text x="730" y="102" text-anchor="middle" font-size="10.8" font-weight="800" fill="#9d174d">KSFC (증금)</text>
  <text x="730" y="120" text-anchor="middle" font-size="8.8" fill="#831843">국내 유일 전담기관</text>
  <text x="730" y="135" text-anchor="middle" font-size="8.8" fill="#831843">예탁금 100% 별도예치</text>
  <text x="730" y="150" text-anchor="middle" font-size="8.8" fill="#831843">신용·개인 대주 풀</text>
  <text x="730" y="166" text-anchor="middle" font-size="8.6" font-weight="700" fill="#be185d">위기시 RP 유동성</text>
  <text x="730" y="182" text-anchor="middle" font-size="8.4" fill="#9d174d">우리사주·공모주</text>

  <rect x="432" y="202" width="354" height="62" rx="7" fill="#d1fae5" stroke="#34d399"/>
  <text x="446" y="220" font-size="9.8" font-weight="800" fill="#065f46">• 국내 증권사 대다수가 KRX 직접 결제회원 (GCM·SCM 중심)</text>
  <text x="446" y="237" font-size="9.6" fill="#064e3b">• 자본시장법 제74조 예탁금 전액 파산격리 + 예금자보호 1억 원(2025.9)</text>
  <text x="446" y="253" font-size="9.6" font-weight="700" fill="#047857">• 현행 T+2 → 2027.10 인프라·DTCC CTM 연계 → 2028 하반기 T+1 목표</text>
</svg>
""",

    "cmp_market_data": """
<svg viewBox="0 0 820 265" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="미국 공적 SIP vs 한국 코스콤 통합시세 및 정보이용사 비교">
  <rect x="4" y="4" width="812" height="257" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
  <text x="24" y="32" font-size="14" font-weight="800" fill="#0e1e38">시세(마켓데이터) 유통 체계 비교: 미국 법정 공적 SIP vs. 한국 코스콤 통합시세 · Non-Display</text>

  <!-- US -->
  <rect x="20" y="46" width="382" height="200" rx="11" fill="#f2f6fe" stroke="#93c5fd" stroke-width="1.4"/>
  <text x="34" y="68" font-size="12" font-weight="800" fill="#1e40af">미국 (US) · Reg NMS Rule 602/603 이원 구조</text>
  <rect x="34" y="80" width="354" height="58" rx="7" fill="#ffffff" stroke="#2459de"/>
  <text x="46" y="98" font-size="10.3" font-weight="800" fill="#1e3a8a">① 공적 단일 SIP (Tape A/B: SIAC · Tape C: Nasdaq)</text>
  <text x="46" y="114" font-size="9" fill="#334155">• 16+ 거래소 BBO 집계 → 법정 공식 NBBO(1단계) · 통합 체결 배포</text>
  <text x="46" y="129" font-size="9" fill="#2563eb">• MDI Rule: 민간 Competing Consolidator · 5단계 Depth · Round Lot 축소</text>

  <rect x="34" y="146" width="354" height="52" rx="7" fill="#ffffff" stroke="#6366f1"/>
  <text x="46" y="164" font-size="10.3" font-weight="800" fill="#4338ca">② 거래소 독자 Direct Feed (TotalView · Integrated Feed)</text>
  <text x="46" y="180" font-size="9" fill="#334155">• 유료 고가 L2/L3 전체 호가 깊이 + 코로케이션(Mahwah/Carteret)</text>
  <text x="46" y="193" font-size="8.8" font-weight="700" fill="#dc2626">• SIP vs Direct 지연차 → HFT Synthetic NBBO 지연차익거래 발생</text>

  <text x="34" y="218" font-size="9.2" font-weight="700" fill="#1e40af">수익 비중: 대형 거래소 주식부문 매출의 ~28~38% + 접속료 ~17~27%</text>
  <text x="34" y="234" font-size="9" fill="#475569">리테일 제공: 기본 1단계 NBBO 중심 (Level 2 전체 호가 유료)</text>

  <!-- KR -->
  <rect x="418" y="46" width="382" height="200" rx="11" fill="#edf9f6" stroke="#6ee7b7" stroke-width="1.4"/>
  <text x="432" y="68" font-size="12" font-weight="800" fill="#065f46">한국 (KR) · 공적 SIP 부재 → 거래소 규정 · 코스콤 통합시세</text>
  <rect x="432" y="80" width="354" height="58" rx="7" fill="#ffffff" stroke="#087b6b"/>
  <text x="444" y="98" font-size="10.3" font-weight="800" fill="#065f46">① KRX·NXT 원천 시세 &amp; 코스콤(Koscom) 통합시세</text>
  <text x="444" y="114" font-size="9" fill="#334155">• 법정 단일 NBBO 없음 → 코스콤 통합시세 또는 증권사 자체 Ticker Plant 조립</text>
  <text x="444" y="129" font-size="9" fill="#047857">• 기본 피드에 10단계 호가·예상체결·투자자/프로그램 수급까지 풍부 제공</text>

  <rect x="432" y="146" width="354" height="52" rx="7" fill="#fff7ed" stroke="#ea580c"/>
  <text x="444" y="164" font-size="10.3" font-weight="800" fill="#9a3412">② 정보사업자(Vendor) · 정보이용사 · Non-Display 계약</text>
  <text x="444" y="180" font-size="9" fill="#7c2d12">• Display(단말기 Pro/비전문가) vs Non-Display(SOR·알고·리스크·AI 별도 정액)</text>
  <text x="444" y="193" font-size="8.8" font-weight="700" fill="#c2410c">• 20분 지연시세 개인 참고 무료 / Open API 상업 재배포 엄격 금지</text>

  <text x="432" y="218" font-size="9.2" font-weight="700" fill="#065f46">정보사업: ETF 300조+ 밸류업 지수·Data Marketplace 고성장 축</text>
  <text x="432" y="234" font-size="9" fill="#475569">리테일 제공: 증권사 HTS/MTS에서 10단계 호가·수급 무료 조회 일반화</text>
</svg>
""",

    "cmp_stabilization": """
<svg viewBox="0 0 820 260" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="미국 MWCB/LULD vs 한국 ±30%/CB/사이드카/VI 가격안정화 비교">
  <rect x="4" y="4" width="812" height="252" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
  <text x="24" y="32" font-size="14" font-weight="800" fill="#0e1e38">가격안정화 장치 비교: 미국 동적 냉각(무제한 + LULD 5분 정지) vs. 한국 5중 안전망(±30% + VI 2분 단일가)</text>

  <!-- US -->
  <rect x="20" y="46" width="382" height="196" rx="11" fill="#f2f6fe" stroke="#93c5fd" stroke-width="1.4"/>
  <text x="34" y="68" font-size="12" font-weight="800" fill="#1e40af">미국 (US) — 가격발견 자유 + 전면 정지 냉각</text>
  <rect x="34" y="79" width="354" height="32" rx="6" fill="#ffffff" stroke="#93c5fd"/>
  <text x="46" y="99" font-size="9.8" font-weight="700" fill="#1e3a8a">일일 가격제한폭: 없음 (하루 ±100% 이상 급등락 가능)</text>

  <rect x="34" y="117" width="354" height="50" rx="6" fill="#ffffff" stroke="#2459de"/>
  <text x="46" y="135" font-size="9.8" font-weight="800" fill="#1e40af">MWCB (S&amp;P 500 전 시장 서킷브레이커)</text>
  <text x="46" y="150" font-size="9" fill="#334155">• -7% / -13%: 15분 정지 + 상장거래소 재개경매 (15:25 이후 미발동)</text>
  <text x="46" y="162" font-size="9" fill="#334155">• -20%: 시각 무관 당일 전면 종료</text>

  <rect x="34" y="173" width="354" height="58" rx="6" fill="#dbeafe" stroke="#3b82f6"/>
  <text x="46" y="191" font-size="9.8" font-weight="800" fill="#1e3a8a">LULD (개별 종목 동적 밴드 → 5분 전 시장 매매정지)</text>
  <text x="46" y="206" font-size="9" fill="#1e3a8a">• 직전 5분 평균 기준 동적 밴드 15초 지속 → 5분 Trading Pause (+5분 연장)</text>
  <text x="46" y="221" font-size="9" font-weight="700" fill="#dc2626">• 15:50~16:00 정지 시 재개 생략 → 16:00 종가경매 직행 (연장 없음)</text>

  <!-- KR -->
  <rect x="418" y="46" width="382" height="196" rx="11" fill="#edf9f6" stroke="#6ee7b7" stroke-width="1.4"/>
  <text x="432" y="68" font-size="12" font-weight="800" fill="#065f46">한국 (KR) — ±30% 고정 울타리 + 빈번한 2분 단일가</text>
  <rect x="432" y="79" width="354" height="32" rx="6" fill="#ffffff" stroke="#6ee7b7"/>
  <text x="444" y="99" font-size="9.8" font-weight="700" fill="#065f46">일일 가격제한폭: 전일 종가 대비 ±30% (신규 IPO 당일 60~400%)</text>

  <rect x="432" y="117" width="354" height="50" rx="6" fill="#ffffff" stroke="#087b6b"/>
  <text x="444" y="135" font-size="9.8" font-weight="800" fill="#065f46">서킷브레이커(CB · NXT 연동) &amp; 사이드카</text>
  <text x="444" y="150" font-size="9" fill="#334155">• CB -8% / -15%: 20분 정지 + 10분 단일가 (14:50 이후 미발동) | -20% 종료</text>
  <text x="444" y="162" font-size="9" fill="#334155">• 사이드카: 코스피200 선물 ±5% → 5분 프로그램매매 정지 (14:50까지)</text>

  <rect x="432" y="173" width="354" height="58" rx="6" fill="#d1fae5" stroke="#10b981"/>
  <text x="444" y="191" font-size="9.8" font-weight="800" fill="#065f46">VI (변동성완화장치 — 2분 단일가 + 임의종료 30초)</text>
  <text x="444" y="206" font-size="9" fill="#064e3b">• 동적(±3% / ±6%) + 정적(±10%) | KRX·NXT·애프터마켓 공통 적용</text>
  <text x="444" y="221" font-size="9" font-weight="700" fill="#047857">• 일방 시장 VI 중 SOR이 정상 시장 우회 | 15:18 이후 VI → 종가단일가 흡수</text>
</svg>
""",

    "cmp_closing_auction": """
<svg viewBox="0 0 820 275" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="미국 접속병행 Closing Cross/Auction vs 한국 접속중단 종가단일가 비교">
  <rect x="4" y="4" width="812" height="267" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
  <text x="24" y="32" font-size="14" font-weight="800" fill="#0e1e38">종가 경매(Closing Auction) 구조 대비: 미국 접속체결 병행 vs. 한국 접속체결 전면 중단</text>

  <!-- US -->
  <rect x="20" y="46" width="382" height="210" rx="11" fill="#f2f6fe" stroke="#93c5fd" stroke-width="1.4"/>
  <text x="34" y="68" font-size="12" font-weight="800" fill="#1e40af">미국 (US) · 15:50~16:00 접속체결 병행 + 다단계 락다운</text>

  <rect x="34" y="79" width="354" height="32" rx="6" fill="#2459de"/>
  <text x="211" y="99" text-anchor="middle" font-size="10" font-weight="800" fill="#fff">16:00:00 정각까지 전 거래소·ATS 연속매매 중단 없이 병행 (NOII 차익 유동성 유도)</text>

  <rect x="34" y="118" width="172" height="88" rx="7" fill="#ffffff" stroke="#3b82f6"/>
  <text x="120" y="136" text-anchor="middle" font-size="10.2" font-weight="800" fill="#1e40af">Nasdaq (100% 전자)</text>
  <text x="44" y="152" font-size="8.8" fill="#334155">• 15:50 NOII 송출·취소잠금</text>
  <text x="44" y="166" font-size="8.8" fill="#334155">• 15:55 MOC 차단·Late LOC 슬라이딩</text>
  <text x="44" y="180" font-size="8.8" fill="#334155">• 15:58 불균형 상쇄 CIO만</text>
  <text x="44" y="194" font-size="8.8" font-weight="700" fill="#dc2626">• 정각 16:00 체결 (연장 없음)</text>

  <rect x="214" y="118" width="174" height="88" rx="7" fill="#ffffff" stroke="#6366f1"/>
  <text x="301" y="136" text-anchor="middle" font-size="10.2" font-weight="800" fill="#4338ca">NYSE (DMM 하이브리드)</text>
  <text x="224" y="152" font-size="8.8" fill="#334155">• 15:50 MOC/LOC 차단·OIB</text>
  <text x="224" y="166" font-size="8.8" fill="#334155">• Closing D-Order(스텔스 재량)</text>
  <text x="224" y="180" font-size="8.8" fill="#334155">• 체결가대 1/N Parity 배분</text>
  <text x="224" y="194" font-size="8.8" font-weight="700" fill="#4f46e5">• DMM Manual Close 지연 가능</text>

  <rect x="34" y="213" width="354" height="34" rx="6" fill="#fff7eb" stroke="#f59e0b"/>
  <text x="46" y="229" font-size="8.8" font-weight="800" fill="#92400e">2026.12.23 개정: 15:50~16:00 LULD/Halt 시 재개 생략 → 16:00 종가경매</text>
  <text x="46" y="241" font-size="8.5" fill="#78350f">(Nasdaq LULD/Hybrid Closing Cross · NYSE 16:00 직행, 16:02 연장 없음)</text>

  <!-- KR -->
  <rect x="418" y="46" width="382" height="210" rx="11" fill="#edf9f6" stroke="#6ee7b7" stroke-width="1.4"/>
  <text x="432" y="68" font-size="12" font-weight="800" fill="#065f46">한국 (KR) · 15:20~15:30 접속체결 전면 중단 + 순수 단일가</text>

  <rect x="432" y="79" width="354" height="32" rx="6" fill="#087b6b"/>
  <text x="609" y="99" text-anchor="middle" font-size="10" font-weight="800" fill="#fff">15:20:00 정각 KRX 접속매매 &amp; NXT 메인마켓 전면 중단 → KRX 단독 집중</text>

  <rect x="432" y="118" width="354" height="88" rx="7" fill="#ffffff" stroke="#087b6b"/>
  <text x="446" y="136" font-size="10.2" font-weight="800" fill="#065f46">KRX 100% 전자 단일가 (DMM · D-Order · Parity 없음)</text>
  <text x="446" y="152" font-size="9" fill="#334155">• 15:20~15:30 신규·정정·취소 허용 + 실시간 예상체결가·잔량 투명 공표</text>
  <text x="446" y="167" font-size="9" fill="#334155">• 조건부지정가 미체결분 → 종가 단일가 시장가로 자동 전환 합산</text>
  <text x="446" y="182" font-size="9" fill="#334155">• 원칙: 가격→시간우선 (단, 상·하한가 동시호가는 위탁자→수량 정량배분)</text>
  <text x="446" y="197" font-size="9" font-weight="700" fill="#dc2626">• 허수호가 방어: 취소잠금 대신 마감 직전 괴리 시 임의종료(최대 +30초)</text>

  <rect x="432" y="213" width="354" height="34" rx="6" fill="#d1fae5" stroke="#10b981"/>
  <text x="444" y="229" font-size="8.8" font-weight="800" fill="#065f46">마감 후 연계: 15:30 공식 종가 확정 → 종가매매(~16:00) → 애프터마켓(~20:00)</text>
  <text x="444" y="241" font-size="8.5" fill="#064e3b">(15:18 이후 VI는 종가단일가 흡수 · 애프터마켓 체결가는 익일 기준가 미반영)</text>
</svg>
"""
}
