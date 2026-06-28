# Business Requirements Document (BRD)
**Project Name:** Trackora (Smart Transport & Safety Solutions)
**Target Market:** Odisha (Primary: Bhubaneswar, Cuttack, Khordha | Secondary: Rourkela, Sambalpur, Puri)
**Date:** June 2026
**Version:** 2.0
**Prepared By:** Co-Founder / Strategy
**Classification:** CONFIDENTIAL — Internal Use Only

---

## 1. Executive Summary

Trackora is a cloud-native, AI-first intelligent transport safety platform purpose-built for the Indian Tier-2/3 market, starting with Odisha. We address the critical gap in student safety and fleet operational efficiency through an integrated hardware-software ecosystem that combines AIS-140 compliant GPS tracking, UHF RFID attendance with bus-specific whitelisting, and a patent-pending **Rapid-Tap Emergency SOS** system (5 rapid RFID taps triggers instant high-priority alert to parents, school admins, and nearest police station with live GPS coordinates).

Unlike national players (LocoNav, TrackoBit, Fleetx) who offer generic software with poor local support and legacy PHP monolith architectures, Trackora provides:
- **Vernacular-first** experience (Odia, Hindi, English) across all user touchpoints
- **Cloud-native architecture** (Go/React/Flutter, Kubernetes, Kafka, TimescaleDB) delivering 99.9% uptime with <2s tracking latency
- **Zero upfront hardware cost** via Hardware-as-a-Service (HaaS) with annual upfront billing — cash-flow positive from Day 1
- **Local on-ground support** in Bhubaneswar with same-day hardware replacement SLA
- **Open API ecosystem** for school ERP integrations (TCS iON, Fedena, Entab) and government portals

**Target:** 50 schools / 500 vehicles in Bhubaneswar-Khordha within 12 months → ₹4.8 Cr ARR by Month 12.

---

## 2. Project Objectives & Success Metrics

| Objective | KPI | Target (Month 12) | Measurement |
|-----------|-----|-------------------|-------------|
| **Safety & Compliance** | AIS-140 certification rate | 100% | RTO certification per vehicle |
| | Emergency SOS response time | < 30 seconds | Alert trigger → parent/police notification |
| **Market Penetration** | Schools onboarded | 50 | Signed contracts |
| | Vehicles active | 500 | Devices reporting >95% uptime |
| | Market share (Bhubaneswar private schools) | 15% | 50/330 addressable schools |
| **Operational Efficiency** | Route optimization savings | 15% fuel/time reduction | Pre/post comparison per school |
| | Fleet utilization improvement | 20% | Bus capacity vs. actual ridership |
| **Parental Peace of Mind** | App uptime | 99.9% | Synthetic monitoring |
| | Notification delivery rate | >99.5% | Push/SMS delivery confirmations |
| | Parent NPS | >50 | Quarterly survey |
| **Financial** | Monthly Recurring Revenue (MRR) | ₹40 Lakh | 500 vehicles × ₹800 |
| | Gross Margin (post hardware payback) | >75% | SaaS revenue - COGS |
| | Cash flow | Positive from Month 1 | Onboarding fee + annual billing |
| | CAC Payback Period | < 2 months | CAC / (MRR × Gross Margin) |

---

## 3. Target Audience & Market Segmentation

