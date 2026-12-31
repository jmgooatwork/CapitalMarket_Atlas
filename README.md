# 한·미 자본시장 구조 · Market Atlas (CapitalMarket_Atlas)

미국 자본시장 구조(2026.12.23 기준)와 **한국 자본시장 구조(2026.12.31 기준)**, 그리고 양국의 법규·거래소/ATS·시세/정보이용사·청산/예탁/증권금융·Order Flow·매매규칙·종가경매를 정밀 대조한 **미국-한국 자본시장 제도 비교 리포트**를 **온라인 웹(GitHub Pages) · 오프라인 단일 HTML · 출판급 PDF**로 통합 제공하는 자본시장 아틀라스입니다.

- **GitHub 저장소**: https://github.com/jmgooatwork/CapitalMarket_Atlas
- **GitHub Pages (웹 포털)**: https://jmgooatwork.github.io/CapitalMarket_Atlas/
- **한국 자본시장 구조**: [`kr-capital-market.html`](kr-capital-market.html) · [`한국 자본시장 구조_20261231.pdf`](한국%20자본시장%20구조_20261231.pdf) (61쪽)
- **미국-한국 자본시장 제도 비교**: [`us-kr-comparison.html`](us-kr-comparison.html) · [`미국-한국 자본시장 제도 비교_20261231.pdf`](미국-한국%20자본시장%20제도%20비교_20261231.pdf) (19쪽)
- **폐쇄망 단일 오프라인 HTML (미국 아틀라스)**: [`USCapital_YKT_Offline.html`](USCapital_YKT_Offline.html) (외부 네트워크 요청 0건)

---

## 주요 구성 (2026년 12월 31일 현행)

### 1. 한국 자본시장 구조 (2026.12.31 기준 · HTML & 61쪽 PDF)
공개 법령(`law.go.kr`), 금융위원회·금융감독원 공개 보도자료·규정, 한국거래소 법규포털(`rule.krx.co.kr`), 넥스트레이드(NXT)·예탁결제원(KSD)·한국증권금융(KSFC)·코스콤·금융투자협회 공개 자료만을 바탕으로 작성되었습니다.

- **파트 I. 자본시장 관련 법규**: 4계층 위임 구조(조·항·호·목 읽기 팁), 자본시장법 포괄주의·6대 금융투자업·발행/유통공시(DART/KIND · 5% 룰 3단계), 복수시장·ATS(15%/30% 룰 및 2025.9→2026.8~9 비조치의견서 연장)·최선집행의무(제68조), 불공정거래 비금전 제재 3종(2025.4 시행) 및 공매도 전산화(2025.3.31 재개·NSDS·90일/12개월·담보 105%), 전자증권법·예금자보호 1억 원(2025.9)·2026년 증권거래세 0.20% 환원
- **파트 II. 시장참여자 및 핵심 인프라**:
  - 감독·SRO: 금융위(FSC·증선위) · 금감원(FSS) · KRX 시장감시위원회(KRX+NXT 교차감시) · 금융투자협회(KOFIA)
  - 거래소·ATS: 한국거래소(KRX) vs. 넥스트레이드(NXT) — 거래량 15% 한도 vs. 합산 거래대금 34~35% 비중 괴리, 2026.9.14 KRX 애프터마켓 신설, K-OTC·장외채권(B-SMART)·KTS
  - **시세(마켓데이터) 및 정보이용사**: KRX 정보이용규정, 코스콤 시세분배·통합시세, 정보사업자(Vendor) vs. 정보이용사(Subscriber), 20분 지연시세, **Non-Display(비표시) 이용 라이선스** 및 파생데이터·Open API 컴플라이언스
  - **청산 (KRX CCP)**: 채무인수(Novation), KRX·NXT 통합 다자간 차감 수치 시뮬레이션, 결제이행재원(Default Waterfall), 장외 KRW IRS 청산, **2028년 하반기 T+1 단축 로드맵**
  - **예탁·결제 (KSD)**: 전자증권법 2계층 계좌부, 한은금융망 연동 DVP Model 1/3, 기관 2단계 결제·외국인 결제(DTCC CTM 연계), 대차·펀드넷·외화증권 예탁결제
  - **증권금융 (한국증권금융 KSFC)**: 자본시장법 제74조 투자자예탁금 100% 별도예치·파산격리, 유통금융(신용·개인 대주 풀), 위기 시 조 단위 RP 유동성 지원, 우리사주·공모주 청약관리
  - 거래소 회원·결제회원(GCM/SCM/NCM)·순자본비율(NCR)·종투사 PBS
