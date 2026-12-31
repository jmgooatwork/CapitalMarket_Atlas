# -*- coding: utf-8 -*-
"""
Publication-grade bespoke inline vector SVG diagrams for
『한국 자본시장 구조 (2026년 12월 31일 기준)』
Designed for crystal-clear rendering in BOTH interactive HTML (light/dark) and A4 PDF print.
"""

KR_DIAGRAMS = {
    "kr_legal_hierarchy": """
<svg viewBox="0 0 820 320" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="한국 자본시장 법규 4계층 위임 구조">
  <defs>
    <linearGradient id="kr-g1" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="#0f3d3e"/><stop offset="100%" stop-color="#087b6b"/></linearGradient>
    <linearGradient id="kr-g2" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="#174c8f"/><stop offset="100%" stop-color="#2459de"/></linearGradient>
    <marker id="kr-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#64748b"/>
    </marker>
  </defs>
  <rect x="4" y="4" width="812" height="312" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
  <text x="26" y="34" font-size="14" font-weight="800" fill="#0e1e38">한국 자본시장 4계층 수직 위임 법규 체계 (포괄주의 · 통합법)</text>
  <text x="794" y="34" text-anchor="end" font-size="11" font-weight="600" fill="#64748b">law.go.kr · rule.krx.co.kr</text>

  <!-- Tier 1 -->
  <rect x="26" y="50" width="160" height="50" rx="9" fill="url(#kr-g1)"/>
  <text x="106" y="72" text-anchor="middle" font-size="12" font-weight="800" fill="#ffffff">1계층 · 법률 (국회)</text>
  <text x="106" y="89" text-anchor="middle" font-size="10.5" fill="#d1fae5">Statutes</text>
  <rect x="200" y="50" width="594" height="50" rx="9" fill="#ffffff" stroke="#087b6b" stroke-width="1.2"/>
  <text x="216" y="71" font-size="12" font-weight="700" fill="#0e1e38">자본시장법 (단일 통합법) · 전자증권법 · 외부감사법 · 금융소비자보호법 · 증권거래세법 · 예금자보호법</text>
  <text x="216" y="89" font-size="10.5" fill="#475569">금융투자상품 포괄주의, 6대 업종 인가/등록, 발행·유통공시, ATS(제8조의2), 최선집행(제68조), 공매도·불공정거래 제재</text>

  <line x1="106" y1="100" x2="106" y2="114" stroke="#64748b" stroke-width="1.6" marker-end="url(#kr-arr)"/>

  <!-- Tier 2 -->
  <rect x="26" y="116" width="160" height="50" rx="9" fill="#0e6655"/>
  <text x="106" y="138" text-anchor="middle" font-size="12" font-weight="800" fill="#ffffff">2계층 · 시행령/규칙</text>
  <text x="106" y="155" text-anchor="middle" font-size="10.5" fill="#d1fae5">대통령령 · 총리령</text>
  <rect x="200" y="116" width="594" height="50" rx="9" fill="#ffffff" stroke="#94a3b8" stroke-width="1.1"/>
  <text x="216" y="137" font-size="12" font-weight="700" fill="#0e1e38">자본시장법 시행령 · 시행규칙 (국무회의 의결 / 금융위 소관)</text>
  <text x="216" y="155" font-size="10.5" fill="#475569">ATS 거래량 한도(제7조의3: 전체 15% · 종목별 30%), 공매도 상환(90일/12개월)·담보(105%), 부당이득 산정·거래제한 기준</text>

  <line x1="106" y1="166" x2="106" y2="180" stroke="#64748b" stroke-width="1.6" marker-end="url(#kr-arr)"/>

  <!-- Tier 3 -->
  <rect x="26" y="182" width="160" height="50" rx="9" fill="url(#kr-g2)"/>
  <text x="106" y="204" text-anchor="middle" font-size="12" font-weight="800" fill="#ffffff">3계층 · 금융위 고시</text>
  <text x="106" y="221" text-anchor="middle" font-size="10.5" fill="#dbeafe">행정규칙 · 가이드라인</text>
  <rect x="200" y="182" width="594" height="50" rx="9" fill="#ffffff" stroke="#2459de" stroke-width="1.2"/>
  <text x="216" y="203" font-size="12" font-weight="700" fill="#0e1e38">금융투자업규정 · 증권발행공시규정 · 최선집행 가이드라인 · 비조치의견서(No-Action)</text>
  <text x="216" y="221" font-size="10.5" fill="#475569">NCR 건전성, 영업행위 세칙, 2025.9→2026.8~9 NXT 30%룰 유예 비조치의견서, Taker/Maker 최선집행 3개월 점검 기준</text>

  <line x1="106" y1="232" x2="106" y2="246" stroke="#64748b" stroke-width="1.6" marker-end="url(#kr-arr)"/>

  <!-- Tier 4 -->
  <rect x="26" y="248" width="160" height="52" rx="9" fill="#334155"/>
  <text x="106" y="270" text-anchor="middle" font-size="12" font-weight="800" fill="#ffffff">4계층 · 자율규제 규정</text>
  <text x="106" y="287" text-anchor="middle" font-size="10.5" fill="#e2e8f0">업무규정 · 시행세칙</text>
  <rect x="200" y="248" width="594" height="52" rx="9" fill="#eff6ff" stroke="#93c5fd" stroke-width="1.2"/>
  <text x="216" y="269" font-size="12" font-weight="700" fill="#1e3a8a">KRX 업무·상장·청산결제·시장감시·정보이용규정(rule.krx.co.kr) / NXT·KSD·KOFIA 규정</text>
  <text x="216" y="288" font-size="10.5" fill="#334155">호가단위(7구간), 중간가·스톱지정가, KRX 애프터마켓(16~20시), VI(±3/6/10%), 임의종료, 결제이행재원, Non-Display 시세</text>
</svg>
""",

    "kr_market_ecosystem": """
<svg viewBox="0 0 820 390" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="한국 자본시장 전체 인프라 및 참여자 아키텍처">
  <defs>
    <marker id="eco-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#475569"/>
    </marker>
  </defs>
  <rect x="4" y="4" width="812" height="382" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
  <text x="24" y="32" font-size="14" font-weight="800" fill="#0e1e38">한국 자본시장 통합 인프라 및 참여자 생태계 (2026.12 기준)</text>

  <!-- Layer 1: Regulators -->
  <rect x="24" y="46" width="772" height="58" rx="10" fill="#eef2ff" stroke="#818cf8" stroke-width="1.2"/>
  <text x="38" y="66" font-size="11" font-weight="800" fill="#3730a3">감독 · 자율규제 계층 (증권·파생 통합 감독)</text>
  <rect x="38" y="73" width="210" height="24" rx="6" fill="#3730a3"/><text x="143" y="89" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">금융위원회 (FSC) · 증선위 (SFC)</text>
  <rect x="260" y="73" width="165" height="24" rx="6" fill="#4f46e5"/><text x="342" y="89" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">금융감독원 (FSS · DART)</text>
  <rect x="437" y="73" width="180" height="24" rx="6" fill="#0f766e"/><text x="527" y="89" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">KRX 시장감시위원회 (교차감시)</text>
  <rect x="629" y="73" width="155" height="24" rx="6" fill="#0d9488"/><text x="706" y="89" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">금융투자협회 (KOFIA)</text>

  <!-- Layer 2: Investors & Brokers -->
  <rect x="24" y="118" width="215" height="122" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2"/>
  <text x="38" y="139" font-size="11.5" font-weight="800" fill="#0e1e38">투자자 (100% Lit 경합)</text>
  <rect x="36" y="148" width="191" height="24" rx="5" fill="#ecfdf5" stroke="#6ee7b7"/><text x="131" y="164" text-anchor="middle" font-size="10.5" font-weight="700" fill="#065f46">개인 (코스피 ~50% · 코스닥 ~75%)</text>
  <rect x="36" y="178" width="191" height="24" rx="5" fill="#eff6ff" stroke="#93c5fd"/><text x="131" y="194" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1e40af">국내 기관 (연기금·운용·보험·금투)</text>
  <rect x="36" y="208" width="191" height="24" rx="5" fill="#f5f3ff" stroke="#c4b5fd"/><text x="131" y="224" text-anchor="middle" font-size="10.5" font-weight="700" fill="#5b21b6">외국인 (패시브·액티브·HFT · LEI)</text>

  <line x1="239" y1="179" x2="262" y2="179" stroke="#475569" stroke-width="1.8" marker-end="url(#eco-arr)"/>

  <!-- Brokers & SOR -->
  <rect x="266" y="118" width="205" height="122" rx="10" fill="#ffffff" stroke="#2459de" stroke-width="1.5"/>
  <text x="280" y="139" font-size="11.5" font-weight="800" fill="#1e3a8a">증권사 (회원 · K-SOR)</text>
  <text x="280" y="157" font-size="10.5" fill="#334155">• 자본시장법 제68조 최선집행</text>
  <text x="280" y="174" font-size="10.5" fill="#334155">• PFOF · 장외 내부화 금지</text>
  <text x="280" y="191" font-size="10.5" fill="#334155">• OMS / DMA / 사전리스크 검증</text>
  <text x="280" y="208" font-size="10.5" fill="#334155">• 대부분 KRX 직접 결제회원</text>
  <rect x="278" y="216" width="181" height="18" rx="4" fill="#dbeafe"/><text x="368" y="229" text-anchor="middle" font-size="9.5" font-weight="700" fill="#1d4ed8">코스콤(Koscom) 통합시세 · K-SOR</text>

  <line x1="471" y1="154" x2="500" y2="154" stroke="#475569" stroke-width="1.8" marker-end="url(#eco-arr)"/>
  <line x1="471" y1="208" x2="500" y2="208" stroke="#475569" stroke-width="1.8" marker-end="url(#eco-arr)"/>

  <!-- Trading Venues -->
  <rect x="504" y="118" width="292" height="60" rx="10" fill="#ecfdf5" stroke="#087b6b" stroke-width="1.5"/>
  <text x="518" y="138" font-size="12" font-weight="800" fill="#065f46">한국거래소 (KRX · 정규거래소)</text>
  <text x="518" y="155" font-size="10" fill="#064e3b">KOSPI · KOSDAQ · KONEX · 파생(주간+자체야간) · KTS</text>
  <text x="518" y="170" font-size="10" font-weight="700" fill="#047857">상장·공식 시/종가 독점 · 애프터마켓(16~20시) · NSDS</text>

  <rect x="504" y="186" width="292" height="54" rx="10" fill="#eff6ff" stroke="#2459de" stroke-width="1.5"/>
  <text x="518" y="205" font-size="12" font-weight="800" fill="#1e40af">넥스트레이드 (NXT · 대체거래소 ATS)</text>
  <text x="518" y="221" font-size="10" fill="#1e3a8a">프리(08:00~)·메인·종가·애프터(~20:00) · 100% Lit</text>
  <text x="518" y="234" font-size="9.5" font-weight="700" fill="#2563eb">Maker 0.00134% / Taker 0.00182% · 거래량 15%룰(비조치 연장)</text>

  <!-- Layer 3: Post-Trade & Data 4-Pillar -->
  <line x1="650" y1="240" x2="650" y2="262" stroke="#475569" stroke-width="1.8" marker-end="url(#eco-arr)"/>
  <rect x="24" y="266" width="772" height="106" rx="10" fill="#ffffff" stroke="#64748b" stroke-width="1.2"/>
  <text x="38" y="286" font-size="11.5" font-weight="800" fill="#0e1e38">핵심 자본시장 사후처리(Post-Trade) · 증권금융 · 시세 인프라 4대 축</text>

  <rect x="38" y="296" width="178" height="64" rx="8" fill="#fef3c7" stroke="#f59e0b"/>
  <text x="127" y="314" text-anchor="middle" font-size="11.5" font-weight="800" fill="#92400e">청산 (KRX CCP)</text>
  <text x="127" y="330" text-anchor="middle" font-size="9.8" fill="#78350f">KRX·NXT 통합 채무인수</text>
  <text x="127" y="344" text-anchor="middle" font-size="9.8" fill="#78350f">다자간 차감 · 공동기금 · IRS</text>

  <rect x="226" y="296" width="178" height="64" rx="8" fill="#dcfce7" stroke="#16a34a"/>
  <text x="315" y="314" text-anchor="middle" font-size="11.5" font-weight="800" fill="#166534">예탁·결제 (KSD)</text>
  <text x="315" y="330" text-anchor="middle" font-size="9.8" fill="#14532d">전자증권 · DVP(한은망 연동)</text>
  <text x="315" y="344" text-anchor="middle" font-size="9.8" fill="#14532d">T+2(2028 T+1) · 외화·대차</text>

  <rect x="414" y="296" width="182" height="64" rx="8" fill="#fce7f3" stroke="#db2777"/>
  <text x="505" y="314" text-anchor="middle" font-size="11.5" font-weight="800" fill="#9d174d">증권금융 (KSFC)</text>
  <text x="505" y="330" text-anchor="middle" font-size="9.8" fill="#831843">예탁금 100% 별도예치(제74조)</text>
  <text x="505" y="344" text-anchor="middle" font-size="9.8" fill="#831843">유통금융·대주·RP·우리사주</text>

  <rect x="606" y="296" width="178" height="64" rx="8" fill="#e0f2fe" stroke="#0284c7"/>
  <text x="695" y="314" text-anchor="middle" font-size="11.5" font-weight="800" fill="#075985">시세·IT (코스콤)</text>
  <text x="695" y="330" text-anchor="middle" font-size="9.8" fill="#0c4a6e">KRX 시세분배 · 통합시세</text>
  <text x="695" y="344" text-anchor="middle" font-size="9.8" fill="#0c4a6e">정보사업자·Non-Display 계약</text>
</svg>
""",

    "kr_market_data_flow": """
<svg viewBox="0 0 820 330" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="한국 자본시장 시세 분배 및 정보이용사 Non-Display 구조">
  <defs>
    <marker id="md-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0284c7"/>
    </marker>
  </defs>
  <rect x="4" y="4" width="812" height="322" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
  <text x="24" y="32" font-size="14" font-weight="800" fill="#0e1e38">한국 마켓데이터(시세) 생성 · 분배 · 정보이용사 라이선스 구조</text>

  <!-- Col 1: Origin -->
  <rect x="22" y="54" width="165" height="96" rx="10" fill="#ecfdf5" stroke="#087b6b" stroke-width="1.5"/>
  <text x="104" y="76" text-anchor="middle" font-size="12" font-weight="800" fill="#065f46">KRX (원천 생산)</text>
  <text x="104" y="95" text-anchor="middle" font-size="10" fill="#064e3b">EXTURE 3.0 시세</text>
  <text x="104" y="111" text-anchor="middle" font-size="10" fill="#064e3b">10단계 호가 · 체결 · VI</text>
  <text x="104" y="127" text-anchor="middle" font-size="10" fill="#064e3b">지수 · Data Marketplace</text>
  <text x="104" y="142" text-anchor="middle" font-size="9.5" font-weight="700" fill="#047857">KRX 정보이용규정</text>

  <rect x="22" y="166" width="165" height="82" rx="10" fill="#eff6ff" stroke="#2459de" stroke-width="1.5"/>
  <text x="104" y="188" text-anchor="middle" font-size="12" font-weight="800" fill="#1e40af">NXT (ATS 원천)</text>
  <text x="104" y="207" text-anchor="middle" font-size="10" fill="#1e3a8a">프리·메인·애프터</text>
  <text x="104" y="223" text-anchor="middle" font-size="10" fill="#1e3a8a">10단계 호가 · 체결 피드</text>
  <text x="104" y="239" text-anchor="middle" font-size="9.5" font-weight="700" fill="#2563eb">NXT 시세분배 규정</text>

  <rect x="22" y="260" width="165" height="48" rx="8" fill="#f1f5f9" stroke="#94a3b8"/>
  <text x="104" y="280" text-anchor="middle" font-size="10.5" font-weight="700" fill="#334155">금투협 (K-OTC · 채권)</text>
  <text x="104" y="296" text-anchor="middle" font-size="9.5" fill="#64748b">B-SMART · 최종호가수익률</text>

  <!-- Arrows to Koscom -->
  <line x1="187" y1="102" x2="225" y2="145" stroke="#0284c7" stroke-width="1.8" marker-end="url(#md-arr)"/>
  <line x1="187" y1="205" x2="225" y2="180" stroke="#0284c7" stroke-width="1.8" marker-end="url(#md-arr)"/>

  <!-- Col 2: Distributor -->
  <rect x="230" y="76" width="175" height="176" rx="10" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.6"/>
  <text x="317" y="100" text-anchor="middle" font-size="12.5" font-weight="800" fill="#075985">코스콤 (Koscom)</text>
  <text x="317" y="118" text-anchor="middle" font-size="10" font-weight="700" fill="#0369a1">KRX 시세분배·계약 대행</text>
  <line x1="246" y1="128" x2="389" y2="128" stroke="#7dd3fc"/>
  <text x="244" y="146" font-size="10" fill="#0c4a6e">• UDP 멀티캐스트 · 전용선</text>
  <text x="244" y="163" font-size="10" fill="#0c4a6e">• KRX+NXT 통합시세 조립</text>
  <text x="244" y="180" font-size="10" fill="#0c4a6e">• 정보사업자 분배계약</text>
  <text x="244" y="197" font-size="10" fill="#0c4a6e">• 정보이용사 라이선스</text>
  <text x="244" y="214" font-size="10" fill="#0c4a6e">• 월별 사용자 정산·감사</text>
  <rect x="242" y="224" width="150" height="20" rx="5" fill="#0284c7"/>
  <text x="317" y="238" text-anchor="middle" font-size="9.5" font-weight="700" fill="#fff">법정 공적 SIP 부재 → 민간통합</text>

  <!-- Arrows to Col 3 -->
  <line x1="405" y1="110" x2="444" y2="92" stroke="#0284c7" stroke-width="1.6" marker-end="url(#md-arr)"/>
  <line x1="405" y1="164" x2="444" y2="174" stroke="#0284c7" stroke-width="1.6" marker-end="url(#md-arr)"/>
  <line x1="405" y1="220" x2="444" y2="256" stroke="#0284c7" stroke-width="1.6" marker-end="url(#md-arr)"/>

  <!-- Col 3: Consumers & Licenses -->
  <rect x="448" y="54" width="348" height="74" rx="10" fill="#ffffff" stroke="#64748b" stroke-width="1.2"/>
  <text x="462" y="75" font-size="11.5" font-weight="800" fill="#0e1e38">① 정보사업자 (Vendor) · Display 재배포</text>
  <text x="462" y="93" font-size="10" fill="#334155">Bloomberg · LSEG · 연합인포맥스 · 에프앤가이드 · 포털(20분 지연)</text>
  <text x="462" y="111" font-size="9.8" font-weight="700" fill="#0284c7">과금: 기본 분배료 + 단말기/유저당 변동료 (전문가 Pro vs 일반 차등)</text>

  <rect x="448" y="138" width="348" height="74" rx="10" fill="#ffffff" stroke="#2459de" stroke-width="1.2"/>
  <text x="462" y="159" font-size="11.5" font-weight="800" fill="#1e3a8a">② 회원 증권사 (HTS/MTS + 자체 K-SOR/트레이딩)</text>
  <text x="462" y="177" font-size="10" fill="#334155">개인 고객 화면(무료 제공) + 자사 SOR·MM/LP·Prop(Non-Display 별도)</text>
  <text x="462" y="195" font-size="9.8" font-weight="700" fill="#1d4ed8">대형사는 KRX·NXT 직접 피드 수신해 자체 Ticker Plant 조립 병행</text>

  <rect x="448" y="222" width="348" height="86" rx="10" fill="#fff7ed" stroke="#ea580c" stroke-width="1.5"/>
  <text x="462" y="243" font-size="11.5" font-weight="800" fill="#9a3412">③ 정보이용사 · Non-Display (비표시 자동화 이용)</text>
  <text x="462" y="261" font-size="10" fill="#7c2d12">• 매매용(Trading): 알고리즘 · HFT · SOR · 자동주문 생성</text>
  <text x="462" y="277" font-size="10" fill="#7c2d12">• 비매매/파생(Non-Trading): 리스크·VaR·백테스팅·AI 학습·지수/프라이싱</text>
  <text x="462" y="295" font-size="9.8" font-weight="700" fill="#c2410c">과금: 단말기 수 무관 · 목적/시스템 단위 정액 라이선스 + 정기 감사(Audit)</text>
</svg>
""",

    "kr_post_trade_waterfall": """
<svg viewBox="0 0 820 350" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="KRX CCP 청산 결제이행재원 및 KSD DVP 최종결제 흐름">
  <defs>
    <marker id="pt-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#475569"/>
    </marker>
  </defs>
  <rect x="4" y="4" width="812" height="342" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
  <text x="24" y="32" font-size="14" font-weight="800" fill="#0e1e38">한국 Post-Trade 청산(KRX CCP) · 최종결제(KSD DVP) · 결제이행재원(Default Waterfall)</text>

  <!-- Left: Clearing & Settlement Flow -->
  <rect x="22" y="48" width="420" height="282" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2"/>
  <text x="36" y="70" font-size="12" font-weight="800" fill="#0e1e38">A. 복수시장 통합 청산 → DVP 최종결제 파이프라인</text>

  <rect x="38" y="84" width="180" height="40" rx="7" fill="#ecfdf5" stroke="#087b6b"/>
  <text x="128" y="102" text-anchor="middle" font-size="11" font-weight="800" fill="#065f46">KRX 매매 체결</text>
  <text x="128" y="117" text-anchor="middle" font-size="9.5" fill="#047857">주식 · 파생 · 국채(KTS)</text>

  <rect x="242" y="84" width="184" height="40" rx="7" fill="#eff6ff" stroke="#2459de"/>
  <text x="334" y="102" text-anchor="middle" font-size="11" font-weight="800" fill="#1e40af">NXT(ATS) 매매 체결</text>
  <text x="334" y="117" text-anchor="middle" font-size="9.5" fill="#2563eb">독자 CCP 없음 → 청산 위탁</text>

  <line x1="128" y1="124" x2="210" y2="146" stroke="#475569" stroke-width="1.6" marker-end="url(#pt-arr)"/>
  <line x1="334" y1="124" x2="254" y2="146" stroke="#475569" stroke-width="1.6" marker-end="url(#pt-arr)"/>

  <rect x="38" y="148" width="388" height="62" rx="8" fill="#fef3c7" stroke="#d97706" stroke-width="1.5"/>
  <text x="232" y="168" text-anchor="middle" font-size="12" font-weight="800" fill="#92400e">한국거래소 중앙청산소 (KRX CCP)</text>
  <text x="232" y="186" text-anchor="middle" font-size="10" fill="#78350f">① 체결 즉시 채무인수(Novation) → 거래상대방 리스크 흡수</text>
  <text x="232" y="201" text-anchor="middle" font-size="10" fill="#78350f">② KRX + NXT 체결분 통합 다자간 차감(Multilateral Netting)</text>

  <line x1="232" y1="210" x2="232" y2="230" stroke="#475569" stroke-width="1.6" marker-end="url(#pt-arr)"/>

  <rect x="38" y="232" width="188" height="82" rx="8" fill="#dcfce7" stroke="#16a34a" stroke-width="1.5"/>
  <text x="132" y="252" text-anchor="middle" font-size="11.5" font-weight="800" fill="#166534">한국예탁결제원 (KSD)</text>
  <text x="132" y="270" text-anchor="middle" font-size="9.8" fill="#14532d">전자등록계좌부 증권 대체</text>
  <text x="132" y="286" text-anchor="middle" font-size="9.8" fill="#14532d">장내 DVP3 / 기관·장외 DVP1</text>
  <text x="132" y="303" text-anchor="middle" font-size="9.5" font-weight="700" fill="#15803d">현행 T+2 → 2028 하반기 T+1</text>

  <rect x="238" y="232" width="188" height="82" rx="8" fill="#f1f5f9" stroke="#475569" stroke-width="1.4"/>
  <text x="332" y="252" text-anchor="middle" font-size="11.5" font-weight="800" fill="#0f172a">한국은행 (BOK-Wire+)</text>
  <text x="332" y="270" text-anchor="middle" font-size="9.8" fill="#334155">한은금융망 중앙은행 화폐</text>
  <text x="332" y="286" text-anchor="middle" font-size="9.8" fill="#334155">자금 결제 최종 완결</text>
  <text x="332" y="303" text-anchor="middle" font-size="9.5" font-weight="700" fill="#0284c7">증권↔대금 동시결제(DVP)</text>
  <line x1="226" y1="273" x2="238" y2="273" stroke="#0284c7" stroke-width="2"/>

  <!-- Right: Default Waterfall -->
  <rect x="456" y="48" width="340" height="282" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2"/>
  <text x="470" y="70" font-size="12" font-weight="800" fill="#0e1e38">B. KRX CCP 결제이행재원 (Default Waterfall)</text>

  <rect x="472" y="84" width="308" height="40" rx="7" fill="#fee2e2" stroke="#ef4444"/>
  <text x="484" y="101" font-size="11" font-weight="800" fill="#991b1b">1단계 · 불이행 회원 증거금 및 담보</text>
  <text x="484" y="116" font-size="9.8" fill="#7f1d1d">회원증거금 · 위탁증거금 · 미지급 결제대금 최우선 충당</text>

  <rect x="472" y="132" width="308" height="40" rx="7" fill="#ffedd5" stroke="#f97316"/>
  <text x="484" y="149" font-size="11" font-weight="800" fill="#9a3412">2단계 · 불이행 회원 공동기금 적립분</text>
  <text x="484" y="164" font-size="9.8" fill="#7c2d12">불이행 회원이 미리 납부한 손해배상공동기금 지분 소진</text>

  <rect x="472" y="180" width="308" height="42" rx="7" fill="#fef9c3" stroke="#eab308"/>
  <text x="484" y="198" font-size="11" font-weight="800" fill="#854d0e">3단계 · KRX 자체 결제적립금 (Skin-in-the-Game)</text>
  <text x="484" y="213" font-size="9.8" fill="#713f12">정상 회원 기금 투입 전 거래소 자체 이익잉여금 우선 부담</text>

  <rect x="472" y="230" width="308" height="42" rx="7" fill="#dbeafe" stroke="#3b82f6"/>
  <text x="484" y="248" font-size="11" font-weight="800" fill="#1e40af">4단계 · 정상 회원 손해배상공동기금</text>
  <text x="484" y="263" font-size="9.8" fill="#1e3a8a">KRX + NXT 통합 리스크 반영 공동기금 비례 충당</text>

  <rect x="472" y="280" width="308" height="40" rx="7" fill="#ede9fe" stroke="#8b5cf6"/>
  <text x="484" y="297" font-size="11" font-weight="800" fill="#5b21b6">5단계 · 추가분담금 &amp; 유동성공급라인</text>
  <text x="484" y="312" font-size="9.8" fill="#4c1d95">회원 추가분담 · 은행/증권금융 신용공여로 당일 결제 보증</text>
</svg>
""",

    "kr_ksfc_architecture": """
<svg viewBox="0 0 820 275" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="한국증권금융 투자자예탁금 별도예치 격리 및 5대 기능">
  <defs>
    <marker id="ks-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#be185d"/>
    </marker>
  </defs>
  <rect x="4" y="4" width="812" height="267" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
  <text x="24" y="32" font-size="14" font-weight="800" fill="#0e1e38">한국증권금융(KSFC) 투자자예탁금 별도예치(자본시장법 제74조) 및 자본시장 안전판 구조</text>

  <!-- Left: Investor -> Broker -> KSFC isolation -->
  <rect x="24" y="54" width="135" height="72" rx="9" fill="#ecfdf5" stroke="#087b6b" stroke-width="1.4"/>
  <text x="91" y="79" text-anchor="middle" font-size="12" font-weight="800" fill="#065f46">투자자</text>
  <text x="91" y="97" text-anchor="middle" font-size="10" fill="#047857">주식 매수 대기</text>
  <text x="91" y="112" text-anchor="middle" font-size="10" fill="#047857">현금 예탁금 입금</text>

  <line x1="159" y1="90" x2="196" y2="90" stroke="#be185d" stroke-width="1.8" marker-end="url(#ks-arr)"/>

  <rect x="200" y="54" width="160" height="72" rx="9" fill="#ffffff" stroke="#64748b" stroke-width="1.3"/>
  <text x="280" y="77" text-anchor="middle" font-size="11.5" font-weight="800" fill="#0e1e38">증권사 (수탁)</text>
  <text x="280" y="95" text-anchor="middle" font-size="9.8" fill="#475569">고유재산과 엄격 분리</text>
  <text x="280" y="111" text-anchor="middle" font-size="9.8" font-weight="700" fill="#be185d">전액(100%) 의무 예치</text>

  <line x1="360" y1="90" x2="404" y2="90" stroke="#be185d" stroke-width="2" marker-end="url(#ks-arr)"/>

  <rect x="408" y="48" width="388" height="84" rx="10" fill="#fdf2f8" stroke="#db2777" stroke-width="1.8"/>
  <text x="424" y="70" font-size="12.5" font-weight="800" fill="#9d174d">한국증권금융 (KSFC · 국내 유일 증권금융 전담기관)</text>
  <text x="424" y="90" font-size="10.2" fill="#831843">• 상계·압류 금지 / 증권사 파산 시 파산재단 제외 → 투자자 직접 반환</text>
  <text x="424" y="106" font-size="10.2" fill="#831843">• 국공채·RP·유통금융 등 초우량 안전운용 → 수익을 증권사 경유 예탁금 이용료 지급</text>
  <text x="424" y="122" font-size="9.8" font-weight="700" fill="#be185d">• 2중 보호: 1차 100% 별도예치(금액 무제한) + 2차 예금자보호법 1억 원(2025.9 상향)</text>

  <!-- Direct refund dashed arrow -->
  <path d="M 480 132 L 480 154 L 91 154 L 91 128" fill="none" stroke="#be185d" stroke-width="1.5" stroke-dasharray="5,3" marker-end="url(#ks-arr)"/>
  <rect x="195" y="143" width="210" height="20" rx="5" fill="#fce7f3"/>
  <text x="300" y="157" text-anchor="middle" font-size="10" font-weight="700" fill="#9d174d">증권사 파산 시 KSFC → 투자자 직접 지급</text>

  <!-- Bottom 4 functions -->
  <rect x="24" y="180" width="184" height="74" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="116" y="200" text-anchor="middle" font-size="11" font-weight="800" fill="#0e1e38">유통금융 (신용·대주)</text>
  <text x="116" y="218" text-anchor="middle" font-size="9.8" fill="#475569">증권사 신용융자 재원 공급</text>
  <text x="116" y="233" text-anchor="middle" font-size="9.8" fill="#475569">개인 공매도 통합 대주 풀</text>
  <text x="116" y="246" text-anchor="middle" font-size="9.2" font-weight="700" fill="#087b6b">(담보 105% · 90일/12개월)</text>

  <rect x="218" y="180" width="186" height="74" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="311" y="200" text-anchor="middle" font-size="11" font-weight="800" fill="#0e1e38">유동성 공급 (RP·콜)</text>
  <text x="311" y="218" text-anchor="middle" font-size="9.8" fill="#475569">증권사 단기자금·증권담보</text>
  <text x="311" y="233" text-anchor="middle" font-size="9.8" fill="#475569">자금경색 시 조 단위 RP 지원</text>
  <text x="311" y="246" text-anchor="middle" font-size="9.2" font-weight="700" fill="#2459de">(증권업계의 중앙은행)</text>

  <rect x="414" y="180" width="186" height="74" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="507" y="200" text-anchor="middle" font-size="11" font-weight="800" fill="#0e1e38">우리사주 (ESOP)</text>
  <text x="507" y="218" text-anchor="middle" font-size="9.8" fill="#475569">국내 유일 전담 수탁기관</text>
  <text x="507" y="233" text-anchor="middle" font-size="9.8" fill="#475569">취득자금·담보대출 지원</text>
  <text x="507" y="246" text-anchor="middle" font-size="9.2" font-weight="700" fill="#7c3aed">(근로자 재산형성 인프라)</text>

  <rect x="610" y="180" width="186" height="74" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="703" y="200" text-anchor="middle" font-size="11" font-weight="800" fill="#0e1e38">공모주 · 대차 · 신탁</text>
  <text x="703" y="218" text-anchor="middle" font-size="9.8" fill="#475569">IPO 청약증거금 집중 예치</text>
  <text x="703" y="233" text-anchor="middle" font-size="9.8" fill="#475569">기관 증권대차중개</text>
  <text x="703" y="246" text-anchor="middle" font-size="9.2" font-weight="700" fill="#b45309">(집합투자재산 수탁)</text>
</svg>
""",

    "kr_ksor_routing": """
<svg viewBox="0 0 820 300" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="한국 복수시장 통합시세 및 K-SOR 최선집행 라우팅 흐름">
  <defs>
    <marker id="sor-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/>
    </marker>
  </defs>
  <rect x="4" y="4" width="812" height="292" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
  <text x="24" y="32" font-size="14" font-weight="800" fill="#0e1e38">자본시장법 제68조 최선집행의무 기반 K-SOR 주문 라우팅 의사결정 흐름</text>

  <!-- Step 1 -->
  <rect x="22" y="106" width="126" height="80" rx="10" fill="#0e1e38"/>
  <text x="85" y="134" text-anchor="middle" font-size="11.5" font-weight="800" fill="#fff">고객 주문 유입</text>
  <text x="85" y="153" text-anchor="middle" font-size="9.8" fill="#cbd5e1">MTS / HTS / DMA</text>
  <text x="85" y="170" text-anchor="middle" font-size="9.5" fill="#93c5fd">통합호가창 참조</text>

  <line x1="148" y1="146" x2="178" y2="146" stroke="#334155" stroke-width="1.7" marker-end="url(#sor-arr)"/>

  <!-- Step 2: Check Investor Instruction -->
  <rect x="182" y="52" width="166" height="58" rx="9" fill="#fef3c7" stroke="#d97706" stroke-width="1.4"/>
  <text x="265" y="73" text-anchor="middle" font-size="11" font-weight="800" fill="#92400e">① 투자자 별도 지시?</text>
  <text x="265" y="90" text-anchor="middle" font-size="9.6" fill="#78350f">KRX 지정 / NXT 지정 시</text>
  <text x="265" y="103" text-anchor="middle" font-size="9.6" font-weight="700" fill="#b45309">→ 지시 시장 최우선 직행</text>

  <rect x="182" y="122" width="166" height="154" rx="9" fill="#ffffff" stroke="#2459de" stroke-width="1.5"/>
  <text x="265" y="143" text-anchor="middle" font-size="11.5" font-weight="800" fill="#1e3a8a">② K-SOR 자동 판단</text>
  <text x="265" y="160" text-anchor="middle" font-size="9.5" fill="#475569">KRX·NXT 10단계 통합호가</text>
  <text x="265" y="174" text-anchor="middle" font-size="9.5" fill="#475569">+ 거래시간/VI 상태 실시간 확인</text>
  <line x1="194" y1="184" x2="336" y2="184" stroke="#cbd5e1"/>
  <text x="194" y="201" font-size="9.8" font-weight="700" fill="#065f46">• 시가/종가 단일가 중</text>
  <text x="202" y="215" font-size="9.4" fill="#475569">→ KRX 단독 전송</text>
  <text x="194" y="233" font-size="9.8" font-weight="700" fill="#9a3412">• 일방 시장 VI 발동 시</text>
  <text x="202" y="247" font-size="9.4" fill="#475569">→ 정상 접속시장 자동 우회</text>
  <text x="194" y="264" font-size="9.5" fill="#2563eb">• 양 시장 VI → 빠른 해제 우선</text>

  <line x1="348" y1="158" x2="386" y2="112" stroke="#334155" stroke-width="1.6" marker-end="url(#sor-arr)"/>
  <line x1="348" y1="210" x2="386" y2="222" stroke="#334155" stroke-width="1.6" marker-end="url(#sor-arr)"/>

  <!-- Step 3: Taker vs Maker -->
  <rect x="390" y="54" width="212" height="106" rx="9" fill="#eff6ff" stroke="#2459de" stroke-width="1.4"/>
  <text x="496" y="75" text-anchor="middle" font-size="11.5" font-weight="800" fill="#1e40af">Taker 주문 (즉시 체결)</text>
  <text x="404" y="94" font-size="9.8" font-weight="700" fill="#1e3a8a">• 기준: 총비용(매수) / 총대가(매도)</text>
  <text x="404" y="110" font-size="9.6" fill="#334155">  (가격×수량 ± 수수료·제비용)</text>
  <text x="404" y="127" font-size="9.8" fill="#1e3a8a">• 최유리 가격 시장 우선 소진</text>
  <text x="404" y="144" font-size="9.8" font-weight="700" fill="#2563eb">• 잔량 부족 시 KRX·NXT 분할(Split)</text>

  <rect x="390" y="172" width="212" height="104" rx="9" fill="#ecfdf5" stroke="#087b6b" stroke-width="1.4"/>
  <text x="496" y="193" text-anchor="middle" font-size="11.5" font-weight="800" fill="#065f46">Maker 주문 (호가창 대기)</text>
  <text x="404" y="212" font-size="9.8" font-weight="700" fill="#064e3b">• 기준: 매매체결 가능성 최우선</text>
  <text x="404" y="229" font-size="9.6" fill="#334155">  호가 잔량 · 유동성 깊이 · 거래비중</text>
  <text x="404" y="246" font-size="9.8" fill="#064e3b">• 중간가 호가 시 0.5틱 개선 평가</text>
  <text x="404" y="263" font-size="9.6" font-weight="700" fill="#047857">• 3개월마다 기준 적정성 정기점검</text>

  <!-- Step 4: Venues -->
  <line x1="602" y1="106" x2="640" y2="106" stroke="#334155" stroke-width="1.6" marker-end="url(#sor-arr)"/>
  <line x1="602" y1="224" x2="640" y2="224" stroke="#334155" stroke-width="1.6" marker-end="url(#sor-arr)"/>
  <line x1="602" y1="130" x2="640" y2="195" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4,3" marker-end="url(#sor-arr)"/>
  <line x1="602" y1="198" x2="640" y2="132" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4,3" marker-end="url(#sor-arr)"/>

  <rect x="644" y="64" width="152" height="90" rx="10" fill="#087b6b"/>
  <text x="720" y="92" text-anchor="middle" font-size="13" font-weight="800" fill="#fff">KRX</text>
  <text x="720" y="112" text-anchor="middle" font-size="10" fill="#d1fae5">정규장 · 시/종가 단일가</text>
  <text x="720" y="128" text-anchor="middle" font-size="10" fill="#d1fae5">애프터마켓 (16~20시)</text>
  <text x="720" y="144" text-anchor="middle" font-size="9.5" font-weight="700" fill="#fef08a">전 종목 · 최대 유동성</text>

  <rect x="644" y="176" width="152" height="90" rx="10" fill="#2459de"/>
  <text x="720" y="204" text-anchor="middle" font-size="13" font-weight="800" fill="#fff">NXT (ATS)</text>
  <text x="720" y="224" text-anchor="middle" font-size="10" fill="#dbeafe">프리(08:00)·메인·애프터</text>
  <text x="720" y="240" text-anchor="middle" font-size="10" fill="#dbeafe">600~700여 주요 종목</text>
  <text x="720" y="256" text-anchor="middle" font-size="9.5" font-weight="700" fill="#fef08a">수수료 20~40% 절감</text>
</svg>
""",

    "kr_trading_hours_timeline": """
<svg viewBox="0 0 820 270" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="2026년 12월 한국 주식 12시간 복수시장 및 파생 야간시장 타임라인">
  <rect x="4" y="4" width="812" height="262" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
  <text x="24" y="32" font-size="14" font-weight="800" fill="#0e1e38">2026년 12월 현행 한국 자본시장 거래시간 타임라인 (KST · 12시간 주식 + 19시간 파생)</text>

  <!-- Time axis labels (08:00 to 20:00 -> x=110 to x=770, 55px per hour) -->
  <line x1="110" y1="54" x2="770" y2="54" stroke="#94a3b8" stroke-width="1.2"/>
  <text x="110" y="49" text-anchor="middle" font-size="10" font-weight="700" fill="#334155">08:00</text>
  <text x="165" y="49" text-anchor="middle" font-size="10" font-weight="700" fill="#334155">09:00</text>
  <text x="275" y="49" text-anchor="middle" font-size="10" fill="#64748b">11:00</text>
  <text x="385" y="49" text-anchor="middle" font-size="10" fill="#64748b">13:00</text>
  <text x="495" y="49" text-anchor="middle" font-size="10" font-weight="700" fill="#334155">15:00</text>
  <text x="522" y="49" text-anchor="middle" font-size="9.5" font-weight="700" fill="#dc2626">15:30</text>
  <text x="550" y="49" text-anchor="middle" font-size="10" font-weight="700" fill="#087b6b">16:00</text>
  <text x="660" y="49" text-anchor="middle" font-size="10" fill="#64748b">18:00</text>
  <text x="770" y="49" text-anchor="middle" font-size="10" font-weight="700" fill="#334155">20:00</text>

  <!-- Row 1: KRX Equities -->
  <text x="22" y="88" font-size="11.5" font-weight="800" fill="#065f46">KRX 주식</text>
  <text x="22" y="102" font-size="9.5" fill="#64748b">정규+애프터</text>
  <!-- 08:30-09:00 시가단일가 (x=137.5 to 165) -->
  <rect x="137" y="68" width="28" height="38" rx="4" fill="#f59e0b"/>
  <text x="151" y="90" text-anchor="middle" font-size="8.5" font-weight="800" fill="#fff">시가</text>
  <!-- 09:00-15:20 정규접속 (x=165 to 513) -->
  <rect x="166" y="68" width="347" height="38" rx="5" fill="#087b6b"/>
  <text x="339" y="86" text-anchor="middle" font-size="11" font-weight="800" fill="#fff">정규 접속매매 (09:00 ~ 15:20)</text>
  <text x="339" y="100" text-anchor="middle" font-size="9.2" fill="#d1fae5">±30% · 동적/정적 VI · CB(14:50까지)</text>
  <!-- 15:20-15:30 종가단일가 (x=513 to 523) -->
  <rect x="514" y="68" width="14" height="38" rx="3" fill="#dc2626"/>
  <text x="521" y="90" text-anchor="middle" font-size="7.5" font-weight="800" fill="#fff">종</text>
  <!-- 15:40-16:00 장후종가 (x=532 to 550) -->
  <rect x="532" y="68" width="18" height="38" rx="3" fill="#64748b"/>
  <!-- 16:00-20:00 KRX 애프터마켓 (x=550 to 770) -->
  <rect x="551" y="68" width="219" height="38" rx="5" fill="#0d9488"/>
  <text x="660" y="85" text-anchor="middle" font-size="10.8" font-weight="800" fill="#fff">KRX 애프터마켓 (16:00~20:00)</text>
  <text x="660" y="99" text-anchor="middle" font-size="9" fill="#ccfbf1">2026.9.14 신설 · ±30% · VI · 일반주 2,800종목</text>

  <!-- Row 2: NXT ATS -->
  <text x="22" y="148" font-size="11.5" font-weight="800" fill="#1e40af">NXT (ATS)</text>
  <text x="22" y="162" font-size="9.5" fill="#64748b">12시간 체제</text>
  <!-- 08:00-08:50 프리마켓 (x=110 to 156) -->
  <rect x="110" y="128" width="46" height="38" rx="5" fill="#3b82f6"/>
  <text x="133" y="146" text-anchor="middle" font-size="9.5" font-weight="800" fill="#fff">프리</text>
  <text x="133" y="159" text-anchor="middle" font-size="8" fill="#dbeafe">08~08:50</text>
  <!-- 08:50-09:00 중단 -->
  <rect x="157" y="128" width="9" height="38" rx="2" fill="#e2e8f0" stroke="#cbd5e1"/>
  <!-- 09:00:30-15:20 메인마켓 -->
  <rect x="167" y="128" width="346" height="38" rx="5" fill="#2459de"/>
  <text x="340" y="146" text-anchor="middle" font-size="11" font-weight="800" fill="#fff">NXT 메인마켓 (09:00:30 ~ 15:20)</text>
  <text x="340" y="160" text-anchor="middle" font-size="9.2" fill="#dbeafe">KRX와 동시 Lit 경쟁 · Maker 0.00134% / Taker 0.00182%</text>
  <!-- 15:20-15:30 중단 -->
  <rect x="514" y="128" width="14" height="38" rx="2" fill="#e2e8f0" stroke="#cbd5e1"/>
  <!-- 15:30-15:40 종가매매 표시 + 15:40-20:00 애프터 -->
  <rect x="529" y="128" width="241" height="38" rx="5" fill="#1d4ed8"/>
  <text x="649" y="146" text-anchor="middle" font-size="10.8" font-weight="800" fill="#fff">NXT 종가(15:30~16:00) · 애프터(15:40~20:00)</text>
  <text x="649" y="160" text-anchor="middle" font-size="9" fill="#dbeafe">600~700여 주요 종목 · ±30% · 정적/동적 VI</text>

  <!-- Row 3: KRX Derivatives -->
  <text x="22" y="206" font-size="11.5" font-weight="800" fill="#5b21b6">KRX 파생</text>
  <text x="22" y="220" font-size="9.5" fill="#64748b">주간+자체야간</text>
  <!-- 08:45-15:45 주간 -->
  <rect x="151" y="186" width="385" height="34" rx="5" fill="#7c3aed"/>
  <text x="343" y="207" text-anchor="middle" font-size="10.5" font-weight="800" fill="#fff">파생 정규장 (08:45 ~ 15:45) · KOSPI200 / 국채 / USD</text>
  <!-- 18:00-익일 06:00 자체 야간 -->
  <rect x="660" y="186" width="136" height="34" rx="5" fill="#4c1d95"/>
  <text x="728" y="201" text-anchor="middle" font-size="9.8" font-weight="800" fill="#fff">자체 야간 (18:00~06:00→)</text>
  <text x="728" y="214" text-anchor="middle" font-size="8.5" fill="#ddd6fe">2025.6.9 개장 · 10개 상품</text>

  <!-- Legend footer -->
  <text x="24" y="250" font-size="10" font-weight="700" fill="#475569">※ 회색 공백(08:50~09:00:30, 15:20~15:30): KRX 시가·종가 단일가 경매 집중 보호를 위해 NXT 매매 전면 중단 | 애프터마켓 체결가는 익일 기준가 미반영</text>
</svg>
""",

    "kr_auction_random_end": """
<svg viewBox="0 0 820 250" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="KRX 종가 단일가 경매, 임의종료 및 애프터마켓 전환 타임라인">
  <rect x="4" y="4" width="812" height="242" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
  <text x="24" y="32" font-size="14" font-weight="800" fill="#0e1e38">KRX 장 마감(14:50 ~ 20:00) 가격안정화 · 종가 단일가 · 임의종료 · 애프터마켓 연계</text>

  <!-- Main horizontal axis -->
  <line x1="36" y1="114" x2="786" y2="114" stroke="#334155" stroke-width="2.5"/>

  <!-- Node 1: 14:50 -->
  <circle cx="80" cy="114" r="7" fill="#dc2626"/>
  <text x="80" y="96" text-anchor="middle" font-size="11.5" font-weight="800" fill="#991b1b">14:50</text>
  <rect x="24" y="130" width="128" height="62" rx="7" fill="#fee2e2" stroke="#fca5a5"/>
  <text x="88" y="148" text-anchor="middle" font-size="10" font-weight="800" fill="#991b1b">CB 1·2단계 &amp;</text>
  <text x="88" y="162" text-anchor="middle" font-size="10" font-weight="800" fill="#991b1b">사이드카 컷오프</text>
  <text x="88" y="180" text-anchor="middle" font-size="9" fill="#7f1d1d">종가단일가 확보(CB3만 유지)</text>

  <!-- Node 2: 15:18 -->
  <circle cx="220" cy="114" r="7" fill="#d97706"/>
  <text x="220" y="96" text-anchor="middle" font-size="11.5" font-weight="800" fill="#92400e">15:18 ~ 15:20</text>
  <rect x="162" y="130" width="128" height="62" rx="7" fill="#fef3c7" stroke="#fcd34d"/>
  <text x="226" y="148" text-anchor="middle" font-size="10" font-weight="800" fill="#92400e">마감 직전 VI</text>
  <text x="226" y="163" text-anchor="middle" font-size="9.5" fill="#78350f">2분 종료가 15:20 초과 시</text>
  <text x="226" y="179" text-anchor="middle" font-size="9.5" font-weight="700" fill="#b45309">종가단일가로 자동 흡수</text>

  <!-- Node 3: 15:20 ~ 15:30 -->
  <rect x="304" y="98" width="160" height="32" rx="8" fill="#087b6b"/>
  <text x="384" y="118" text-anchor="middle" font-size="11" font-weight="800" fill="#fff">종가 단일가 (15:20~15:30)</text>
  <rect x="302" y="138" width="166" height="82" rx="8" fill="#ecfdf5" stroke="#087b6b"/>
  <text x="385" y="156" text-anchor="middle" font-size="10" font-weight="800" fill="#065f46">접속체결·NXT 전면 중단</text>
  <text x="385" y="172" text-anchor="middle" font-size="9.3" fill="#064e3b">• 예상체결가 실시간 공표</text>
  <text x="385" y="187" text-anchor="middle" font-size="9.3" fill="#064e3b">• 조건부지정가→시장가 전환</text>
  <text x="385" y="203" text-anchor="middle" font-size="9.3" font-weight="700" fill="#dc2626">• 괴리 급변 시 임의종료(+30초)</text>

  <!-- Node 4: 15:30 Official Close -->
  <circle cx="496" cy="114" r="8" fill="#0e1e38" stroke="#fbbf24" stroke-width="2.5"/>
  <text x="496" y="88" text-anchor="middle" font-size="11.5" font-weight="800" fill="#0e1e38">15:30 확정</text>
  <text x="496" y="72" text-anchor="middle" font-size="9.5" font-weight="700" fill="#087b6b">공식 종가 · 익일 기준가</text>

  <!-- Node 5: 15:30~16:00 -->
  <rect x="520" y="98" width="106" height="32" rx="7" fill="#64748b"/>
  <text x="573" y="118" text-anchor="middle" font-size="10" font-weight="800" fill="#fff">종가매매 (~16:00)</text>
  <rect x="518" y="138" width="110" height="62" rx="7" fill="#f1f5f9" stroke="#94a3b8"/>
  <text x="573" y="156" text-anchor="middle" font-size="9.5" font-weight="700" fill="#334155">NXT 15:30~16:00</text>
  <text x="573" y="172" text-anchor="middle" font-size="9.5" font-weight="700" fill="#334155">KRX 15:40~16:00</text>
  <text x="573" y="189" text-anchor="middle" font-size="8.8" fill="#64748b">확정 종가로 체결</text>

  <!-- Node 6: 16:00~20:00 -->
  <rect x="640" y="98" width="152" height="32" rx="7" fill="#2459de"/>
  <text x="716" y="118" text-anchor="middle" font-size="10.2" font-weight="800" fill="#fff">애프터마켓 (16~20시)</text>
  <rect x="640" y="138" width="152" height="82" rx="8" fill="#eff6ff" stroke="#2459de"/>
  <text x="716" y="156" text-anchor="middle" font-size="9.8" font-weight="800" fill="#1e40af">KRX · NXT 동시 접속매매</text>
  <text x="716" y="172" text-anchor="middle" font-size="9.2" fill="#1e3a8a">• 정규장 미체결 주문 소멸</text>
  <text x="716" y="187" text-anchor="middle" font-size="9.2" fill="#1e3a8a">• 전일종가 ±30% · VI 적용</text>
  <text x="716" y="203" text-anchor="middle" font-size="9.2" font-weight="700" fill="#dc2626">• 체결가 익일 기준가 미반영</text>
</svg>
"""
}