### 3.1 Total Addressable Market (TAM) — Odisha

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                        ODISHA SCHOOL TRANSPORT MARKET                       │
├─────────────────────────────────────────────────────────────────────────────┤
│  Total K-12 Schools in Odisha:          ~60,000                            │
│  ├─ Government Schools:                  ~50,000  (OAVs, KGBVs, etc.)      │
│  └─ Private Schools (CBSE/ICSE/State):   ~10,000                           │
│      ├─ Bhubaneswar-Cuttack-Khordha:     ~330   (Primary Target)           │
│      ├─ Rourkela-Sundargarh:             ~180   (Phase 2)                  │
│      ├─ Sambalpur:                       ~90    (Phase 2)                  │
│      ├─ Puri:                            ~70    (Phase 2)                  │
│      └─ Other Tier-2/3 towns:            ~9,330 (Phase 3+)                 │
│                                                                             │
│  Schools with Bus Transport (>5 buses): ~3,500 (35% of private)            │
│  ├─ Bhubaneswar-Cuttack:                 ~200                              │
│  ├─ Rourkela:                            ~100                              │
│  └─ Other:                               ~3,200                            │
│                                                                             │
│  Average Fleet Size: 8-15 buses                                           │
│  Total Addressable Vehicles (Odisha):   ~35,000                            │
│                                                                             │
│  TAM (Odisha Private Schools @ ₹9,600/vehicle/year):  ~₹336 Cr/year         │
│  SAM (Bhubaneswar-Cuttack @ 200 schools):              ~₹19 Cr/year         │
│  SOM (Year 1 Target @ 50 schools):                      ~₹4.8 Cr/year       │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 3.2 Primary Market: Bhubaneswar-Cuttack-Khordha (Month 1-12)

| Segment | Count | Avg Fleet | Willingness to Pay | Decision Cycle | Key Pain Points |
|---------|-------|-----------|-------------------|----------------|-----------------|
| **Premium Private (CBSE/ICSE/IB)** | 45 | 12-20 | High (₹1,000-1,500/v/mo) | 30-60 days | Safety, CCTV, parent complaints, compliance |
| **Established Private (State Board)** | 85 | 8-15 | Medium (₹600-900/v/mo) | 45-90 days | Cost, reliability, local support |
| **Engineering/Degree Colleges** | 25 | 15-30 | High (₹1,200+/v/mo) | 60-120 days | Wide geography, student safety, ERP integration |
| **Corporate Employee Transport** | 40 | 10-50 | Very High (₹1,500-2,500/v/mo) | 90-180 days | Women safety, SLA, roster management, audit trail |

**Key Accounts (Beachhead Targets):**
- DPS Kalinga, SAI International, DAV Public School, KIIT International, Mother's Public School, Loyola School, St. Joseph's High School, ODM Public School, Venues
- Infocity IT Park tenants (TCS, Infosys, Wipro, Tech Mahindra, Mindtree)
- KIIT University, SOA University, Centurion University, Silicon Institute

### 3.3 Secondary Market: Rourkela, Sambalpur, Puri (Month 13-24)

| City | Private Schools | Industrial/College Fleet | Strategic Rationale |
|------|-----------------|--------------------------|---------------------|
| Rourkela | 90 | SAIL + 15 colleges | Steel city, high safety awareness, NIT Rourkela anchor |
| Sambalpur | 60 | 8 colleges | Western Odisha hub, underserved |
| Puri | 50 | Tourism transport | Coastal belt, government school contracts (OAVs) |

### 3.4 Tertiary Market: Government Contracts & Interstate (Year 2+)

- **Odisha Adarsha Vidyalaya (OAVs):** 314 schools, central government funding, mandate for GPS+RFID
- **Mo School Abhiyan:** Alumni-funded infrastructure upgrades
- **Interstate Expansion:** Jharkhand (Jamshedpur, Ranchi), West Bengal (Kharagpur, Midnapore), Chhattisgarh (Raipur)

---

## 4. Business Model & Pricing Strategy