- **파트 III. Order Flow**: 개인 100% Lit 경합(PFOF·내부화 금지) 및 신용 반대매매, 다크풀 부재 환경의 기관 대량집행(분할·대량/바스켓·종가단일가)·프로그램매매, KRX 공식 MM/LP·EXTURE 3.0·NSDS 공매도 검증 파이프라인, 통합시세 및 K-SOR(Taker 총비용 분할 vs. Maker 체결가능성) 수치 시뮬레이션
- **파트 IV. 주요 Trading Rule**: 12시간 복수주식시장(KRX 애프터마켓 16:00~20:00 · NXT 08:00~20:00) 및 KRX 파생 자체 야간거래(2025.6.9 개장, 18:00~06:00), 7구간 계단식 호가단위·중간가(0.5틱)·스톱지정가 호가, 5중 가격안정화(±30%·CB 14:50 제한·사이드카·동적/정적 VI), 시가·종가 단일가 합치가격 4단계·동시호가 수량우선배분·임의종료(Random End)
- **부록**: 한국 자본시장 핵심 용어 40선 및 공식 공개 법규 조회 포털 색인

### 2. 미국 · 한국 자본시장 제도 비교 (2026.12.31 기준 · HTML & 19쪽 PDF)
- **직관적 좌우 컬러 대조**: 미국(블루) vs. 한국(에메랄드) 2단 카드 + 핵심 통찰(골드) 스트립
- **9개 비교 장 & 6종 아키텍처 비교 SVG 도식**: 거래시간(23h vs 12h), Order Flow(Wholesaler/Dark vs 100% Lit), Post-Trade(DTCC vs KRX·KSD·KSFC 3축), 시세(SIP vs 코스콤/Non-Display), 가격안정화(LULD vs VI), 종가경매(접속병행 vs 접속중단)
- **2027~2028년 글로벌 제도 수렴 로드맵** 및 **전 영역 24대 축 마스터 대조표**

### 3. 미국 자본시장 구조 · Market Atlas (2026.12.23 개정)
- Part I ~ IV 전권 구조화 해설 (19개 장), 12종 인터랙티브 매칭·경매 시각화 랩(`LAB 01 ~ 12`, LULD·MWCB × Closing Auction 충돌 시각화 포함), SVG 차트 4종, 120개 한/영 용어집

---

## 파일 구조 및 재빌드

```text
.
├── index.html                                  # 통합 포털 & 미국 Market Atlas (GitHub Pages 진입점)
├── kr-capital-market.html                      # 한국 자본시장 구조 인터랙티브 HTML (외부 요청 0건)
├── 한국 자본시장 구조_20261231.pdf              # 한국 자본시장 구조 출판급 PDF (61쪽)
├── us-kr-comparison.html                       # 미국-한국 자본시장 제도 비교 HTML (외부 요청 0건)
├── 미국-한국 자본시장 제도 비교_20261231.pdf     # 미국-한국 자본시장 제도 비교 PDF (19쪽)
├── USCapital_YKT_Offline.html                  # 폐쇄망 오프라인 단일 HTML 번들
├── assets/                                     # CSS, US 데이터, 차트, 12종 매칭 랩, 앱 코어
└── scripts/
    ├── build_offline.py                        # 폐쇄망 단일 HTML 자동 빌드 & 무외부URL 검증
    ├── kr_book/                                # 한국 자본시장 구조 모듈형 소스 & HTML/PDF 빌더
    └── compare_book/                           # 한·미 제도 비교 모듈형 소스 & HTML/PDF 빌더
```

```bash
# 한국 자본시장 구조 HTML + PDF 재빌드
python3 scripts/kr_book/build_kr.py

# 미국-한국 자본시장 제도 비교 HTML + PDF 재빌드
python3 scripts/compare_book/build_compare.py

# 폐쇄망 단일 HTML 재빌드 및 외부 URL 0건 검증
python3 scripts/build_offline.py
```
