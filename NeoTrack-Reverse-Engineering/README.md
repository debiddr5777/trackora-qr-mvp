# NeoTrack — Complete Reverse Engineering & Competitive Intelligence Report

> **Classification:** INTERNAL — CONFIDENTIAL  
> **Prepared by:** Product Architecture & Engineering Division  
> **Date:** June 2026  
> **Version:** 1.0  
> **Target Audience:** Startup Founders, CTOs, Engineering Leads, Product Managers, Investors

---

## Purpose

This documentation suite constitutes an exhaustive reverse-engineering analysis of **NeoTrack** (https://neotrack.ai), an AI-powered school bus and employee transport tracking platform operated by NeoSay Technologies & Solutions (P) Ltd, Coimbatore, India.

The objective is NOT plagiarism or content duplication. This document serves as a **competitive intelligence blueprint** — analyzing, inferring, reverse-engineering, and proposing improvements to build a **10x superior competing product**.

## Disclaimer

- All information is sourced from **publicly accessible** resources only.
- Every claim is tagged: `[FACT]`, `[INFERENCE]`, `[ASSUMPTION]`, or `[RECOMMENDATION]`.
- Where information is unavailable: **"Not publicly available"** is explicitly stated.
- Confidence levels: `HIGH`, `MEDIUM`, `LOW` are provided for all inferences.

---

## Document Index

| # | File | Section | Est. Words |
|---|------|---------|-----------|
| 01 | [01_Executive_Summary.md](./01_Executive_Summary.md) | Executive Summary & Strategic Overview | ~3,000 |
| 02 | [02_Company.md](./02_Company.md) | Company Deep Dive: History, Business Model, SWOT, Porter's, Canvas | ~5,000 |
| 03 | [03_Product.md](./03_Product.md) | Product Portfolio: School Transport, Employee Transport, NeoWings | ~5,000 |
| 04 | [04_Hardware.md](./04_Hardware.md) | Hardware Reverse Engineering: BOM, PCB, GPS, RFID, CCTV | ~5,000 |
| 05 | [05_Firmware.md](./05_Firmware.md) | Firmware Architecture: State Machines, OTA, Protocols | ~3,000 |
| 06 | [06_Backend.md](./06_Backend.md) | Backend Architecture: Microservices, Databases, Queues | ~5,000 |
| 07 | [07_Frontend.md](./07_Frontend.md) | Admin Dashboard & Web Frontend Analysis | ~3,000 |
| 08 | [08_Mobile.md](./08_Mobile.md) | Mobile Applications: Parent, Driver, Employee, Admin | ~3,000 |
| 09 | [09_Database.md](./09_Database.md) | Database Design: Complete ER Diagrams & Schema | ~4,000 |
| 10 | [10_APIs.md](./10_APIs.md) | API Design: Complete REST API Specification | ~4,000 |
| 11 | [11_Security.md](./11_Security.md) | Security Analysis: Threat Model, OWASP, Compliance | ~5,000 |
| 12 | [12_Cloud.md](./12_Cloud.md) | Cloud Infrastructure & DevOps | ~3,000 |
| 13 | [13_DevOps.md](./13_DevOps.md) | CI/CD, Monitoring, Observability | ~2,000 |
| 14 | [14_AI.md](./14_AI.md) | AI/ML Opportunities & Implementation | ~3,000 |
| 15 | [15_Costing.md](./15_Costing.md) | Business Analysis: Pricing, Revenue, Unit Economics | ~3,000 |
| 16 | [16_Competitors.md](./16_Competitors.md) | Competitor Analysis: Feature & Technology Comparison | ~4,000 |
| 17 | [17_Our_Product.md](./17_Our_Product.md) | Superior Product Blueprint: 700 Feature Ideas | ~5,000 |
| 18 | [18_Roadmap.md](./18_Roadmap.md) | Implementation Roadmap: 24-Month Plan | ~4,000 |

### Supporting Files

| Directory | Contents |
|-----------|----------|
| `diagrams/` | Architecture, ERD, Sequence, Deployment diagrams |
| `mermaid/` | Mermaid diagram source files |
| `tables/` | Feature matrices, pricing, BOM, API endpoints |

---

## Research Methodology

```
┌──────────────────────────────────────────────┐
│           RESEARCH SOURCES ANALYZED          │
├──────────────────────────────────────────────┤
│ ✅ Official Website (all pages)              │
│ ✅ Sitemap XML (post + page sitemaps)        │
│ ✅ robots.txt                                │
│ ✅ DNS Records (A, MX, TXT, NS, SOA)        │
│ ✅ HTTP Headers & Security Headers           │
│ ✅ Technology Fingerprinting                 │
│ ✅ Google Play Store Reviews                 │
│ ✅ Apple App Store Reviews                   │
│ ✅ LinkedIn Company Profile                  │
│ ✅ Tracxn / Business Intelligence            │
│ ✅ Competitor Landscape                      │
│ ✅ Market Research Reports                   │
│ ✅ Regulatory Compliance (AIS-140)           │
│ ✅ Blog Content Analysis (50+ posts)         │
│ ✅ Career Postings (Tech Stack Inference)    │
│ ✅ Privacy Policy                            │
│ ✅ Sub-domain Analysis                       │
│ ✅ Login Portal Fingerprinting               │
└──────────────────────────────────────────────┘
```

## Key Findings at a Glance

| Aspect | Finding |
|--------|---------|
| **Company** | NeoSay Technologies, Coimbatore, Founded ~2014, Unfunded, ~₹9 Cr Revenue |
| **Team Size** | 70+ employees |
| **Customers** | 650+ schools, 350,000+ active users |
| **Geography** | India, UAE, Qatar, USA, Nepal |
| **Tech Stack** | PHP/CodeIgniter (backend), WordPress (marketing), Linode (hosting) |
| **Tracking Portal** | track.neotrackweb.com → track.neotrack.ai (Apache/PHP) |
| **Hosting** | Linode VPS (Singapore + India regions) |
| **Email** | Google Workspace (MX → Google), Zoho (SPF) |
| **SMS** | Twilio integration (TXT record verified) |
| **Mobile Apps** | Android + iOS, 4.6-4.7 star ratings |
| **Revenue Model** | SaaS subscription, Free hardware, Service-based |
| **Products** | School Bus Tracking, Employee Transport, NeoWings (Delivery), Fleet Mgmt |

---

> **Total Estimated Documentation:** ~60,000+ words across 18 files  
> **Read Time:** ~4-5 hours for complete review  
> **Actionable Items:** 700+ feature ideas, 24-month roadmap, complete technical blueprints