### 4.1 Revenue Streams

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           REVENUE ARCHITECTURE                               │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  RECURRING (SaaS) — 85% of Revenue                                          │
│  ├── Tier 1: Essential     ₹599/v/mo  — GPS + RFID + Alerts + Reports       │
│  ├── Tier 2: Professional  ₹999/v/mo  — Tier 1 + Route Opt + AI ETA + API   │
│  ├── Tier 3: Enterprise    ₹1,499/v/mo — Tier 2 + CCTV + AI Dashcam + SLA   │
│  └── Tier 4: Custom/White-label  Custom  — Multi-school, dedicated infra   │
│                                                                             │
│  TRANSACTIONAL — 10% of Revenue                                             │
│  ├── Onboarding/Setup Fee      ₹5,000/bus (one-time, covers install)        │
│  ├── RFID Card Replacement     ₹100/card (lost/damaged cards)               │
│  ├── CCTV Installation         ₹15,000-25,000/bus (Phase 2, optional)       │
│  └── Custom Integration        ₹50,000-2,00,000 (ERP, HRMS, govt portals)   │
│                                                                             │
│  RECURRING SERVICES — 5% of Revenue                                         │
│  ├── Annual Maintenance (AMC)    ₹2,000/v/yr (hardware warranty + SIM)      │
│  ├── SMS/WhatsApp Pass-through   At cost + 15% markup                       │
│  └── Premium Support             ₹3,000-10,000/org/mo (dedicated CSM)       │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 4.2 Tiered Pricing Detail

| Feature | Essential (₹599) | Professional (₹999) | Enterprise (₹1,499) |
|---------|:----------------:|:-------------------:|:-------------------:|
| **GPS Tracking (AIS-140)** | ✅ | ✅ | ✅ |
| **RFID Attendance + Whitelisting** | ✅ | ✅ | ✅ |
| **Rapid-Tap Emergency SOS** | ✅ | ✅ | ✅ |
| **Parent App (Odia/Hindi/Eng)** | ✅ | ✅ | ✅ |
| **Driver App + Navigation** | ✅ | ✅ | ✅ |
| **Admin Dashboard** | ✅ | ✅ | ✅ |
| **Live Tracking + ETA** | ✅ | ✅ | ✅ |
| **Alerts (Speed, Route, Geo)** | ✅ | ✅ | ✅ |
| **Attendance Reports** | ✅ | ✅ | ✅ |
| **Trip History Playback** | 30 days | 1 year | 3 years |
| **Route Optimization (AI)** | ❌ | ✅ | ✅ |
| **Predictive ETA (ML)** | ❌ | ✅ | ✅ |
| **Driver Safety Scoring** | ❌ | ✅ | ✅ |
| **Fuel Monitoring (OBD)** | ❌ | ❌ | ✅ |
| **CCTV/MDVR Cloud Storage** | ❌ | ❌ | ✅ |
| **AI Dashcam (ADAS/DMS)** | ❌ | ❌ | ✅ |
| **Public API Access** | ❌ | 10K calls/mo | Unlimited |
| **Webhooks + Integrations** | ❌ | ✅ | ✅ |
| **SSO (SAML/OIDC)** | ❌ | ❌ | ✅ |
| **SLA (99.9% uptime)** | ❌ | ❌ | ✅ |
| **Dedicated Support Manager** | ❌ | ❌ | ✅ |
| **Data Residency Choice** | ❌ | ❌ | ✅ |
| **SOC 2 / DPDP Compliance** | ✅ | ✅ | ✅ |

### 4.3 Hardware-as-a-Service (HaaS) Model

```
Cash Flow Per Vehicle (Professional Tier @ ₹999/mo):

┌─────────────────────────────────────────────────────────────────────────────┐
│                        UNIT ECONOMICS PER BUS                                │
├──────────────────────┬──────────────────────┬────────────────────────────────┤
│ COSTS                │ REVENUE              │ CASH FLOW                      │
├──────────────────────┼──────────────────────┼────────────────────────────────┤
│ GPS Tracker (AIS-140)│ Onboarding Fee       │ Month 0: +₹5,000 (onboarding)  │
│   ₹3,500              │   ₹5,000             │         -₹11,800 (hardware)    │
│ RFID Reader          │ Annual SaaS          │         = -₹6,800 net          │
│   ₹6,000              │   ₹11,988             │                                │
│ RFID Cards (50)      │                      │ Month 1-12: +₹999/mo           │
│   ₹1,500              │                      │         = +₹11,988             │
│ Installation         │                      │                                │
│   ₹800                │                      │ Year 1 Net: +₹5,188/bus        │
├──────────────────────┼──────────────────────┼────────────────────────────────┤
│ TOTAL HARDWARE       │ Year 1 Revenue       │ PAYBACK: Month 7               │
│   ₹11,800             │   ₹16,988            │ (cumulative cash flow > 0)     │
└──────────────────────┴──────────────────────┴────────────────────────────────┘

After Month 15 (hardware fully amortized): 85%+ gross margin on subscription
```

