# 02 — Company Deep Dive

> **Classification:** INTERNAL — CONFIDENTIAL  
> **Last Updated:** June 2026

---

## 2.1 Corporate Structure

### 2.1.1 Legal Entity
`[FACT]` — **NeoSay Technologies & Solutions (P) Ltd** is a private limited company registered under the Companies Act, 2013, in India. The company operates under the brand names **NeoTrack**, **NeoWings**, and possibly other sub-brands.

### 2.1.2 Registration Details

| Attribute | Value | Source |
|-----------|-------|--------|
| Company Name | NeoSay Technologies & Solutions (P) Ltd | Website footer |
| Type | Private Limited Company | Tracxn |
| Founded | 2014 | Tracxn |
| CIN | Not publicly available | — |
| Registered Office | Coimbatore, Tamil Nadu | Website |
| Status | Active | Tracxn |

### 2.1.3 Founders & Leadership

| Name | Role | LinkedIn | Background |
|------|------|----------|------------|
| **Karthik R** | Co-Founder & Director | [karthik-rs](https://www.linkedin.com/in/karthik-rs/) | `[INFERENCE]` `Confidence: MEDIUM` — Technical background, likely electrical/embedded systems based on product focus. DNS SOA record shows personal email (karthik.neotrackweb.com), indicating hands-on technical involvement. |
| **Muralikumar B** | Co-Founder & Director | Listed on About page | `[INFERENCE]` `Confidence: MEDIUM` — Likely business/operations focus. |
| **Rajaguru Sundaram** | Co-Founder | Tracxn reference | `[FACT]` — Listed as a co-founder on Tracxn. Role not publicly clear. |

> **Engineering Note:** The founding team appears to have backgrounds from companies like Cisco and Bosch (per NeoWings.in reference), suggesting strong embedded systems and networking expertise. This explains the hardware-first approach to the product.

> **Startup Note:** Understanding the founders' backgrounds reveals WHY NeoTrack is hardware-first and PHP-based. Engineers from the embedded world (Cisco, Bosch) naturally gravitate toward hardware solutions and choose web technologies they're already familiar with (PHP was dominant in India in 2014-2015). A modern competitor should be software-first, treating hardware as a commodity.

---

## 2.2 Office Locations & Partners

### 2.2.1 Offices
`[FACT]` — From the contact page:

| Location | Address | Type |
|----------|---------|------|
| **Coimbatore (HQ)** | 3rd Floor, No-114 E3, SM Towers, Race Course, Coimbatore, Tamil Nadu 641018 | Headquarters |
| **Bangalore** | Listed on contact page but address not provided | `[INFERENCE]` Sales/Support office |
| **United States** | 3225 Rapid Falls Rd, Morrisville, North Carolina 27560 | `[INFERENCE]` `Confidence: MEDIUM` — Likely a registered agent / virtual office for US market presence, not a full operations center |

### 2.2.2 International Partners
`[FACT]` — From the contact page:

| Region | Partner | Address | Contact |
|--------|---------|---------|---------|
| **Qatar** | eMclan Ventures, Wellcare Group | PO Box 18310, Airport Road, Doha | +974 55024177, sales@neotrack.qa |
| **Nepal** | Nepal ERP Enterprise | Maisthan, Road No:2, Ward No:6, Birgunj-44300 | sales@neotrack.ai |

> **Business Note:** The partner model for Qatar and Nepal indicates NeoTrack uses a channel sales approach for international markets rather than direct sales. This is common for Indian B2B SaaS companies entering MENA. A competitor could pursue direct sales in these markets for higher margins, or build a more structured partner program with training, certifications, and co-marketing.

### 2.2.3 Google Maps Finding
`[FACT]` — The Google Maps link on the contact page points to **"Scala Blockchain"** at the same address, which suggests either:
- `[INFERENCE]` `Confidence: HIGH` — The founders run or ran another company (Scala Blockchain) from the same office, indicating a multi-venture approach.
- `[INFERENCE]` `Confidence: MEDIUM` — This is a co-working or shared office space.

---

## 2.3 Revenue & Financial Analysis

### 2.3.1 Known Financial Data
`[FACT]` — From Tracxn:
- **Annual Revenue:** ~₹9.08 Crore (~$1.08M USD) as of March 2025
- **Funding Status:** Unfunded / Bootstrapped
- **No external funding rounds disclosed**

### 2.3.2 Revenue Model Decomposition

`[INFERENCE]` `Confidence: HIGH` — Based on the "Free GPS Hardware – Pay Only for Services" model:

```
Revenue Streams:
├── 1. SaaS Subscription (Primary)
│   ├── Per-vehicle monthly/annual subscription
│   ├── Tiered pricing (basic tracking → premium with CCTV + AI)
│   └── Est. ₹500-2,000 per vehicle per month
│
├── 2. Hardware Margin (Embedded in subscription)
│   ├── GPS tracker cost absorbed, amortized over subscription period
│   ├── RFID cards/readers (possible one-time or included)
│   └── CCTV/MDVR systems (premium add-on)
│
├── 3. Installation & Setup Fees
│   ├── One-time installation charges
│   ├── RFID card issuance fees
│   └── CCTV installation fees
│
├── 4. Annual Maintenance Contract (AMC)
│   ├── Hardware replacement
│   ├── SIM card management
│   └── Technical support
│
├── 5. SMS/Notification Charges
│   ├── Twilio-based SMS (per-message billing passed through)
│   ├── WhatsApp API charges
│   └── App push notifications (included)
│
└── 6. Custom Development / Integration
    ├── ERP integrations
    ├── Custom reporting
    └── API access for enterprise clients
```

### 2.3.3 Unit Economics Estimation

`[ASSUMPTION]` — Based on industry benchmarks and observable pricing signals:

| Metric | Estimate | Basis |
|--------|----------|-------|
| **Average Revenue Per School (ARPS)** | ₹1.4L/year | ₹9.08 Cr ÷ 650 schools |
| **Average Buses Per School** | 8-15 | Typical Indian private school fleet |
| **Revenue Per Vehicle Per Month** | ₹800-1,500 | ARPS ÷ avg buses ÷ 12 months |
| **GPS Hardware Cost** | ₹2,000-4,000 per unit | Chinese OEM pricing for AIS-140 devices |
| **Hardware Amortization** | 18-24 months | Standard for free hardware models |
| **RFID Card Cost** | ₹20-50 per card | Bulk UHF RFID card pricing |
| **RFID Reader Cost** | ₹5,000-15,000 per reader | Depending on UHF vs HF |
| **Gross Margin (SaaS)** | 60-75% | After server, SMS, support costs |
| **Gross Margin (Hardware)** | 10-20% | If hardware is "free", margin is negative initially |
| **Customer Acquisition Cost** | ₹20,000-50,000 | Field sales in education sector |
| **LTV:CAC Ratio** | 3-6x | Assuming 3-4 year retention |
| **Monthly Churn** | 1-3% | Education sector has moderate stickiness |

> **Business Note:** At ₹9.08 Cr revenue with 650 schools, the ARPS is ~₹1.4 lakhs. This is relatively low, suggesting either small school clients or competitive pricing. A competitor targeting premium schools (>₹3L ARPS) or enterprise clients (>₹10L ARPS) could build a more capital-efficient business.

---

## 2.4 Business Model Canvas

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│                         NEOTRACK BUSINESS MODEL CANVAS                           │
├────────────────┬────────────────┬──────────────────┬──────────┬─────────────────┤
│  KEY PARTNERS  │ KEY ACTIVITIES │  VALUE PROPS     │ CUSTOMER │ CUSTOMER        │
│                │                │                  │ RELATIONS│ SEGMENTS        │
│ • GPS hardware │ • Hardware     │ • Free hardware  │          │                 │
│   OEMs (China) │   sourcing &   │ • Real-time      │ • Direct │ • K-12 Private  │
│ • Twilio (SMS) │   installation │   tracking       │   sales  │   schools       │
│ • Google (Maps │ • Platform     │ • RFID attendance│ • Phone  │ • CBSE/ICSE     │
│   API, Email)  │   development  │ • Parent peace   │   support│   schools       │
│ • Linode       │ • Customer     │   of mind        │ • Email  │ • International │
│   (Hosting)    │   support      │ • Route savings  │   support│   schools       │
│ • Channel      │ • Field ops    │ • Compliance     │ • Channel│ • Corporate     │
│   partners     │   (install,    │   (AIS-140)      │   partner│   employee      │
│   (Qatar,      │    maintain)   │ • AI-powered     │   support│   transport     │
│    Nepal)      │ • Content      │   optimization   │          │ • Delivery      │
│ • Anthropic    │   marketing    │ • Safety &       │          │   fleets        │
│   (Claude AI)  │ • Sales &      │   surveillance   │          │   (NeoWings)    │
│                │   demos        │                  │          │                 │
├────────────────┴────────────────┼──────────────────┴──────────┴─────────────────┤
│         KEY RESOURCES           │                  CHANNELS                      │
│                                 │                                                │
│ • Engineering team (70+ total)  │ • Direct sales (field + inside)               │
│ • IP: Route learning algorithms │ • Website & SEO (neotrack.ai)                 │
│ • Customer base (650+ schools)  │ • Channel partners (Qatar, Nepal)             │
│ • Hardware inventory            │ • Google Play / App Store                     │
│ • Data: GPS + attendance logs   │ • Social media (LinkedIn, Facebook, Insta)    │
│ • Domain expertise (12 years)   │ • Trade shows & education conferences         │
│ • Founder networks (Cisco,Bosch)│ • Referrals from existing schools            │
├─────────────────────────────────┼────────────────────────────────────────────────┤
│          COST STRUCTURE         │               REVENUE STREAMS                  │
│                                 │                                                │
│ • Hardware (GPS, RFID, CCTV)    │ • SaaS subscriptions (primary)               │
│ • SIM cards & data plans        │ • Installation fees                           │
│ • Server hosting (Linode)       │ • AMC (Annual Maintenance)                    │
│ • SMS costs (Twilio)            │ • SMS/notification pass-through               │
│ • Salaries (70+ employees)      │ • CCTV/MDVR add-on premium                   │
│ • Field operations              │ • Custom integrations                         │
│ • Customer support              │ • Enterprise employee transport               │
│ • Marketing & content           │ • NeoWings delivery (emerging)                │
└─────────────────────────────────┴────────────────────────────────────────────────┘
```

---

## 2.5 Customer Journey Mapping

```mermaid
journey
    title NeoTrack Customer Journey (School)
    section Awareness
      School admin sees competitor school using tracking: 3: Admin
      Reads NeoTrack blog via Google search: 4: Admin
      Sees NeoTrack ad or referral: 3: Admin
    section Consideration
      Visits neotrack.ai: 4: Admin
      Requests demo via contact form: 4: Admin
      Receives sales call/visit: 5: Sales
      Compares with 2-3 competitors: 3: Admin
    section Decision
      Price negotiation: 3: Admin, Sales
      Management committee approval: 2: Admin
      Contract signing: 4: Admin, Sales
    section Onboarding
      Hardware installation in buses: 3: Field Team
      RFID card issuance to students: 3: Field Team
      Admin dashboard training: 4: Admin
      Parent app rollout: 3: Parents
    section Usage
      Daily tracking and monitoring: 5: Parents, Admin
      Attendance reports: 4: Admin
      Emergency alerts: 5: Parents
      Route optimization: 4: Admin
    section Retention
      Annual renewal: 4: Admin
      Feature upgrades: 3: Admin
      Support tickets: 3: Admin
      Referral to other schools: 5: Admin
```

---

## 2.6 User Personas

### Persona 1: School Transport Administrator (Primary Buyer)

| Attribute | Detail |
|-----------|--------|
| **Name Archetype** | Rajesh Kumar, Transport In-charge |
| **Age** | 35-55 |
| **Tech Savvy** | Low to Medium |
| **Goals** | Reduce parent complaints, ensure student safety, comply with regulations, optimize fleet costs |
| **Frustrations** | Manual tracking via phone calls, parents complaining about late buses, driver accountability issues, fuel pilferage |
| **Decision Power** | Recommends, but principal/management committee decides |
| **Key Metrics** | Number of complaints, fuel cost, fleet utilization, accident rate |

### Persona 2: Parent (Primary User)

| Attribute | Detail |
|-----------|--------|
| **Name Archetype** | Priya Sharma, Working Mother |
| **Age** | 28-45 |
| **Tech Savvy** | Medium (smartphone user) |
| **Goals** | Know child is safe, don't waste time waiting for bus, be alerted of any issues |
| **Frustrations** | Not knowing where the bus is, child left at wrong stop, delayed buses, no communication from school |
| **Decision Power** | Influences school to adopt tracking, but does not directly purchase |
| **Key Metrics** | Bus arrival accuracy, notification reliability, app usability |

### Persona 3: School Bus Driver

| Attribute | Detail |
|-----------|--------|
| **Name Archetype** | Murugan, School Bus Driver |
| **Age** | 30-55 |
| **Tech Savvy** | Very Low |
| **Goals** | Complete routes on time, avoid getting blamed for delays, minimal tech hassle |
| **Frustrations** | Being tracked feels intrusive, RFID/tablet systems are confusing, battery dies on devices |
| **Decision Power** | None — must comply with school's chosen system |
| **Key Metrics** | Route completion time, safety violations, attendance marking success rate |

### Persona 4: School Principal / Management

| Attribute | Detail |
|-----------|--------|
| **Name Archetype** | Dr. Meenakshi Iyer, School Director |
| **Age** | 45-65 |
| **Tech Savvy** | Low |
| **Goals** | School reputation, parent satisfaction, regulatory compliance, cost control |
| **Frustrations** | Transport incidents make news, parents threatening to withdraw, insurance complications |
| **Decision Power** | Final approval authority |
| **Key Metrics** | Parent satisfaction scores, incident count, compliance status, ROI |

### Persona 5: Corporate HR / Admin (Employee Transport)

| Attribute | Detail |
|-----------|--------|
| **Name Archetype** | Anitha Venkatesh, HR Manager at IT company |
| **Age** | 30-45 |
| **Tech Savvy** | Medium to High |
| **Goals** | Ensure employee safety (especially women), reduce transport complaints, optimize costs, SLA compliance |
| **Frustrations** | Cab no-shows, employees complaining about late pickups, vendor accountability, shift management complexity |
| **Decision Power** | Recommends solution, procurement team negotiates |
| **Key Metrics** | SLA compliance %, employee satisfaction, cost per employee trip, incident count |

---

## 2.7 Market Segmentation

```
┌────────────────────────────────────────────────────────────────────────┐
│                     MARKET SEGMENTATION                               │
├────────────────┬──────────────┬──────────────────┬────────────────────┤
│    Segment     │  Size (India)│  NeoTrack Focus  │  Opportunity       │
├────────────────┼──────────────┼──────────────────┼────────────────────┤
│ Premium K-12   │ ~30,000      │ PRIMARY ✅       │ HIGH - willing     │
│ (CBSE/ICSE/IB) │ schools      │ 650 served       │ to pay premium     │
├────────────────┼──────────────┼──────────────────┼────────────────────┤
│ Government     │ ~1,100,000   │ NOT SERVED ❌    │ VERY HIGH -        │
│ Schools        │ schools      │                  │ govt contracts     │
├────────────────┼──────────────┼──────────────────┼────────────────────┤
│ Budget Private │ ~300,000     │ PARTIALLY ⚠️     │ MEDIUM - price     │
│ Schools        │ schools      │                  │ sensitive          │
├────────────────┼──────────────┼──────────────────┼────────────────────┤
│ Corporate      │ ~50,000      │ GROWING 📈       │ HIGH - higher      │
│ Employee       │ companies    │                  │ ARPU               │
│ Transport      │              │                  │                    │
├────────────────┼──────────────┼──────────────────┼────────────────────┤
│ Delivery &     │ ~200,000     │ EMERGING 🌱      │ HIGH - NeoWings    │
│ Logistics      │ companies    │ (NeoWings)       │ but undeveloped    │
├────────────────┼──────────────┼──────────────────┼────────────────────┤
│ International  │ GCC, Nepal   │ PARTNERS 🤝      │ VERY HIGH -        │
│ Schools        │ SEA, Africa  │                  │ premium pricing    │
└────────────────┴──────────────┴──────────────────┴────────────────────┘
```

---

## 2.8 Growth Strategy Analysis

`[INFERENCE]` `Confidence: HIGH` — Based on observable patterns:

### 2.8.1 Current Growth Levers
1. **SEO-driven content marketing** — 50+ blog posts targeting school bus tracking keywords
2. **Word-of-mouth** — Schools referencing each other within school networks
3. **Channel partners** — Qatar and Nepal partners for international reach
4. **Free hardware** — Eliminates capex barrier for schools
5. **Demo-driven sales** — Contact page prominently features demo requests

### 2.8.2 Growth Limitations
1. **Field-heavy sales model** — Requires physical demos and installations
2. **No self-serve onboarding** — Cannot scale without sales team
3. **No pricing transparency** — Requires contact for pricing, creates friction
4. **Limited social proof** — No customer case studies or testimonials visible
5. **No freemium tier** — All-or-nothing adoption

### 2.8.3 Content Marketing Analysis
`[FACT]` — NeoTrack publishes regular blog content. Analysis of their post sitemap reveals:

| Year | Post Count | Topics |
|------|-----------|--------|
| 2023 | 5 | Safety, GPS technology, AI in sports (off-topic) |
| 2024 | 10 | Benefits of tracking, AI transformation, RFID revolution, cost reduction |
| 2025 | 15 | Route optimization, attendance systems, monitoring guides, AIS-140 compliance |
| 2026 (Jan-Jun) | 12 | Employee transport, CCTV systems, best tracking comparisons |

> **Startup Opportunity:** NeoTrack's content is purely SEO-focused (long-tail keywords). There's no technical blog, no engineering posts, no API documentation, no developer relations. A competitor could dominate the developer/integrator audience with technical content and open APIs.

---

## 2.9 Competitive Positioning Map

```
                    HIGH PRICE
                        │
                        │
           LocoNav •    │    • Fleetx
                        │
                        │
    BASIC ──────────────┼──────────────── ADVANCED
    FEATURES            │            FEATURES
                        │
          TrackoBit •   │   • NeoTrack
                        │
        TrackSchoolBus •│
                        │
                    LOW PRICE
```

`[INFERENCE]` `Confidence: MEDIUM` — NeoTrack positions itself in the mid-to-low price range with relatively advanced features. Their "free hardware" model specifically targets the low-to-mid price segment while offering above-average features (RFID + GPS + CCTV + AI).

---

## 2.10 Unique Selling Proposition (USP) Analysis

NeoTrack's stated USPs from the website:

| USP | Analysis | Defensibility |
|-----|----------|---------------|
| **Free GPS Hardware** | Reduces adoption barrier; standard in industry now | LOW — most competitors offer this |
| **Route-learning based tracking (no geofencing)** | Genuinely unique approach | MEDIUM — can be replicated |
| **AI-Driven Route Optimization** | Claims AI but depth unclear | LOW — commodity feature |
| **650+ School Trust** | Social proof, but small vs. market size | MEDIUM — takes time to build |
| **Multi-language Support** | Important for India's diverse market | LOW — easily replicable |
| **GenAI Integrated Dashboards** | Modern, but likely thin integration | LOW — any competitor can integrate LLMs |
| **Automotive-grade CCTV** | True hardware differentiator | MEDIUM — requires hardware expertise |

> **CTO Note:** NeoTrack's most defensible USP is their "route-learning based tracking" which eliminates the need for geofencing configuration. This is a genuinely clever approach — instead of manually defining zones, the system learns the route pattern from historical GPS data and detects deviations. A competitor should replicate and improve this with ML-based anomaly detection.

---

## 2.11 Social Media & Digital Presence

| Platform | URL | Activity Level |
|----------|-----|---------------|
| **Website** | https://neotrack.ai | Active, regularly updated |
| **Instagram** | @neotrack.ai | `[FACT]` — Listed on website |
| **Facebook** | /neotrackweb | `[FACT]` — Listed on website |
| **LinkedIn** | /company/neotrack | `[FACT]` — Listed on website |
| **Twitter/X** | @neotrackweb | `[FACT]` — Listed on website (redirects to login) |
| **YouTube** | UCfkOXZPhdoBdU0ZvnRwmTVg | `[FACT]` — Listed on website, has product video |
| **Crunchbase** | Not found | Not publicly available |
| **GitHub** | Not found | Not publicly available |
| **Medium** | Not found | Not publicly available |

### YouTube Analysis
`[FACT]` — The homepage links to a YouTube video: https://youtu.be/Kqor8IBRVHM — a product demo video for NeoTrack.

> **Startup Opportunity:** NeoTrack has minimal YouTube presence despite video being the most effective medium for school transport demos. A competitor creating regular video content (product walkthroughs, safety tips, parent testimonials, driver training) would dominate this channel.

---

## 2.12 Hiring & Team Composition

`[FACT]` — From the careers page:
- Team size: 70+ employees
- Culture emphasis: Agility, innovation, work-life balance
- HR contact: hr@neotrack.ai (redirects to hr@neotrackweb.com)
- No specific job listings were visible on the careers page at time of analysis

`[INFERENCE]` `Confidence: MEDIUM` — Based on career postings found on external job platforms:

| Function | Estimated Headcount | Skills Sought |
|----------|-------------------|--------------|
| **Engineering** | 25-30 | PHP, CodeIgniter, HTML5, CSS3, JavaScript, jQuery, Java (advantage) |
| **Sales & Business Development** | 15-20 | Field sales, school relationships |
| **Field Operations** | 10-15 | Installation, hardware support, driver training |
| **Customer Support** | 5-10 | Phone/email support, troubleshooting |
| **Management & Admin** | 5-10 | Finance, HR, operations |
| **Product & Design** | 3-5 | UI/UX, product management |

> **Engineering Note:** The technology skills they seek (PHP, CodeIgniter, jQuery) confirm a legacy technology stack. Notably absent: React/Vue/Angular, Python, Go, Kubernetes, AWS/GCP, TypeScript, GraphQL. This validates the opportunity for a modern technology competitor.

---

## 2.13 Future Opportunities Analysis

| Opportunity | Market Size | NeoTrack's Current Play | Competitor Opportunity |
|-------------|------------|------------------------|----------------------|
| **Government School Digitization** | ₹5,000+ Cr | Not serving | Massive — requires compliance, scale, and government relationships |
| **EdTech Integration** | Growing | Not integrated | Build APIs for Byju's, Vedantu, school ERPs |
| **Electric Vehicle Monitoring** | Emerging | Not serving | Battery analytics, range prediction, charging optimization |
| **Insurance Integration** | ₹100+ Cr | Not serving | Driver behavior data → insurance premium reduction |
| **Smart City Projects** | ₹1,000+ Cr | Not serving | Government transport management contracts |
| **Logistics & Delivery** | ₹10,000+ Cr | NeoWings (early) | Full last-mile delivery optimization |
| **International Schools (MENA)** | $500M+ | Qatar partner | Direct sales presence in UAE, KSA |
| **White-label Platform** | Significant | Not offered | Offer platform-as-a-service to other tracking companies |

---

> **Final CTO Note for Section 2:** NeoTrack is a solid, bootstrapped business that has achieved product-market fit in the Indian school transport vertical. However, their growth is constrained by their technology stack, sales model, and capital limitations. A well-funded competitor with modern technology, a product-led growth strategy, and a platform approach could capture significant market share within 18-24 months.

> **Final Business Note:** The most underappreciated insight is the **employee transport segment**. While schools are NeoTrack's bread and butter, the employee transport market has 5-10x higher ARPU per customer and longer contract durations. A competitor should build a unified platform but lead go-to-market with the enterprise segment for faster revenue growth.
