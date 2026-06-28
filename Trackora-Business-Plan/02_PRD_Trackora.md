# Product Requirements Document (PRD)
**Project Name:** Trackora
**Target Platform:** Web (Admin Dashboard), Android & iOS (Parent/Driver/Admin Apps)
**Version:** 2.0 (MVP+)
**Status:** Draft
**Classification:** CONFIDENTIAL — Internal Use Only

---

## 1. Product Vision & Strategy

### 1.1 Vision Statement
To build the most reliable, cloud-native, AI-first transport safety platform in India — starting with schools in Odisha — that eliminates the anxiety parents feel every morning and gives school administrators complete control with zero technical friction.

### 1.2 Strategic Pillars
| Pillar | Description | Measured By |
|--------|-------------|-------------|
| **Absolute Reliability** | Parents trust Trackora like they trust oxygen — it just works | App uptime >99.9%, GPS latency <2s, notification delivery >99.5% |
| **Zero-Friction Onboarding** | A school can go from signup to first bus tracking in 48 hours | Time-to-first-track, self-serve completion rate |
| **Safety-First Innovation** | Not just GPS — we detect danger before parents know it exists | Emergency SOS response time, anomaly detection accuracy |
| **Vernacular for All** | Parents in Odisha don't need English to know their child is safe | Language adoption rate, support ticket language breakdown |