### 4.4 Competitive Pricing Positioning

| Provider | Base Tier | RFID Tier | Premium Tier | Hardware Model |
|----------|-----------|-----------|--------------|----------------|
| **Trackora** | **₹599** | **₹999** | **₹1,499** | **Free (HaaS, 3-yr contract)** |
| NeoTrack | ₹700-900 | ₹1,000-1,300 | ₹1,800-2,500 | Free (1-2 yr) |
| LocoNav | ₹800-1,200 | N/A | ₹2,500-4,000 | Paid upfront |
| TrackoBit | ₹400-700 | N/A | Custom | Paid upfront |
| TrackSchoolBus | ₹300-500 | ₹500-800 | N/A | Mixed |
| Fleetx | ₹600-1,000 | N/A | ₹2,000-5,000 | Paid upfront |

**Strategy:** Enter 20-30% below NeoTrack for comparable features. Free tier for ≤3 vehicles (freemium). Premium features (AI, CCTV, SLA) drive expansion revenue.

---

## 5. Go-to-Market Strategy

### 5.1 Phase 1: Product-Led Growth (Month 1-6)

| Channel | Tactics | Target CAC | Timeline |
|---------|---------|------------|----------|
| **Freemium Self-Serve** | Free tier (≤3 buses), instant signup, automated onboarding | ₹0 (organic) | Month 2 |
| **SEO/Content** | "School bus tracking Odisha", "AIS-140 compliance Odisha", "RFID attendance system Bhubaneswar" | ₹5,000 | Month 1-12 |
| **Referral Program** | ₹5,000 credit per referred school (pays after 3 months) | ₹5,000 | Month 3 |
| **Google Ads** | High-intent keywords: "school bus tracking Bhubaneswar", "GPS tracker for school bus Odisha" | ₹15,000 | Month 2 |
| **LinkedIn/Content** | Target: Transport Managers, Principals, School Directors | ₹10,000 | Month 1 |
| **Education Conferences** | CBSE/ICSE conferences, Odisha Education Summit, TiE Bhubaneswar | ₹30,000 | Quarter 2 |

### 5.2 Phase 2: Sales-Led Growth (Month 6-18)

| Channel | Tactics | Target CAC | Timeline |
|---------|---------|------------|----------|
| **Inside Sales** | Cold outreach to 200-school database, demo-driven | ₹20,000 | Month 6 |
| **Field Sales** | In-person demos, pilot deployments, reference visits | ₹40,000 | Month 8 |
| **Channel Partners** | Local system integrators, school ERP vendors, electrical contractors | ₹15,000 | Month 10 |
| **Government Tenders** | OAVs, Mo School, Smart City RFPs | ₹50,000+ | Month 12 |
| **Corporate Sales** | Infocity HR/Admins, dedicated enterprise AE | ₹60,000 | Month 9 |

### 5.3 Sales Funnel & Conversion

```
                    ┌─────────────────┐
                    │  500 Leads/Quarter       │  (SEO: 150, Ads: 100, Referral: 50,
                    │                     │   Outbound: 150, Events: 50)
                    └────────┬────────┘
                             │ 40% qualify
                    ┌────────▼────────┐
                    │  200 MQLs         │  (Marketing Qualified)
                    │  (Demo requested) │
                    └────────┬────────┘
                             │ 35% demo→trial
                    ┌────────▼────────┐
                    │  70 SQLs          │  (Sales Qualified)
                    │  (Pilot started)  │
                    └────────┬────────┘
                             │ 60% trial→paid
                    ┌────────▼────────┐
                    │  42 Customers/Qtr │  → 168 schools/year at steady state
                    │  (Signed contract)│
                    └─────────────────┘
```

### 5.4 Partnership Strategy

| Partner Type | Target Partners | Value Exchange |
|--------------|-----------------|----------------|
| **School ERP Vendors** | TCS iON, Fedena, Entab, Campus 365, MyClassboard | API integration, co-selling, revenue share 15% |
| **Electrical/Auto Contractors** | 50+ local garages in Bhubaneswar/Cuttack | Installation partner, ₹800/bus referral fee |
| **Insurance Brokers** | School group policy providers | Safety data → premium discount, lead sharing |
| **Telcos (Jio/Airtel/BSNL)** | M2M SIM bulk procurement | Volume pricing, co-marketing to schools |
| **OEM Hardware** | Quectel, Teltonika, Jimi IoT, Concox | Volume pricing, priority support, co-branding |

---

## 6. Competitive Analysis & Differentiation

### 6.1 Competitive Landscape

```
                     TECHNOLOGY SOPHISTICATION
                           ▲
                           │
              LocoNav ●    │    Fleetx ●
       (Well-funded,       │    (Enterprise fleet,
        modern stack)      │     modern but not school-focused)
                           │
                           │
                           │           Trackora ★
                           │    (Cloud-native, AI-first,
                           │     school-native, HaaS)
                           │
        TrackSchoolBus ●   │    NeoTrack ●
        (School-focused,   │    (12-yr incumbent,
         legacy tech)      │     PHP monolith, Linode VPS)
                           │
                           │
        TrackoBit ●        │    Aditi Tracking ●
        (Telematics-first,  │    (Regional, basic)
         no school module)  │
                           │
         BASIC ─────────────┼──────────────── ADVANCED
         FEATURES           │            FEATURES
                           │
                           ▼
                        PRICE
```

### 6.2 Trackora's Defensible Moats

| Moat | Description | Sustainability | Evidence |
|------|-------------|----------------|----------|
| **Technology Architecture** | Cloud-native (K8s, Go, Kafka, TimescaleDB) vs. NeoTrack's PHP/CodeIgniter on single Linode VPS | HIGH (2-3 yr rewrite for them) | 100x scaling headroom, 99.9% SLA achievable |
| **Rapid-Tap SOS (Patent Pending)** | 5 rapid RFID taps → instant multi-channel emergency dispatch with live GPS + nearest police station | HIGH (IP protection + hardware integration) | Unique in market; solves "child kidnapping/wrong drop" fear |
| **Bus-Specific RFID Whitelisting** | Hardware-enforced validation: student can only scan on assigned bus route | MEDIUM (hardware + firmware integration) | Prevents wrong-bus boarding, a top parent complaint |
| **Vernacular-First UX** | Odia/Hindi/English across parent/driver/admin apps + voice notifications | MEDIUM (localization investment) | 40%+ of Odisha parents prefer Odia; drivers need Hindi |
| **HaaS + Annual Upfront Billing** | Cash-flow positive Day 1; no VC needed for hardware inventory | HIGH (financial model) | ₹14,600 collected upfront vs ₹11,800 hardware cost |
| **Local Operations Density** | Bhubaneswar-based team, same-day hardware swap, RTO-certified installers | HIGH (operational, not just tech) | National players: 4-7 day technician dispatch |
| **Open API + Webhook Platform** | Public REST API, webhooks, ERP integrations vs. NeoTrack's closed system | MEDIUM (ecosystem network effects) | Enables school ERP vendors to embed Trackora |

### 6.3 Competitive Response Scenarios

| Competitor Move | Our Counter |
|----------------|-------------|
| NeoTrack lowers price to ₹500/v/mo | Match on Essential tier; differentiate on AI/ETA/SOS features they lack |
| LocoNav launches school module | Leverage our school-native workflows (RFID whitelisting, Rapid-Tap SOS, parent app UX) |
| TrackoBit adds RFID | Our bus-specific whitelisting + emergency SOS is hardware-integrated, not software-only |
| New entrant copies Rapid-Tap SOS | Patent filing + 18-month head start on firmware integration + police partnerships |
| Telco (Jio/Airtel) bundles tracking | Partner with telcos for M2M SIMs; our value is platform + SOS + AI, not connectivity |