### 1.3 Competitive Positioning
Trackora competes on **trust + technology** — not on price. We charge more than TrackSchoolBus or TrackoBit because we deliver:
- Real-time <2s GPS latency (vs. their 5-10s)
- RFID whitelisting (they don't have it)
- Rapid-Tap Emergency SOS (patent-pending, they don't have it)
- 99.9% uptime SLA (they can't offer it)
- Odia/Hindi/English vernacular (they offer only English/Hindi)
- Local same-day hardware replacement (they take 4-7 days)

---

## 2. User Personas & Journey Maps

### 2.1 Detailed Personas

#### Persona 1: School Transport Manager (Primary Buyer & Admin User)
| Attribute | Detail |
|-----------|--------|
| **Name Archetype** | Rajesh Mohapatra, Transport In-charge at DAV Bhubaneswar |
| **Age** | 38-55 |
| **Education** | Graduate, limited tech familiarity |
| **Tech Used Daily** | WhatsApp, phone calls, maybe a school ERP |
| **Goals** | Reduce parent complaints (especially "where is the bus?" calls), ensure zero safety incidents, optimize fuel spend, keep RTO off his back |
| **Frustrations** | Drivers not answering phones, parents calling 20x/day, buses running late with no visibility, manual attendance sheets |
| **Decision Power** | Recommends to Principal; budget approval from management committee |
| **Key Metrics** | Parent complaints/week, fuel cost/bus/month, on-time arrival %, AIS-140 compliance status |
| **Would Pay For** | A quiet phone — if the system works, parents stop calling |
| **Tech Adoption Barrier** | Medium — needs hand-holding for first 2 weeks, then becomes dependent on dashboard |

#### Persona 2: Parent (Daily Active User — 2x per day)
| Attribute | Detail |
|-----------|--------|
| **Name Archetype** | Priya Behera, Working Mother, KIIT Square to Infocity |
| **Age** | 28-40 |
| **Tech Savvy** | Medium-High (smartphone, WhatsApp, occasional Paytm/Uber) |
| **Anxiety Trigger** | Bus doesn't arrive at expected time → no information → assume worst |
| **Goals** | See bus live on map. Know exactly when to send child to stop (not 5 min early, not 5 min late). Get alerted if anything unusual happens. |
| **Frustrations** | "Bus is coming" — vague WhatsApp messages that are wrong. Standing in Odisha heat/rain for 20 minutes. Child left at wrong stop stories from other schools. |
| **Decision Power** | Influences school adoption (parents demand tracking) |
| **Key App Usage Pattern** | Morning: Check bus ETA → Send child to stop → Wait for RFID board notification. Evening: Wait for RFID deboard notification → Go to stop |
| **NPS Driver** | Notification reliability above all else. If one alert misses, confidence drops 50%. |

#### Persona 3: School Bus Driver (Frontline User — App Must Be Foolproof)
| Attribute | Detail |
|-----------|--------|
| **Name Archetype** | Santosh Nayak, Driver for 15 years |
| **Age** | 30-55 |
| **Education** | 8th-10th standard |
| **Tech Savvy** | Low (feature phone or basic smartphone) |
| **Language Comfort** | Odia (primary), Limited Hindi, No English |
| **Goals** | Complete route without trouble. Don't get blamed for delays. Keep job. |
| **Frustrations** | System that distracts from driving. Complicated app that requires reading English. Phone battery dies. Parents stopping bus to ask "why late?". |
| **App Requirements** | Zero reading when driving (big green START button, big red END button, voice prompts in Odia). Everything must work with gloves. Touch targets must be 48dp+. |
| **Key Insight** | If the driver finds the app annoying, they will ignore it and the entire system fails. Driver UX is the most critical UX in the product. |

#### Persona 4: School Bus Attendant/Caretaker
| Attribute | Detail |
|-----------|--------|
| **Name Archetype** | Mami Behera, Bus Auntie — responsible for students during commute |
| **Age** | 25-50 |
| **Tech Savvy** | Very Low (may not have smartphone) |
| **Critical Task** | Ensure students board/deboard correctly. RFID scan management |
| **Pain Point** | Students forget cards. Parents waiting at wrong stops. Count verification |
| **Solution** | RF ID scanner is automatic (no app needed). Attendant has simple "Mark Absent" override button + student roster |

#### Persona 5: School Principal / Director (Economic Buyer)
| Attribute | Detail |
|-----------|--------|
| **Name Archetype** | Dr. Aparajita Mishra, Principal, DPS Bhubaneswar |
| **Age** | 45-62 |
| **Decision Drivers** | Parent satisfaction, school reputation, regulatory compliance, cost control |
| **Key Concern** | "If a safety incident happens on my bus, it makes the front page. Can this system prevent that?" |
| **Purchase Friction** | ₹15-20/month/student extra? Add ₹50/month/bus? Or ₹12k/year/bus? She needs ROI narrative. |
| **ROI Trigger** | Reduced parent complaints (her time), reduced fuel cost (₹15K/bus/year savings), compliance (no RTO issues), parent satisfaction (enrollment retention) |

#### Persona 6: Corporate HR/Admin (Employee Transport Buyer)
| Attribute | Detail |
|-----------|--------|
| **Name Archetype** | Sumitra Patnaik, HR Manager, Infocity Bhubaneswar |
| **Age** | 30-45 |
| **Responsibility** | Employee cab/shuttle management for 500+ employees |
| **Critical Needs** | Women safety (SOS + live tracking + driver verification). SLA compliance (on-time pickup). Roster management for night shifts. Audit trail for POSH compliance. |
| **Willing to Pay** | ₹2,000-3,000/vehicle/month (enterprise budget) |
| **Key Metric** | Employee satisfaction with transport, SLA %, incident count |

### 2.2 User Journey Maps

**Parent Morning Journey:**
```
Time    | Action                                        | App State
07:15   | Wake up, check phone                         | App shows bus at depot, status "Preparing"
07:20   | Get child ready                              | —
07:28   | Push notification: "Bus started from school" | Status → "On Route", ETA → 25 min
07:35   | Push notification: "Bus arriving in 10 min"  | ETA countdown visible on app
07:40   | Child goes to stop with RFID card            | —
07:43   | Push notification: "Child boarded ✓"         | Photo (if enabled) + stop location
07:45   | Parent leaves for work                        | App shows bus en route to school
08:15   | Push notification: "Child reached school ✓"  | Status → "Dropped safely"
```

**Transport Manager Workday:**
```
08:00   | Dashboard login → All buses status OK       | Green/green/green across fleet
08:15   | Alert popup: Bus 7 running 12 min late       | Route deviation analysis shows traffic jam
08:16   | Send push to parents on Bus 7: "Delayed due to traffic, ETA updated" | Automated message via 1 tap
08:30   | RFID attendance auto-report generated        | Child A → Boarded 07:42, Child B → Missed (leave applied)
09:00   | Weekly route optimization report              | Suggest route change saving 8 km/day = ₹500/month saved
12:00   | Driver behavior scorecard review              | Driver X (92/100), Driver Y (67/100) — Y needs retraining
```

---

## 3. Feature Catalog — MVP (Phase 1: Month 1-6)

All P0 and P1 features must ship by Month 6 (Beta Launch).

### 3.1 Hardware Integration Layer (P0)

| ID | Feature | Priority | Description | Acceptance Criteria |
|----|---------|----------|-------------|-------------------|
| H-01 | **AIS-140 GPS Protocol** | P0 | Support standard AIS-140 protocol over TCP/MQTT. Parse IMEI-1234513567890097,DATE:280626,TIME:150000, LAT:20.2960N,LON:85.8245E, etc. | 3 OEM device types parse correctly; <1% parse error rate |
| H-02 | **Multi-OEM Support** | P0 | Abstract device protocol behind a common interface. Support Quectel, Teltonika, Jimi IoT initially | Adding new OEM takes <2 dev-days |
| H-03 | **UHF RFID Reader Integration** | P0 | RS232/RS485 to GPS tracker. Read EPC Gen2 tags. Handle 50+ tags simultaneously at bus entry | 99.9% read rate at normal boarding speed; range 1-3m |
| H-04 | **Bus-Specific RFID Whitelisting** | P0 | Reader validates against cloud-synced whitelist. Rejects unregistered students. Configurable via admin dashboard | Undefined tag = nologin + localaudio buzz |
| H-05 | **Rapid-Tap Emergency SOS** | P0 | 5 RFID taps within 5 seconds by any assigned student card → emergency payload sent immediately | Alert reaches server <3 seconds from 5th tap |
| H-06 | **Offline GPS Caching** | P0 | Buffer GPS data to flash when cellular unavailable. Bulk upload on reconnect. Minimum 24-hour cache capacity | Zero data loss during 4-hour network outage |
| H-07 | **SOS Hardware Button** | P0 | Physical panic button in bus (driver + optional rear). Trigger independent of cellular status (SMS fallback) | SOS sent within 5 seconds of button press |
| H-08 | **Tamper Detection** | P0 | Accelerometer + enclosure sensor. Alert if device disconnected, moved, or opened | Alert generated <30 seconds from tamper event |
| H-09 | **OTA Firmware Updates** | P1 | Signed firmware, A/B partition scheme, staged rollout (1%→10%→50%→100%), automatic rollback on failure | 95%+ fleet updated within 24 hours of release |
| H-10 | **CAN Bus/OBD-II (Optional)** | P2 | Fuel level, engine RPM, battery voltage, odometer reading for premium fleet customers | ±5% accuracy on fuel level |

### 3.2 IoT Ingestion & Backend Platform (P0)

| ID | Feature | Priority | Description |
|----|---------|----------|-------------|
| I-01 | **MQTT Broker (EMQX)** | P0 | Clustered broker handling all device connections. TLS 1.3 required. Client certificate authentication. 100K+ concurrent connections capable |
| I-02 | **TCP Gateway for Legacy Devices** | P0 | Raw TCP → protocol parser → normalized internal event → Kafka. Handle devices that don't support MQTT |
| I-03 | **GPS Ingestion Service (Go)** | P0 | Kafka consumer that processes GPS events at 20K/sec. Validates, normalizes, enriches (reverse geocode, geofence check). Writes to TimescaleDB |
| I-04 | **Event Streaming (Kafka)** | P0 | Every GPS ping, RFID scan, alert is an event. Topics: gps-events, rfid-events, alert-events, device-status, notification-commands |
| I-05 | **Real-Time Position Cache (Redis GEO)** | P0 | Every GPS update written to Redis GEO. Sub-millisecond lookups for live tracking. TTL: 300 seconds |
| I-06 | **Device Authentication** | P0 | Per-device X.509 certificates (mutual TLS). Secure element for key storage. Certificate rotation API |

### 3.3 Alert Engine (P0)

| ID | Feature | Priority | Description | Thresholds |
|----|---------|----------|-------------|------------|
| A-01 | **Overspeeding Alert** | P0 | Configurable speed limits per road type/school zone. Multi-level: Warning → Critical | >60 km/h warning, >80 km/h critical, school zone >30 km/h instant alert |
| A-02 | **Route Deviation Alert** | P0 | Compare GPS position against learned route corridor (50m buffer). Alert if bus leaves corridor for >200m | >200m off route for >30 seconds |
| A-03 | **Geofence Violation** | P0 | Entry/exit alerts for school zone, depot, restricted areas | Configurable per stop; 100m radius default |
| A-04 | **SOS Alert (Rapid-Tap + Button)** | P0 | Highest priority. Multi-channel broadcast: In-app → Admi n → Parents → WhatsApp → SMS → Police (Phase 2) | Within 3 seconds of event |
| A-05 | **Tamper Alert** | P0 | Device disconnect, power loss, enclosure opened, accelerometer anomaly | — |
| A-06 | **Harsh Event Detection** | P1 | Harsh braking (>0.5g deceleration), harsh acceleration (>0.4g), harsh cornering (>0.4g lateral) | Configurable g-force thresholds |
| A-07 | **Device Offline Detection** | P0 | Detect if device stops reporting for >5 minutes. Escalate: 5 min → email, 15 min → SMS, 30 min → phone call | — |
| A-08 | **Wrong Stop Detection** | P0 | If RFID deboard event occurs at wrong stop (vs. expected route map), flag as potential danger | Immediate parent + admin alert |
| A-09 | **Rapid-Tap False Positive Filtering** | P1 | Require minimum 2 unique card taps within 5s window (or same card tapped 5 times) to reduce false alarms | — |

### 3.4 Admin Dashboard (Web — React + TypeScript) (P0)

| ID | Feature | Priority | Description |
|----|---------|----------|-------------|
| D-01 | **Live Map View** | P0 | Full-screen map (Mapbox/MapLibre) with all vehicles. Color-coded: Green (moving), Yellow (idling), Red (offline), Purple (alert). Vehicle clustering at zoom-out |
| D-02 | **Fleet Status Widgets** | P0 | Cards: Active/Idle/Offline count, today's alerts, attendance %, on-time performance |
| D-03 | **Vehicle Detail Panel** | P0 | Click vehicle → slide-out panel: driver name, speed, heading, last update, route progress, recent alerts, RFID count |
| D-04 | **Route Builder** | P0 | Drag-and-drop on map to create routes with ordered stops. Auto-suggest stops from student addresses. Road-aware routing |
| D-05 | **Stop Management** | P0 | CRUD for stops with lat/lng, address, radius, estimated arrival offset |
| D-06 | **Student Roster CSV Import** | P0 | Bulk import with column mapping UI. Validate addresses → geocode → auto-assign to nearest stop. Duplicate detection |
| D-07 | **RFID Card Assignment** | P0 | Assign RFID UID to student. Bulk upload. Manual entry. Card status (active/inactive/lost) |
| D-08 | **Trip Management** | P0 | Create/schedule recurring trips (morning pickup, afternoon drop, custom). Start/End trip buttons with status tracking |
| D-09 | **Attendance Reports** | P0 | Daily attendance log (student × event), route-wise summary, student-wise history. Export to CSV/PDF |
| D-10 | **Alert Feed** | P0 | Real-time scrolling feed of all alerts. Filter by severity, type, vehicle, date. Acknowledge/Resolve actions |
| D-11 | **Trip History Playback** | P1 | Animated map replay of any completed trip with speed graph, time slider, event markers (RFID scans, alerts) |
| D-12 | **Alert Rules Configuration** | P1 | Per-school/per-route/per-vehicle alert thresholds. Customizable speed limits, geofence polygons |
| D-13 | **Notification Management** | P0 | Broadcast emergency messages to parents (SMS/Push). View delivery status (sent/delivered/failed). Templates |
| D-14 | **User Management** | P0 | RBAC: Super Admin, Org Admin, Transport Manager, Driver, Parent (auto-created). Invite via email/WhatsApp |
| D-15 | **Multi-School Dashboard** | P1 | For school chains: aggregate view across all campuses. Cross-school analytics |
| D-16 | **Audit Log** | P0 | Immutable log of all user actions (create, update, delete, login). Entity type, old/new values, timestamp, IP, user agent |
| D-17 | **Device Management** | P0 | Register device → assign to vehicle → firmware version → last heartbeat → online/offline status → OTA trigger |
| D-18 | **Notification Preferences** | P1 | Per-user channel preferences (push/SMS/WhatsApp/email). Quiet hours. Parent notification types |

### 3.5 Parent App (Flutter — Android + iOS) (P0)

| ID | Feature | Priority | Description | Tech Notes |
|----|---------|----------|-------------|------------|
| P-01 | **Live Bus Tracking Map** | P0 | Real-time bus location on map. Animated smooth movement (interpolated positions). Bus icon rotates with heading | WebSocket for real-time; Mapbox/MapLibre GL |
| P-02 | **ETA Countdown** | P0 | "Bus arrives in 12 min" — live countdown updated every 5 seconds. Based on ML ETA model | Redis cache read; fallback to speed-based estimation |
| P-03 | **Multi-Lingual UI** | P0 | Odia, Hindi, English toggle. Full app translation, not just splash text. Remembered per device | Flutter i18n; ODIA locale tested |
| P-04 | **Push Notifications** | P0 | Bus started, 10-min proximity, child boarded, child deboarded, reached school, emergency alerts, delay alerts | FCM + APNs; delivery tracking |
| P-05 | **Emergency SOS Notification** | P0 | Full-screen alert on Rapid-Tap trigger. "⚠️ EMERGENCY: Child's bus reported danger at [location]. Live tracking link below" | Highest priority notification channel; bypasses silent/DND |
| P-06 | **Leave Request** | P0 | Mark child as absent for the day → bus doesn't wait. Support recurring (weekly class, vacation) | One-tap; cached offline |
| P-07 | **Child Profile** | P0 | Name, class, photo, RFID card assigned, blood group, emergency contact, route assignment |
| P-08 | **Attendance History** | P1 | Daily board/deboard records for past 90 days. Calendar view |
| P-09 | **Multi-Child Support** | P0 | Parents with >1 child see all children's buses simultaneously |
| P-10 | **Offline Mode** | P1 | Cached last-known bus position, 7-day trip schedule, cached student profile. Offline indicator banner | SQLite/Hive local DB |
| P-11 | **App Notifications Center** | P1 | Historical push notification list with read/unread status |
| P-12 | **Driver/Vehicle Details** | P1 | See driver name, photo, rating, vehicle registration number from parent app |
| P-13 | **Photo-Verified Handover (Optional)** | P2 | Caretaker can take parent photo at pickup for verification. Parent sees photo in app |
| P-14 | **Widget (iOS + Android)** | P2 | Home screen widget showing bus ETA and status without opening app |
| P-15 | **Biometric App Lock** | P1 | Fingerprint/face unlock to open app. Optional for privacy-conscious parents |

### 3.6 Driver/Attendant App (Flutter — Android-only for MVP) (P0)

| ID | Feature | Priority | Description | Design Notes |
|----|---------|----------|-------------|--------------|
| DR-01 | **Trip Start/End** | P0 | Big green "Start Trip" button. Once started, route displayed on map with turn-by-turn in Odia. Big red "End Trip" button. Voice confirmation | Glove-friendly targets >48dp; voice feedback in Odia |
| DR-02 | **Route Display** | P0 | Full-screen map showing route polyline with numbered stops. Current stop highlighted. Next stop with ETA. Progress bar | No interaction needed while driving. Auto-advances |
| DR-03 | **Student Manifest** | P0 | List of students for current stop with photos. Boarded/Not Boarded status. Running count: "12/15 boarded" | Large photo thumbnails; A-Z sort |
| DR-04 | **Manual Attendance Override** | P0 | Tap "Mark Boarded" if student forgot RFID card. Requires reason: "Forgot card", "Absent", "Other" | Audit logged; flags for admin review |
| DR-05 | **SOS/Breakdown Button** | P0 | Big red button (Easy to find, hard to press accidentally). Confirm dialog. Triggers same alert pipeline as device SOS | 2-step confirmation; sends GPS + driver info + timestamp |
| DR-06 | **Emergency SOS from Student RFID** | P0 | Notify driver when Rapid-Tap SOS triggered by student. Driver can confirm "All OK" or trigger additional alert | Distinguishable from standard SOS |
| DR-07 | **Navigation Guidance** | P1 | Turn-by-turn voice navigation in Odia. Optimized route. Real-time traffic awareness | Google Maps/Waze intent fallback |
| DR-08 | **Odia Voice Prompts** | P0 | "Trip started", "Stop A approaching", "Student count: 15 boarded", "Navigation: turn left in 200m" | TTS engine with Odia support |
| DR-09 | **Offline Trip Mode** | P1 | Entire route + manifest cached offline. Attendance records stored locally, synced when connectivity returns | — |
| DR-10 | **Breakdown Flow** | P1 | After SOS breakdown: alternate vehicle dispatch, estimated wait time, parent notification (automated) | — |

### 3.7 Notification Engine (P0)

| ID | Feature | Priority | Channel | Description |
|----|---------|----------|---------|-------------|
| N-01 | **Bus Started** | P0 | Push | Automated when driver starts trip |
| N-02 | **10-Min Proximity Alert** | P0 | Push + SMS | When bus is within configurable distance/time from stop. SMS fallback for parents without app |
| N-03 | **Child Boarded/De-boarded** | P0 | Push + SMS | RFID scan event. Includes stop name, timestamp |
| N-04 | **Emergency SOS Broadcast** | P0 | Push + SMS + WhatsApp | Highest priority. Critical channel bypass. Includes live tracking link + "last known" map snapshot |
| N-05 | **Delay Alert** | P0 | Push + SMS | Auto-detect if bus arrival > configurable threshold (default 10 min). Updated ETA |
| N-06 | **Admin Broadcast** | P0 | Push + SMS | School-initiated emergency messages. Pre-templated: "Holiday", "Early dismissal", "Route change" |
| N-07 | **Daily Trip Summary** | P1 | Push | End-of-day: "Child's today: Boarded 07:42, Reached 08:15, Return boarded 14:05, Dropped 14:35" |
| N-08 | **Attendance Missed** | P0 | Push | If child not boarded within 5 min of bus arrival at stop → alert parent |
| N-09 | **Device Offline** | P1 | Email + SMS (admin only) | Device not reporting >5 min. Escalation chain |

### 3.8 Enterprise (Employee) Transport Module (P1 — Phase 1 Extension, Phase 2 Full)

| ID | Feature | Priority | Description |
|----|---------|----------|-------------|
| ET-01 | **Roster & Shift Management** | P1 | Import shift schedules from Excel/API. Auto-assign employees to vehicles based on shift timing + location clustering |
| ET-02 | **Trip Scheduling** | P1 | Generate daily trip plans from roster. Handle multi-shift, multi-route. Recurring patterns |
| ET-03 | **Employee App** | P1 | Live tracking of assigned vehicle, ETA, push notifications, SOS. Similar UX to parent app |
| ET-04 | **OTP Boarding Verification** | P1 | Employee shows OTP (generated in app) to driver for boarding. Prevents unauthorized riders |
| ET-05 | **Women Safety Features** | P1 | Night shift SOS escalation, live tracking with ETA sharing to emergency contacts, driver verification before boarding |
| ET-06 | **HRMS Integration** | P2 | SAP SuccessFactors, Zoho People, Keka, greytHR API integration for roster sync |
| ET-07 | **Vendor Fleet Management** | P1 | Multi-vendor bus operators. Trip-level vendor assignment. Invoice generation from completed trips |

---

## 4. Technical Architecture

### 4.1 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                          TRACKORA SYSTEM ARCHITECTURE                        │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  CLIENT LAYER                                                               │
│  ├── Admin Dashboard: React 19 + TypeScript + Vite + Zustand               │
│  ├── Parent/Driver/Admin App: Flutter 3.x + Riverpod                       │
│  └── Marketing/Blog Site: Next.js + TailwindCSS                            │
│                                                                             │
│  EDGE / CDN                                                                 │
│  ├── Cloudflare CDN (static assets, API caching)                            │
│  ├── Cloudflare WAF (OWASP rules, rate limiting, DDoS)                     │
│  └── Cloudflare Workers (API routing, auth validation at edge)             │
│                                                                             │
│  API GATEWAY                                                                │
│  ├── Kong API Gateway (or AWS API Gateway)                                  │
│  ├── Rate limiting: 100 req/min per user, 1000 req/min per org             │
│  ├── JWT validation at gateway level (fast reject)                         │
│  └── Request/response transformation, CORS management                      │
│                                                                             │
│  APPLICATION SERVICES (Kubernetes / AWS EKS)                               │
│  ├── tracking-service       (Go)  — GPS ingestion, position cache          │
│  ├── alert-engine           (Go)  — Rule evaluation, anomaly detection     │
│  ├── notification-service   (Node.js) — Multi-channel delivery             │
│  ├── user-service           (Python FastAPI) — Auth, RBAC, CRUD            │
│  ├── rfid-service           (Go)  — RFID event processing                  │
│  ├── route-service          (Python) — Route optimization, ML ETA          │
│  ├── fleet-service          (Node.js) — Vehicle/device management          │
│  ├── report-service         (Python) — Analytics, aggregation              │
│  ├── ai-service             (Python) — GenAI, predictive models            │
│  ├── video-service          (Go)  — CCTV ingestion, transcoding            │
│  └── auth-service           (Go)  — JWT, OAuth2, MFA, session mgmt        │
│                                                                             │
│  DATA LAYER                                                                 │
│  ├── PostgreSQL (RDS)       — Primary relational data (orgs, users, trips) │
│  ├── TimescaleDB (EC2/RDS)  — GPS time-series (billions of rows)           │
│  ├── PostGIS Extension      — Spatial queries (nearest police station)      │
│  ├── Redis (ElastiCache)    — Real-time positions, sessions, rate limits   │
│  ├── Kafka (MSK)            — Event streaming backbone                      │
│  ├── S3 / MinIO             — Video, backup, static assets                 │
│  ├── Elasticsearch / Loki   — Log aggregation, search                      │
│  └── ClickHouse (Phase 2)   — Columnar analytics for reports               │
│                                                                             │
│  IOT LAYER                                                                  │
│  ├── EMQX MQTT Broker       — Device connectivity, TLS, client certs       │
│  ├── TCP Gateway            — Legacy AIS-140 protocol parsing              │
│  ├── IoT Gateway (Go)       — Protocol translation, device auth, Kafka     │
│  └── GPS Trackers / RFID / MDVR / AI Dashcam  — Vehicle hardware           │
│                                                                             │
│  EXTERNAL SERVICES                                                          │
│  ├── Twilio (SMS, WhatsApp API)                                            │
│  ├── Firebase (FCM) / APNs (Push notifications)                            │
│  ├── Mapbox / Google Maps (Maps API, geocoding, directions)                │
│  ├── Google Workspace / SMTP (Email)                                       │
│  ├── OpenAI / Anthropic Claude (GenAI)                                     │
│  ├── OSRM / Valhalla (Routing engine)                                      │
│  └── (Phase 2) Police/SOS API, Insurance API, ONDC                         │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 4.2 Technology Stack Decision Record

| Component | Choice | Alternatives Considered | Why We Chose This |
|-----------|--------|------------------------|-------------------|
| **Backend (High-throughput)** | Go 1.24 | Rust, Java, Node.js | Best concurrency model for 100K+ GPS connections; fast compilation; excellent standard library |
| **Backend (Business/C RUD)** | Python FastAPI | Django, Flask, Node.js | Fastest development velocity; Pydantic validation; async support; massive ML/AI ecosystem |
| **Backend (Notifications)** | Node.js 22 + Express | Go, Python | I/O-bound workload; WebSocket libraries; mature Firebase/FCM SDKs |
| **Primary Database** | PostgreSQL 16 | MySQL, CockroachDB, Spanner | JSONB, CTEs, row-level security, PostGIS, MVCC, proven at scale |
| **Time-Series Database** | TimescaleDB 16 (on PostgreSQL) | InfluxDB, Prometheus, ClickHouse | PostgreSQL extension (no dual-DB ops), SQL interface, auto-partitioning, 90%+ compression |
| **Geospatial** | PostGIS | MongoDB geo, Algolia | SQL-based spatial queries, nearest-neighbor, ST_MakePoint indexes |
| **Cache / Real-Time** | Redis 7 | Memcached, Dragonfly | GEO data structures, pub/sub for real-time, sorted sets for leaderboards, Lua scripting |
| **Event Streaming** | Apache Kafka (MSK) | RabbitMQ, Redis Streams, Pulsar | Exactly-once semantics, replay capability, partition scaling, Kafka Connect ecosystem |
| **MQTT Broker** | EMQX 5.x | Mosquitto, HiveMQ, VerneMQ | Enterprise-grade clustering, rule engine, 10M+ concurrent connections, TLS + client certs |
| **Frontend** | React 19 + TypeScript | Vue 3, Svelte, Angular | Largest ecosystem, TanStack Table/Query, shadcn/ui, hiring pool, Next.js compatible |
| **Mobile** | Flutter 3.x + Dart | React Native, Kotlin Multiplatform | Single codebase iOS+Android, native performance, hot reload, excellent i18n support |
| **Infrastructure** | AWS (Mumbai) + Terraform | GCP, Azure, self-hosted | AWS Mumbai = lowest latency to Odisha; Terraform for IaC; EKS for K8s |
| **CI/CD** | GitHub Actions + ArgoCD | Jenkins, GitLab CI, CircleCI | Native GitHub integration; GitOps with ArgoCD; canary deployments |
| **Monitoring** | Grafana + Prometheus + Loki | Datadog, New Relic, SigNoz | Open-source, battle-tested, cost-effective at scale; Grafana OnCall |

### 4.3 API Architecture

**Design Principles:**
- RESTful at Level 2 (resources + verbs), moving to Level 3 (HATEOAS) for complex flows
- Versioned from Day 1: `/api/v1/`, `/api/v2/` etc.
- Consistent envelope: `{data, meta, errors}`
- Cursor-based pagination for all lists (no offset/limit)
- OpenAPI 3.1 spec published at `https://api.trackora.dev/docs`
- Rate limiting: 100 req/min/user, 1000 req/min/org, 10 req/min on bulk endpoints
- Idempotency keys on POST endpoints for retry safety

**Core API Endpoints:**

```
AUTH                   METHODS
├── /auth/login        POST   — Email + password
├── /auth/login/otp    POST   — Mobile OTP login
├── /auth/refresh      POST   — JWT refresh token rotation
├── /auth/logout       POST   — Revoke all tokens
├── /auth/me           GET    — Current user profile
├── /auth/mfa/enable   POST   — Setup TOTP MFA
└── /auth/mfa/verify   POST   — Verify MFA token

ORGANIZATIONS / SCHOOLS
├── /orgs               GET/POST
├── /orgs/:id           GET/PUT/DELETE
├── /orgs/multi-school  GET    — Chain admin view
└── /orgs/:id/stats     GET    — Fleet summary

USERS / STUDENTS / DRIVERS
├── /users              GET/POST (org-scoped)
├── /users/bulk-import  POST   — CSV/Excel with validation
├── /users/:id          GET/PUT/DELETE
├── /students           GET/POST
├── /students/:id/rfid  POST   — Assign RFID card
├── /drivers            GET/POST
├── /drivers/:id/score  GET    — Safety scorecard
└── /drivers/:id/report GET    — Trip history + behavior

VEHICLES / DEVICES
├── /vehicles             GET/POST
├── /vehicles/:id         GET/PUT/DELETE
├── /vehicles/:id/position GET   — Current live position
├── /vehicles/:id/history GET    — GPS log (date range)
├── /devices              GET/POST
├── /devices/:id/status   GET    — Device health + metrics
└── /devices/:id/firmware POST   — Trigger OTA update

TRACKING / REAL-TIME
├── /tracking/live            GET    — All vehicles (org-scoped)
├── /tracking/live/:vehicle   GET    — Single vehicle
├── /tracking/eta/:vehicle/:stop  GET  — ML-based ETA
├── /tracking/history/:vehicle    GET  — GPS with interpolation
├── WS /ws/tracking/:vehicle      WS  — Real-time position stream
├── WS /ws/alerts                 WS  — Real-time alert stream
└── WS /ws/dashboard              WS  — Dashboard metrics stream

ROUTES / TRIPS
├── /routes              GET/POST
├── /routes/:id/stops    GET/POST
├── /routes/optimize     POST   — AI route optimization
├── /trips               GET/POST
├── /trips/:id/start     POST
├── /trips/:id/end       POST
└── /trips/:id/attendance GET

ALERTS / NOTIFICATIONS
├── /alerts              GET    — Filterable (type, severity, vehicle)
├── /alerts/:id/ack      PUT    — Acknowledge alert
├── /alerts/:id/resolve  PUT    — Mark resolved
├── /alert-rules         GET/POST
├── /notifications       GET    — Per-user notification history
├── /notification-prefs  GET/PUT
└── /broadcast           POST   — Admin broadcast message

RFID / ATTENDANCE
├── /attendance          GET/POST
├── /attendance/summary  GET    — Daily/weekly aggregation
├── /attendance/report   GET    — Exportable
├── /rfid/whitelist/:vehicle  GET — Sync whitelist to device
└── /internal/rfid/event POST   — From IoT gateway (internal)

REPORTS / ANALYTICS / AI
├── /reports/fleet       GET
├── /reports/driver      GET/:id
├── /reports/safety      GET
├── /reports/attendance  GET
├── /ai/chat             POST   — GenAI natural language query
├── /ai/insights         GET    — Auto-generated insights
├── /ai/predict-eta      POST   — ML-based ETA prediction
└── /ai/anomalies        GET    — Detected anomalies (Phase 2)

WEBHOOKS
├── /webhooks            GET/POST
├── /webhooks/:id        PUT/DELETE
├── /webhooks/:id/test   POST
└── Events: alert.created, trip.started, attendance.boarded, etc.
```

### 4.4 Data Model (Core Entities)

```
ORGANIZATION
├── id: UUID (PK)
├── name, type (school|corporate|fleet), address, city, state
├── settings: JSONB (notification prefs, alert thresholds, branding)
├── is_active, created_at, updated_at
└── language: ARRAY[en|hi|or]

VEHICLE
├── id: UUID (PK), org_id (FK)
├── registration_number (unique), make, model, year, color
├── seating_capacity, fuel_type
├── insurance_expiry, fitness_expiry, permit_number
├── current_driver_id (FK — nullable)
├── tier (essential|professional|enterprise)
└── is_active, created_at

DEVICE
├── id: UUID (PK), org_id (FK), vehicle_id (FK)
├── device_type: gps_tracker|rfid_reader|mdvr|dashcam
├── serial_number, imei (unique), sim_number
├── firmware_version, hardware_version
├── certificate_serial (mTLS cert reference)
├── last_heartbeat, is_online, is_active
├── config: JSONB (reporting interval, alert thresholds, etc.)
└── installed_at, created_at

STUDENT
├── id: UUID (PK), org_id (FK), parent_id (FK), route_id (FK), stop_id (FK)
├── name, class_grade, section, roll_number, photo_url
├── blood_group, emergency_contact, medical_notes (encrypted)
├── pickup_address, pickup_lat, pickup_lng
├── drop_address, drop_lat, drop_lng  (nullable — defaults to pickup)
├── rfid_card_id (FK), rfid_uid
├── is_active, created_at
└── UNIQUE(org_id, rfid_uid) — prevent duplicate card assignments

TRIP
├── id: UUID (PK), org_id (FK), vehicle_id (FK), driver_id (FK), route_id (FK)
├── type: morning_pickup|afternoon_drop|custom
├── status: scheduled|in_progress|completed|cancelled
├── scheduled_start, actual_start, actual_end
├── total_distance_km, total_duration_sec
├── trip_summary: JSONB (num_boarded, num_deboarded, alerts_count)
└── created_at

ATTENDANCE (RFID Events)
├── id: UUID (PK), org_id (FK), trip_id (FK)
├── student_id (FK), rfid_card_id (FK)
├── event_type: board|deboard
├── stop_id (FK), latitude, longitude
├── event_time (TIMESTAMPTZ)
├── method: rfid|manual|face|sos
└── is_valid: boolean (false for rejected whitelist violations)

GPS_LOG (TimescaleDB Hypertable)
├── device_id: UUID (PK1), recorded_at: TIMESTAMPTZ (PK2)
├── latitude, longitude, altitude
├── speed_kmh, heading, satellite_count, hdop
├── vehicle_voltage, battery_voltage, ignition, gps_valid
├── gsm_signal, accel_x, accel_y, accel_z
├── event_code: (normal|sos|speed|tamper|power_disconnect)
└── Indexes: (device_id, recorded_at DESC); Geo-index on (lon, lat)

ALERT
├── id: UUID (PK), org_id (FK), vehicle_id (FK), trip_id (FK)
├── alert_type: overspeeding|harsh_brake|route_deviation|sos|tamper|offline|wrong_stop|device_offline
├── severity: critical|high|medium|low
├── status: active|acknowledged|resolved
├── description, metadata: JSONB
├── latitude, longitude, triggered_at, acknowledged_at, resolved_at
└── acknowledged_by (FK — user_id)

NOTIFICATION
├── id: UUID (PK), user_id (FK), alert_id (FK)
├── channel: push|sms|whatsapp|email
├── status: pending|sent|delivered|failed
├── title, body, payload: JSONB
├── sent_at, delivered_at, read_at
└── retry_count: max 3

AUDIT_LOG (Immutable, Append-Only)
├── id: UUID (PK), user_id (FK), org_id (FK)
├── entity_type, entity_id, action: create|update|delete|login|sos_trigger
├── old_values, new_values: JSONB
├── ip_address, user_agent, session_id
└── created_at (clustered index)
```

### 4.5 GPS Data Pipeline (Critical Path)

```
GPS Device (every 5 sec)
    │
    ├── MQTT (TLS 1.3, client cert)
    │   └── Topic: trackora/{device_id}/gps
    │       └── EMQX MQTT Broker (clustered)
    │           └── EMQX Rule Engine
    │               ├── Normalize payload
    │               ├── Validate device authentication
    │               └── Republish to Kafka topic: gps-raw
    │
    └── TCP (legacy AIS-140) — fallback for non-MQTT devices
        └── TCP Gateway Service
            └── Protocol parser (device-specific)
                └── Kafka topic: gps-raw

    ┌─────────────────────────────────────────────────────────────┐
    │  Kafka Topic: gps-raw                                       │
    │  Partitioned by device_id (30 partitions minimum)          │
    │  Retention: 7 days (raw), compacted for latest per device  │
    └─────────────────────────────────────────────────────────────┘
         │
         ├── tracking-service (Go consumer — 10+ partitions)
         │   ├── Validate GPS data (coordinate range, speed sanity, timestamp)
         │   ├── Reverse geocode (reverse lat/lng → nearest landmark, road name)
         │   ├── Update Redis GEO: GEOADD vehicle:positions {device_id, lat, lng}
         │   ├── Update Redis Hash: HSET vehicle:{id} lat lng speed heading ts
         │   ├── Publish to Redis Pub/Sub: tracking:{vehicle_id} (for WebSocket fans)
         │   ├── Batch write to TimescaleDB (bulk insert every 2 seconds, ~1000 rows)
         │   ├── Check geofence (PostGIS ST_DWithin against configured polygons)
         │   ├── Calculate ETA (ML model or speed-based fallback)
         │   ├── Update Redis: HSET eta:{route}:{stop} {seconds}
         │   └── Publish to Kafka topic: gps-processed
         │
         └── alert-engine (Go consumer — 5+ partitions)
             ├── Speed check: GPS speed > configured threshold?
             ├── Route deviation: GPS position > 200m from route polyline?
             ├── Idle check: Same position > 10 min with ignition on?
             ├── Harsh event: Accelerometer delta > thresholds?
             ├── Tamper check: Power disconnect / accelerometer anomaly?
             └── ANY match → Kafka topic: alerts → notification-service → Multi-channel delivery

    Real-Time to Client:
    Redis Pub/Sub → WebSocket Server (Node.js, clustered)
        ├── WebSocket connections maintained per vehicle
        ├── Each client subscribes to tracking:{vehicle_id}
        ├── Position updates pushed <50ms from Redis publish
        ├── Also serves as SSE fallback for browsers
        └── Connection pooling: 50K concurrent WebSocket on 3 nodes
```

---

## 5. User Interface Specifications

### 5.1 Design System

| Element | Specification |
|---------|---------------|
| **Primary Color** | #0052FF (Safety Blue) — trust, safety, reliability |
| **Secondary** | #00C853 (Safety Green) — active, OK |
| **Alert Colors** | Critical: #FF1744, High: #FF9100, Medium: #FFD600, Low: #00E676 |
| **Typography** | Headings: Inter (sans-serif), Body: System font stack |
| **Dark Mode** | Supported everywhere from Day 1 |
| **Accessibility** | WCAG 2.1 AA minimum (contrast 4.5:1); AAA preferred |
| **Mandarin/Odia** | Noto Sans Odia for Odia script |
| **Animation** | Subtle 200-300ms cubic-bezier transitions; No loading spinners if possible |

### 5.2 Admin Dashboard — Key Screens

#### Dashboard Home (Default View)
```
┌─────────────────────────────────────────────────────────────────────────┐
│  🏠 Dashboard    🗺️ Live Map    🚌 Fleet    🛤️ Routes    📋 Trips    │
│  👥 People    ⚠️ Alerts    📊 Reports    ⚙️ Settings                    │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ┌─────────────────────────────────────┐  ┌──────────────────────────┐ │
│  │  🚍 Fleet Status                     │  │  ⚠️ Recent Alerts         │ │
│  │  ● 12 Active    ● 2 Idling    ○ 1   │  │  🔴 Overspeed #7  2 min  │ │
│  │        Offline                       │  │  🟡 Deviation #3  5 min  │ │
│  │                                     │  │  🔴 SOS trip #9  15 min  │ │
│  │  Today: 15/15 trips on time (100%)  │  │                          │ │
│  └─────────────────────────────────────┘  └──────────────────────────┘ │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │  🗺️ Live Map                                                      │   │
│  │                                                                    │   │
│  │     [Mapbox/MapLibre map centered on Bhubaneswar]                 │   │
│  │                                                                    │   │
│  │     ● Bus 7 (DPS Route A) — Moving 32 km/h — 2 min ETA to stop   │   │
│  │     ● Bus 3 (DAV Route B) — Idling at school — Loading 5 min     │   │
│  │     ○ Bus 12 — Offline — Last seen 23 min ago ⚠️                   │   │
│  │     ● Bus 9 (KIIT) — Moving, Route deviation detected 🟡          │   │
│  │                                                                    │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌───────────┐  │
│  │  📋 Attendance │  │  ⏱️ On-Time   │  │  🔔 SOS This  │  │  💰 Fuel   │  │
│  │  Today         │  │  95.2%       │  │  Month: 0     │  │  Saved    │  │
│  │  847/900 (94%)│  │  Avg delay 3│  │  Last: Never  │  │  ₹45K/mo  │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  └───────────┘  │
└─────────────────────────────────────────────────────────────────────────┘
```

#### Live Tracking (Full-Screen)
```
┌─────────────────────────────────────────────────────────────────────────┐
│  ← Back    Live Tracking    Filter: All Vehicles    🔍 Search          │
├──────────┬──────────────────────────────────────────────────────────────┤
│ Vehicle  │  [Full-screen Map with vehicle markers and route lines]     │
│ List     │                                                              │
│          │  ● Bus 7 — DPS Route A                                      │
│ ● Bus 7  │    Moving 32 km/h · Driver: Santosh · 12/15 boarded         │
│   DPS A  │    Next stop: Nayapalli (2 min ETA) · On time               │
│ ● Bus 3  │                                                              │
│   DAV B  │  ● Bus 3 — DAV Route B                                      │
│ ○ Bus 12 │    Idling at school · 0/18 boarded · Departs in 5 min       │
│   KIIT C │                                                              │
│ ● Bus 9  │  ○ Bus 12 — KIIT Route C                                    │
│   SOA D  │    ⚠️ OFFLINE · Last seen: Khandagiri (23 min ago)          │
│          │    📞 Call driver · 🔄 Assign alternate                      │
│          │                                                              │
│          │  ● Bus 9 — SOA Route D                                       │
│          │    🟡 Route deviation · Actual: Ghatikia vs Expected: Patia  │
│          │    ℹ️ Acknowledge · ⛔ Resolve                                │
└──────────┴──────────────────────────────────────────────────────────────┘
```

### 5.3 Mobile App — Key Screens

#### Parent App — Home Screen
```
┌─────────────────────────────────────────────────────┐
│  🔔  ⏰ 07:42           ⚙️                           │
├─────────────────────────────────────────────────────┤
│                                                     │
│  ┌─────────────────────────────────────────────┐   │
│  │  [Mapbox/MapLibre Map — Bhubaneswar]        │   │
│  │                                              │   │
│  │  🚍 Bus icon moving on route                 │   │
│  │  Pin 📍 at child's stop                      │   │
│  │  "Bus is 12 min away"                       │   │
│  └─────────────────────────────────────────────┘   │
│                                                     │
│  Ananya's Bus — DPS Route A                         │
│  ├─ 🟢 Driver: Santosh   ○ 32 km/h                  │
│  ├─ 📍 Next stop: Nayapalli                         │
│  ├─ ⏱️ ETA: 12 min (8:02 AM) → Live countdown        │
│  ├─ 📋 Boarded: 12/15                               │
│  └─ 📅 Child: Boarded ✓ · Reached school · Awaiting │
│                                                     │
│  ┌─────────────────────────────────────────────┐   │
│  │  [Big Red Button: SOS Emergency]             │   │
│  │  (Only for parent to report missing child)   │   │
│  └─────────────────────────────────────────────┘   │
│                                                     │
│  Recent Activity:                                    │
│  ✓ 07:28 Bus started from school                     │
│  ✓ 07:35 Bus arriving in 10 min                     │
│  ○ 07:45 Child boarded (Nayapalli stop)              │
└─────────────────────────────────────────────────────┘
```

#### Driver App — Navigation Screen
```
┌─────────────────────────────────────────────────────┐
│  ⏱️ Trip: DPS Route A — Morning                    │
├─────────────────────────────────────────────────────┤
│                                                     │
│  [Full-screen map with route polyline]              │
│                                                     │
│  Next stop: Nayapalli → 2 min → 1.2 km              │
│  ├─ Students: 12/15 boarded at this stop            │
│  ├─ Names: Ananya S., Rohit K., Priya M., ...       │
│  └─ Missing: Ayush T., Sneha R. (RFID tap pending)  │
│                                                     │
│  ┌─────────────────────────────────────────────┐   │
│  │   🚌 Arrived at stop?                        │   │
│  │   [```YES``` button — large, green]          │   │
│  └─────────────────────────────────────────────┘   │
│                                                     │
│  Trip Progress: ■■■■■■■□□□□□ 12/15 72%             │
│               Nayapalli    (stop 4 of 7)            │
│                                                     │
│  ┌─────────┐  ┌─────────┐  ┌─────────────────┐    │
│  │ 🛑 END  │  │ 🆘 SOS  │  │  + Mark Manual   │    │
│  │  TRIP   │  │  BREAK- │  │  Boarding        │    │
│  │         │  │  DOWN   │  │                  │    │
│  └─────────┘  └─────────┘  └─────────────────┘    │
└─────────────────────────────────────────────────────┘
```

---

## 6. Non-Functional Requirements (SLOs)

| SLO | Target | Measurement | Consequence if Missed |
|-----|--------|-------------|----------------------|
| **Platform Availability** | 99.9% (8.76 hrs/year max downtime) | Uptime per calendar month | Financial SLA credit to Enterprise tier |
| **GPS Processing Latency (p95)** | <2 seconds | Device → Map update on client | Parent app shows stale position → trust lost |
| **GPS Processing Latency (p99)** | <5 seconds | Device → Map update on client | — |
| **API Response Time (p95)** | <300ms | Request → Response | Admin dashboard feels slow |
| **API Response Time (p99)** | <1s | Request → Response | — |
| **Notification Delivery (Push)** | <30 seconds p95 | Event → Device notification delivered | Parent misses real-time alert |
| **Notification Delivery (SMS)** | <60 seconds p95 | Event → SMS gateway confirmed | Parent doesn't know bus arrived |
| **MQTT Connection Success** | >99.5% | Successful device connections / attempted | Device offline → no tracking |
| **Data Durability (GPS)** | 99.999999% (8 nines) | No confirmed data loss | Lost route history, compliance gaps |
| **Data Durability (Attendance)** | 100% | No attendance event loss | "My child boarded but app says no" |
| **GPS Event Processing** | 20,000 events/sec | Throughput at peak | Queue backup → increasing latency |
| **Full Data Recovery** | <15 minutes (RTO) | Disaster recovery drill | Extended downtime |
| **Data Loss on Failover** | <1 minute (RPO) | Maximum acceptable data loss | Gaps in GPS history |

---

## 7. Security Requirements

| Category | Requirement | Implementation |
|----------|-------------|----------------|
| **Authentication** | JWT with RS256 (asymmetric) | Access token: 1 hour, Refresh token: 30 days with rotation |
| **Multi-Factor** | MFA for all admin users | TOTP (Google Authenticator), SMS OTP fallback |
| **Authorization** | RBAC + ABAC | Row-Level Security in PostgreSQL; permission matrix in JWT claims |
| **Device Auth** | Mutual TLS (mTLS) | Per-device X.509 certificate; secure element storage |
| **Encryption (Transit)** | TLS 1.3 | All endpoints; no TLS 1.2 fallback; certificate pinning in mobile apps |
| **Encryption (Rest)** | AES-256-GCM | All PII fields at field level; database TDE; S3 SSE-S3 |
| **Tenant Isolation** | PostgreSQL Row-Level Security | WHERE org_id = current_setting('app.current_org_id') |
| **Audit Logging** | Immutable, append-only | Separate audit table with INSERT-only DB user |
| **API Security** | Rate limiting + WAF | 100 req/min/user; Cloudflare WAF; IP allowlisting for Enterprise |
| **Vulnerability Mgmt** | Monthly scans + quarterly pen tests | Semgrep in CI/CD; Snyk for dependencies; Trivy for containers |

---

## 8. Offline & Degraded Mode Strategy

| Scenario | Mitigation | User Experience |
|----------|------------|----------------|
| **Parent app no internet** | Last known position cached (7 days); trip schedule cached; push notification is offline-aware | Shows cached position with "Updated 23 min ago" banner. Full functionality restored on reconnection |
| **Driver app no internet** | Route + manifest cached; attendance stored locally; sync queue on reconnect | Offline mode indicator. All core functions work. Batch upload on reconnection |
| **GPS tracker no cellular** | Cache GPS data in flash (24+ hours); dual-SIM (auto-switch to backup carrier) | Admin sees "Offline (last update X min ago)" with no data loss once reconnected |
| **Server partial outage** | Services degrade independently. Tracking still works even if reporting is down. Alert engine runs independently | Users see cached/fallback data. Admin dashboard shows degraded status |
| **Full AWS region outage** | Cross-region failover to Singapore (ap-southeast-1) RTO <15 min | Brief interruption; Route53 health check auto-failover |
| **SMS API (Twilio) down** | Auto-fallback to alternative provider (MSG91, TextLocal); queue with retry | Delay in SMS delivery; push still works |
| **Maps API (Mapbox) down** | Fallback to OpenStreetMap-based tiles; no-routing mode | Map display degraded but tracking still functional |

---

## 9. Phase 2 & 3 Roadmap Features

### Phase 2 (Month 7-18): AI & CCTV
- CCTV/MDVR cloud integration with H.265 transcoding
- AI Predictive ETA (ML model, XGBoost/LightGBM)
- Route optimization (Google OR-Tools, VRP solver)
- Driver safety scoring with trend analysis
- GenAI analytics dashboard (natural language queries)
- Employee transport module (roster, OTP boarding, HRMS integration)
- Public API documentation + webhook marketplace

### Phase 3 (Month 19-36): Scale & Ecosystem
- AI Dashcam (ADAS + DMS) integration
- School ERP integration marketplace (TCS iON, Fedena, Entab)
- White-label platform for channel partners
- Government school module (AIS-140 compliance reporting)
- Multi-city expansion (Jamshedpur, Ranchi, Raipur, Kolkata)
- Predictive maintenance (OBD-II data + ML)
- Parent community / school transport forum
- Insurance API integration (safety-score-based premium discount)

---

## 10. Appendix: Open Questions & Decisions Needed

| # | Question | Options | Decision | Deadline |
|---|----------|---------|----------|----------|
| 1 | GPS OEM — primary partner? | Quectel / Teltonika / Jimi IoT / Hybrid | TBD | Month 1 |
| 2 | Maps provider? | Mapbox / Google Maps / MapLibre OS | TBD | Month 1 |
| 3 | SMS provider(s)? | Twilio / MSG91 / TextLocal / RouteMobile | TBD | Month 1 |
| 4 | Push notification provider? | Firebase FCM / OneSignal / Custom | TBD | Month 1 |
| 5 | Hosting region strategy? | AWS Mumbai only / Mumbai + Singapore DR | TBD | Month 1 |
| 6 | Rapid-Tap SOS patent filing jurisdiction? | India / India + US / India + PCT | TBD | Month 3 |
| 7 | Mobile app CI/CD? | Codemagic / GitHub Actions / Fastlane | TBD | Month 3 |
| 8 | Beta school selection criteria? | Location / Size / Referral / Tech-savvy | TBD | Month 4 |

---

**Document Control:**
- Version 1.0: June 2026 — Initial PRD (KalingaTrack)
- Version 2.0: June 2026 — Rebranded to Trackora, expanded with feature catalog, API specs, data model, NFRs
- Next Review: Before Beta Launch (Month 5)
- Owner: CTO / Product
- Distribution: Engineering, Product, Founders (NDA required)

---

*End of Product Requirements Document*