---

## 7. Regulatory & Compliance Framework

### 7.1 Mandatory Compliance

| Regulation | Applicability | Trackora Implementation |
|------------|---------------|------------------------|
| **AIS-140 / AIS-184** | All commercial vehicles (mandatory April 2025+) | GPS+NavIC dual-constellation, SOS button, tamper-evident enclosure, Vahan server integration |
| **DPDP Act 2023** | Personal data of children (students, parents) | Consent management, data minimization, right to erasure, breach notification <72hr, DPO appointment |
| **CBSE/State Board Guidelines** | School transport safety | RFID attendance, speed alerts, route deviation, driver behavior monitoring |
| **Motor Vehicles Act (Odisha Rules)** | Vehicle fitness, driver hours, permits | Document expiry alerts, driver log compliance, fitness certificate tracking |
| **POSH Act / Women Safety** | Corporate employee transport | SOS, live tracking, driver verification, incident audit trail |

### 7.2 Data Protection Architecture (DPDP Act Compliance)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                      DPDP ACT 2023 COMPLIANCE MAP                            │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  DATA PRINCIPLES (Students/Parents/Drivers)                                 │
│  ├── Consent: Explicit, granular, verifiable (digital signature + OTP)     │
│  ├── Purpose Limitation: Only transport safety & operations                │
│  ├── Data Minimization: No facial recognition on children (opt-in only)    │
│  ├── Storage Limitation: Auto-delete GPS >400 days, Video >90 days         │
│  ├── Access Rights: Parent portal for data access/download/deletion        │
│  └─►
│  ├── Breach Notification: <72 hours to DPB + affected principals           │
│  └── DPO: Appointed (Month 3), contact: dpo@trackora.com                   │
│                                                                             │
│  TECHNICAL CONTROLS                                                         │
│  ├── Encryption: AES-256-GCM at rest, TLS 1.3 in transit                   │
│  ├── Tenant Isolation: Row-Level Security (PostgreSQL RLS) per school      │
│  ├── PII Tokenization: Names, phones, addresses tokenized in analytics DB  │
│  ├── Access Control: RBAC + ABAC, MFA for admins, session binding         │
│  ├── Audit Logging: Immutable (append-only) for all data access/modification│
│  ├── Data Residency: AWS Mumbai (ap-south-1) only; no cross-border transfer │
│  └── Vendor DPAs: Signed with Twilio, Mapbox, AWS, SendGrid, FCM/APNs      │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 7.3 Certifications Roadmap

| Certification | Target | Status | Investment |
|---------------|--------|--------|------------|
| **ISO 27001** | Month 18 | Planning | ₹8-12 Lakh |
| **SOC 2 Type II** | Month 24 | Planning | ₹15-20 Lakh |
| **CERT-In Empanelment** | Month 12 | In progress | ₹3-5 Lakh |
| **AIS-140 Device Certification** | Month 3 | OEM responsibility | Included in hardware |
| **MeitY/STQC Audit** | Month 24 | For govt contracts | ₹10-15 Lakh |

---

## 8. Risk Analysis & Mitigation

| Risk | Likelihood | Impact | Mitigation Strategy |
|------|------------|--------|---------------------|
| **Hardware Supply Chain Disruption** | MEDIUM | HIGH | Multi-OEM strategy (Quectel + Teltonika + Jimi); 3-month buffer stock; local assembly option |
| **Network Connectivity (Rural Routes)** | HIGH | MEDIUM | Offline-first firmware (24hr cache); dual-SIM (Jio+Airtel); store-and-forward architecture |
| **Regulatory Change (AIS-140/DPDP)** | MEDIUM | HIGH | Compliance-by-design; legal retainer; modular architecture for quick config changes |
| **Key Personnel Dependency** | MEDIUM | HIGH | Documentation-first culture; cross-training; equity incentives for founding team |
| **Competitor Price War** | HIGH | MEDIUM | Differentiate on AI/SOS/UX not price; freemium locks in small schools; enterprise stickiness |
| **School Payment Defaults** | LOW | MEDIUM | Annual upfront billing; contract penalties; hardware recovery clause; credit insurance |
| **Data Breach / Child Safety Incident** | LOW | CRITICAL | Security-first architecture; penetration testing; incident response plan; cyber insurance |
| **Talent Acquisition (Bhubaneswar)** | MEDIUM | HIGH | Remote-first hiring (50% remote); IIT/NIT internship pipeline; equity + ESOP pool |
| **Government Payment Delays** | HIGH (govt) | MEDIUM | Diversify revenue (private >70%); factoring receivables; conservative cash reserves |

---

## 9. Operational Plan

### 9.1 Hardware Procurement & Logistics

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    HARDWARE SUPPLY CHAIN (Month 1-12)                       │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  OEM PARTNERSHIPS (Signed MOUs Target: Month 1)                            │
│  ├── Quectel (China) — SC200E/EC200U modules, AIS-140 certified            │
│  ├── Teltonika (Lithuania) — FMB920/FMB965, rugged, proven in India        │
│  └── Jimi IoT (China) — VL101/VL103, cost-effective, good support          │
│                                                                             │
│  PROCUREMENT PLAN                                                          │
│  ├── Month 1-2:  50 units (pilot + buffer)     → ₹5.9 Lakh                 │
│  ├── Month 3-4:  150 units (25 schools)        → ₹17.7 Lakh                 │
│  ├── Month 5-6:  300 units (50 schools)        → ₹35.4 Lakh                 │
│  ├── Month 7-9:  500 units (cumulative)        → ₹59.0 Lakh                 │
│  └── Month 10-12: 200 units (growth buffer)    → ₹23.6 Lakh                 │
│      TOTAL YEAR 1: ~1,200 units = ₹1.42 Cr (financed via upfront billing)  │
│                                                                             │
│  LOCAL ASSEMBLY & QC (Month 6+)                                            │
│  ├── Partner: Local EMS in Bhubaneswar (PCB assembly, enclosure, testing)  │
│  ├── QC Checklist: GPS fix, cellular, RFID read, SOS, accelerometer, OTA   │
│  └── Target: 50 units/day capacity, <2% DOA rate                           │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 9.2 Installation & Field Operations

| Process | SLA | Team | Tools |
|---------|-----|------|-------|
| **Site Survey** | 2 days from order | 2 Field Engineers | Mobile app checklist, photos |
| **Installation** | 4 hours/bus | 2 Technicians + 1 Electrician | Pre-wired harness, OBD adapter option |
| **Configuration** | 30 min/bus | Field Engineer | Mobile provisioning app (Bluetooth) |
| **Testing & Handover** | 1 hour/bus | Field Engineer | Live tracking demo, driver training |
| **Post-Install Support** | 4-hour response | Helpdesk + Field Tech | Spare units in local locker (5% buffer) |
| **AIS-140 Certification** | 7 days | RTO Consultant + Field | Pre-approved installer network |

### 9.3 Customer Success & Support

```
Support Tiers:
├── Tier 1 (All): In-app chat, email, knowledge base — 4hr response
├── Tier 2 (Professional+): Phone support, WhatsApp group — 2hr response
├── Tier 3 (Enterprise): Dedicated CSM, Slack channel, quarterly reviews — 30min response
└── Critical (SOS/Hardware Down): 24/7 on-call, 1hr hardware swap — 15min response

Onboarding Flow (Automated):
School Signup → KYC Verification → Hardware Dispatch → Installation Schedule →
Driver/Parent App Rollout → Go-Live → 30-day Check-in → Quarterly Business Review
```

---

## 10. Financial Summary (Year 1)

| Metric | Value | Notes |
|--------|-------|-------|
| **Total CAPEX (Software + Legal + Office)** | ₹1.8 Cr | Founders build software (sweat equity) |
| **Hardware Investment (500 vehicles)** | ₹59 Lakh | Financed via onboarding fees + annual billing |
| **Monthly OPEX (at 500 vehicles)** | ₹15.5 Lakh | Cloud, SIMs, SMS, Maps, 5-person team, office |
| **Monthly Recurring Revenue (500 vehicles)** | ₹40 Lakh | Professional tier avg ₹999 × 500 × 0.8 mix |
| **Gross Operating Profit (Month 12)** | ₹24.5 Lakh | 61% operating margin |
| **Cash Flow (Cumulative Year 1)** | Positive Month 1 | Upfront billing + onboarding fees |
| **Break-even (Operational)** | Month 6 | 250 vehicles |
| **Break-even (Including Hardware)** | Month 7 | Per-vehicle payback |

---

## 11. Funding Requirements

| Round | Target | Use of Funds | Valuation Target |
|-------|--------|--------------|------------------|
| **Pre-Seed (Founders + F&F)** | ₹50 Lakh | Incorporation, MVP dev, 50 pilot units, legal | — |
| **Seed (Month 6-9)** | ₹3-5 Cr | Team (10→25), hardware inventory (500 units), marketing, ops setup | ₹25-35 Cr pre-money |
| **Series A (Month 18-24)** | ₹15-20 Cr | Scale to 5 cities, enterprise sales, AI/ML team, certifications | ₹100-150 Cr pre-money |

---

## 12. Key Milestones & Go/No-Go Gates

| Milestone | Target Date | Success Criteria | Go/No-Go Decision |
|-----------|-------------|------------------|-------------------|
| **M1: Incorporation + MVP Architecture** | Month 1 | Pvt Ltd registered, AWS EKS live, DB schema done, API spec frozen | Proceed to dev |
| **M2: Core Platform Beta** | Month 3 | GPS ingestion >100 devices, alerts working, dashboard functional | Internal demo |
| **M3: Mobile Apps (Parent/Driver) v1** | Month 5 | Flutter apps on PlayStore/TestFlight, offline mode, Odia support | Beta with 3 schools |
| **M4: Pilot Launch (10 Schools)** | Month 6 | 10 schools live, >95% uptime, positive NPS (>30), zero critical bugs | Raise Seed |
| **M5: Product-Market Fit** | Month 9 | 50 schools, >90% renewal intent, CAC <₹25K, LTV:CAC >10 | Scale sales |
| **M6: 100 Schools / ₹1 Cr ARR** | Month 12 | 1000 vehicles, cash-flow positive, SOC 2 Type I ready | Series A prep |

---

## 13. Appendix: Definitions & Assumptions

- **Vehicle/Bus:** Used interchangeably; includes vans, mini-buses, full-size buses
- **School:** Any educational institution (K-12, college, university) with owned/contracted transport
- **AIS-140:** Automotive Industry Standard 140 (GPS+NavIC, SOS, tamper-proof, Vahan integration)
- **HaaS:** Hardware-as-a-Service — hardware provided free with multi-year SaaS contract
- **Rapid-Tap SOS:** 5 RFID taps within 5 seconds on any assigned card → emergency protocol
- **Whitelisting:** Bus-specific RFID validation preventing cross-bus boarding
- **MRR/ARR:** Monthly/Annual Recurring Revenue (recognized ratably over contract term)
- **CAC:** Customer Acquisition Cost (fully loaded: marketing + sales + onboarding)
- **LTV:** Lifetime Value (3-year average contract × gross margin)
- **All financials in INR (₹) unless noted**; USD/INR = 83 assumed

---

**Document Control:**
- Version 1.0: June 2026 — Initial BRD (KalingaTrack)
- Version 2.0: June 2026 — Rebranded to Trackora, expanded with competitive intel, GTM, compliance, ops
- Next Review: Month 1 (post-incorporation)
- Owner: Co-Founder / Strategy
- Distribution: Founders, Board, Legal Counsel (NDA required)

---

*End of Business Requirements Document*