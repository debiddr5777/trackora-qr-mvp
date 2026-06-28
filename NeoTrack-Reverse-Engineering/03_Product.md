# 03 — Product Portfolio Deep Dive

> **Classification:** INTERNAL — CONFIDENTIAL  
> **Last Updated:** June 2026

---

## 3.1 Product Architecture Overview

```mermaid
graph TB
    subgraph "NeoSay Technologies Product Suite"
        subgraph "NeoTrack School"
            S1[GPS Bus Tracking]
            S2[RFID Attendance]
            S3[Parent App]
            S4[School Admin Dashboard]
            S5[CCTV/MDVR Surveillance]
            S6[Route Optimization]
            S7[GenAI Reports]
            S8[Driver App]
            S9[Safety Alerts Engine]
        end
        subgraph "NeoTrack Employee"
            E1[Roster & Shift Mgmt]
            E2[Trip Scheduling]
            E3[Route Planning]
            E4[Employee App]
            E5[Operations Dashboard]
            E6[HRMS Integration]
            E7[Telematics Monitoring]
            E8[AI Dashcam Optional]
        end
        subgraph "NeoWings"
            N1[Delivery Routing]
            N2[Fleet Tracking]
            N3[Driver Assignment]
        end
        subgraph "Shared Platform Layer"
            P1[GPS Tracking Engine]
            P2[Notification Service SMS/Push/WhatsApp]
            P3[Analytics & Reporting]
            P4[User Management & RBAC]
            P5[Device Management]
            P6[Map Services]
        end
    end
    S1 --> P1
    E7 --> P1
    N2 --> P1
    S9 --> P2
    E4 --> P2
    S7 --> P3
    E5 --> P3
    S4 --> P4
    E6 --> P4
```

---

## 3.2 School Bus Tracking System — Complete Feature Analysis

### 3.2.1 Core Features Matrix

| Feature | Sub-Features | Description | Evidence |
|---------|-------------|-------------|----------|
| **GPS Bus Tracking** | Live location, Route playback, Speed monitoring | Real-time vehicle location visible to parents and admin | `[FACT]` — Solutions page |
| **Route Learning** | Automatic route detection, No geofencing needed, Deviation alerts | System learns routes from historical GPS data instead of requiring manual geofencing setup | `[FACT]` — Homepage: "Route learning-based tracking" |
| **RFID Attendance** | UHF RFID cards, Board/deboard logging, Wrong stop detection | Students tap RFID card when boarding/deboarding; system detects if student is at wrong stop or missed stop | `[FACT]` — Solutions page |
| **Biometric Attendance** | Face detection, Biometric verification | Alternative to RFID for campus attendance | `[FACT]` — Solutions page: "UHF, RFID, biometric, and face detection" |
| **Parent Notifications** | SMS, App push, 10-min proximity alerts, Board/deboard alerts | Parents receive notifications 10 minutes before bus reaches stop, plus entry/exit alerts | `[FACT]` — Solutions page |
| **Emergency Alerts** | Vehicle failure, Delays, Emergency holidays, Route changes | Real-time alerts for exceptional situations | `[FACT]` — Homepage |
| **Safety Alerts** | Harsh braking, Sudden acceleration, Overspeeding, Area breach, Tamper alerts | Telematics-based driving behavior monitoring | `[FACT]` — Homepage |
| **CCTV/MDVR** | Live video, Audio recording, Cloud storage, Tamper-proof enclosure | Automotive-grade cameras with 4G connectivity for in-bus surveillance | `[FACT]` — Solutions page |
| **Route Optimization** | AI-driven, Historic data analysis, Fleet-wide optimization | Algorithmic route planning to minimize fuel and time | `[FACT]` — Solutions page |
| **GenAI Dashboards** | Report generation, AI insights, Data-driven recommendations | LLM-integrated analytics (likely using Anthropic Claude) | `[FACT]` — Solutions page |
| **Complete Playback** | 1-year GPS data retention, 24x7 recording | Historical trip replay for audit and analysis | `[FACT]` — Solutions page |
| **Consolidated Reports** | Fuel management, Time efficiency, Route efficiency, Charts | Analytics reporting for school management | `[FACT]` — Solutions page |
| **Driver Performance** | Ranking system, Safety compliance scoring, Performance reports | Driver behavior analytics and comparison | `[FACT]` — Homepage |
| **Multi-language** | Multiple language support across platforms | Localized interfaces for diverse Indian user base | `[FACT]` — Homepage |
| **Multi-platform** | Web, Android, iOS | Accessible across all major platforms | `[FACT]` — Homepage |

### 3.2.2 School Transport Workflow — Complete Flow

```mermaid
sequenceDiagram
    participant Parent as Parent App
    participant Student as Student (RFID Card)
    participant Driver as Driver App
    participant RFID as RFID Reader (Bus)
    participant GPS as GPS Tracker
    participant Server as NeoTrack Server
    participant Admin as School Admin
    participant Alert as Alert Engine

    Note over Driver: Morning Pickup Route
    Driver->>Driver: Start Trip
    Driver->>GPS: GPS begins transmitting (5-sec intervals)
    GPS->>Server: Location data stream
    Server->>Parent: Push: "Bus has started"
    
    loop For each stop
        GPS->>Server: Approaching stop (10-min ETA)
        Server->>Alert: Calculate proximity
        Alert->>Parent: SMS/Push: "Bus arriving in 10 minutes"
        Student->>RFID: Tap RFID card
        RFID->>Server: Board event: Student ID + Timestamp + Location
        Server->>Parent: Push: "Child boarded at [Stop Name]"
        Server->>Admin: Attendance updated
    end
    
    GPS->>Server: Arrived at school
    Server->>Parent: Push: "Child reached school"
    
    Note over Server: Safety Monitoring (Continuous)
    GPS->>Server: Speed data
    alt Speed > Limit
        Server->>Alert: Overspeeding detected
        Alert->>Admin: Alert: Overspeeding on [Route]
    end
    
    alt Route deviation detected
        Server->>Alert: Route deviation
        Alert->>Admin: Alert: Bus deviated from learned route
        Alert->>Parent: Alert: Route change notification
    end
    
    Note over Driver: Afternoon Drop Route
    Driver->>Driver: Start Drop Trip
    loop For each stop
        Student->>RFID: Tap RFID card (deboard)
        RFID->>Server: Deboard event
        Server->>Parent: Push: "Child dropped at [Stop Name]"
        alt Wrong Stop
            Server->>Alert: Wrong stop detected
            Alert->>Parent: URGENT: Child dropped at wrong stop!
            Alert->>Admin: URGENT: Wrong stop alert
        end
    end
```

### 3.2.3 CCTV Surveillance Module — Detailed Analysis

`[FACT]` — From the solutions page, NeoTrack offers two camera options:

| Feature | MDVR (4G) | IP Cameras (with Modem) |
|---------|-----------|------------------------|
| **Video Recording** | ✅ | ✅ |
| **Audio Recording** | ✅ | ✅ |
| **Live Streaming** | ❌ (recording only) | ✅ |
| **Cloud Storage** | ✅ | ✅ |
| **Playback Duration** | 1 week – 2 months | 1 week – 2 months |
| **Connectivity** | 4G LTE | WiFi/Modem |
| **Tamper Protection** | ✅ Security enclosure | ✅ Security enclosure |
| **Tamper Alert** | ✅ | ✅ |
| **Power Disconnect Alert** | ✅ | ✅ |
| **Views** | Interior + Optional front/rear | Interior + Optional front/rear |
| **AI Processing** | `[INFERENCE]` Cloud-based analysis | `[INFERENCE]` Cloud-based analysis |

**NeoTrack's Differentiator Claims (vs. consumer cameras):**
1. Automotive-grade (withstands vibration/temperature extremes)
2. Cloud-connected (accessible even if camera stolen/broken)
3. AI-powered monitoring (anomaly detection without human intervention)
4. Tamper-proof hardware (security enclosure prevents memory card theft)
5. Multi-camera single-screen view
6. Proactive alerting (camera failure notifications)

> **Engineering Note:** The MDVR approach is standard in the commercial vehicle surveillance industry. Typical vendors include Hikvision, Dahua, and Streamax. NeoTrack likely sources automotive-grade MDVR units from Chinese OEMs and integrates them with their cloud platform. The real value-add is the cloud integration and alert engine, not the hardware itself.

---

## 3.3 Employee Transportation Solutions — Complete Analysis

### 3.3.1 Feature Breakdown

`[FACT]` — From the employee transport solutions page (last modified April 2026):

#### Problems Solved
| Problem | Solution |
|---------|----------|
| Delays and Missed Pickups | Real-time tracking + ETA + proximity alerts |
| High Call Volume | Self-serve app with live tracking |
| Lack of Transparency | Live tracking for employees + managers |
| Driver & Vehicle Misuse | Telematics monitoring + audit trails |
| Rising Transport Costs | Route optimization + utilization analytics |
| Weak Audit Trail | Comprehensive logging + incident reporting |

#### Key Outcomes
| Outcome | Metric |
|---------|--------|
| Improved On-time Performance (SLA) | SLA tracking dashboard |
| Higher Employee Safety & Trust | SOS, live tracking, driver details |
| Reduced Transport Cost | Route optimization savings |
| Reduced Complaints | Live visibility reduces uncertainty |
| Better Compliance & Audit Readiness | Trip-level logs, attendance records |

### 3.3.2 Roster, Shift & Trip Management Module

| Feature | Details |
|---------|---------|
| Shift-wise trip planning | Morning, evening, night shifts |
| Daily roster import | Excel upload or API integration |
| Auto trip scheduling | Recurring/fixed schedule templates |
| Multi-location support | Multiple offices/branches |
| Pickup point management | Home pickup and common collection points |
| Route templates | Reusable route configurations |
| Vendor-wise operations | Multi-vendor fleet management |

### 3.3.3 Route Planning & Optimization Module

| Feature | Details |
|---------|---------|
| Auto route creation | Based on time and distance optimization |
| Capacity constraints | Vehicle-wise seating capacity limits |
| Employee clustering | Zone/location-based grouping |
| Pickup sequencing | Stop order optimization |
| Re-optimization | Dynamic re-routing for roster changes/absentees |
| Route comparison | Manual vs. optimized route savings analysis |

### 3.3.4 Operations Dashboard

| Feature | Details |
|---------|---------|
| Central trip view | All active trips on single dashboard |
| Live monitoring | Real-time vehicle and trip status |
| Driver/vehicle assignment | Trip-level assignment management |
| Exception handling | Delayed vehicle, missed pickup, reroute |
| Trip lifecycle | Start/end visibility with timestamps |
| Stop-level status | Planned, completed, missed status per stop |
| Central alert panel | Violations, delays, incidents aggregated |

### 3.3.5 Employee Mobile App Features

| Feature | Details |
|---------|---------|
| Live Vehicle Tracking | Real-time assigned vehicle location |
| Accurate ETA | Precise arrival estimates |
| Pickup & Proximity Alerts | Auto-alerts as vehicle approaches |
| In-App Notifications | Push notifications, optional SMS/WhatsApp |
| SOS & Emergency Support | Built-in SOS with configurable escalation |
| Driver & Vehicle Details | Name, vehicle number, trip details |
| Trip Schedule & History | View assigned trips and past trips |

### 3.3.6 Enterprise Integration Capabilities

```
┌───────────────────────────────────────────────────────┐
│              INTEGRATION ECOSYSTEM                     │
├───────────────────────────────────────────────────────┤
│                                                        │
│  ┌─────────────┐   ┌──────────────┐   ┌───────────┐  │
│  │ HRMS/Roster  │   │ Payroll/     │   │ GPS/      │  │
│  │ Integration  │   │ Attendance   │   │ Telematics│  │
│  │              │   │ Export       │   │           │  │
│  │ • API import │   │ • Attendance │   │ • Standard│  │
│  │ • Excel      │   │   data       │   │   GPS     │  │
│  │ • Shift sync │   │ • HR reports │   │   devices │  │
│  │ • Location   │   │ • Excel/PDF  │   │ • Safety  │  │
│  │   sync       │   │   formats    │   │   events  │  │
│  └─────────────┘   └──────────────┘   └───────────┘  │
│                                                        │
│  ┌─────────────┐   ┌──────────────┐   ┌───────────┐  │
│  │ AI Dashcam   │   │ Notification │   │ Open APIs │  │
│  │ (Optional)   │   │ Channels     │   │           │  │
│  │              │   │              │   │ • Custom   │  │
│  │ • ADAS       │   │ • App push   │   │   integ.  │  │
│  │ • DMS        │   │ • SMS        │   │ • Data    │  │
│  │ • Video      │   │ • WhatsApp   │   │   flows   │  │
│  │   evidence   │   │ • Email      │   │ • Automat.│  │
│  └─────────────┘   └──────────────┘   └───────────┘  │
└───────────────────────────────────────────────────────┘
```

### 3.3.7 Safety, Compliance & Analytics

| Category | Features |
|----------|----------|
| **Safety Monitoring** | Overspeeding, harsh braking, sudden acceleration, route deviation alerts; trip-level safety summaries; trend analysis |
| **Compliance** | Trip-wise attendance logs, vehicle usage verification, trip history playback, centralized audit trails |
| **Analytics** | On-time SLA tracking, route efficiency insights, violation trends, operational summaries |

---

## 3.4 NeoWings — Smart Delivery Solution

`[INFERENCE]` `Confidence: MEDIUM` — NeoWings is a separate product with its own domain (neowings.in) but appears to be in an early/nascent stage.

| Attribute | Finding |
|-----------|---------|
| **Status** | Listed in footer of neotrack.ai, links to contact page |
| **Separate Domain** | neowings.in exists |
| **Target Market** | FMCG, retail, logistics delivery fleets |
| **Core Features** | `[INFERENCE]` Route optimization for delivery vehicles, delivery tracking, driver assignment |
| **Maturity** | `[INFERENCE]` `Confidence: MEDIUM` — Pre-revenue or very early stage |

> **Startup Opportunity:** NeoTrack spreading into delivery logistics while their core school product still has <2% market penetration is a classic strategic mistake. A focused competitor can dominate the school + employee transport verticals while NeoTrack dilutes their efforts across too many product lines.

---

## 3.5 User Roles & Permissions Analysis

`[INFERENCE]` `Confidence: HIGH` — Based on feature descriptions and industry standards:

```
┌──────────────────────────────────────────────────────────────┐
│                    ROLE HIERARCHY                             │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  SUPER ADMIN (NeoTrack Internal)                             │
│  ├── Platform management                                      │
│  ├── Multi-tenant administration                              │
│  └── System configuration                                     │
│                                                               │
│  ORGANIZATION ADMIN (School/Corporate)                       │
│  ├── Vehicle management                                       │
│  ├── Route management                                         │
│  ├── User management                                          │
│  ├── Report access                                            │
│  ├── Alert configuration                                      │
│  └── CCTV access                                              │
│                                                               │
│  TRANSPORT MANAGER                                            │
│  ├── Fleet monitoring                                         │
│  ├── Trip management                                          │
│  ├── Driver assignment                                        │
│  ├── Route optimization                                       │
│  └── Operational reports                                      │
│                                                               │
│  DRIVER                                                       │
│  ├── Trip start/end                                           │
│  ├── Navigation                                               │
│  ├── Attendance verification                                  │
│  └── SOS trigger                                              │
│                                                               │
│  PARENT                                                       │
│  ├── Live bus tracking                                        │
│  ├── Notification preferences                                 │
│  ├── Child profile management                                 │
│  └── Emergency contacts                                       │
│                                                               │
│  EMPLOYEE (Corporate transport)                               │
│  ├── Live vehicle tracking                                    │
│  ├── Trip schedule view                                       │
│  ├── SOS trigger                                              │
│  └── Trip history                                             │
│                                                               │
│  CARETAKER/ATTENDANT (School bus)                             │
│  ├── RFID attendance management                               │
│  ├── Student handover verification                            │
│  └── Terminal-based attendance                                │
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

---

## 3.6 Notification Architecture

`[FACT]` — NeoTrack uses multiple notification channels:

| Channel | Usage | Evidence |
|---------|-------|---------|
| **App Push Notifications** | Default for all alerts | Solutions page, app store |
| **SMS** | Backup/primary for non-app users | Twilio TXT record in DNS |
| **WhatsApp** | Optional | Employee solutions page |
| **Email** | Admin reports | `[INFERENCE]` standard practice |
| **In-app Alerts** | Dashboard alerts | Employee solutions page |

### Notification Types Matrix

| Event | Parent | Driver | Admin | Employee |
|-------|--------|--------|-------|----------|
| Bus departed | ✅ Push | — | ✅ Dashboard | ✅ Push |
| 10-min proximity | ✅ Push + SMS | — | — | ✅ Push |
| Child boarded | ✅ Push + SMS | — | ✅ Auto-update | — |
| Child deboarded | ✅ Push + SMS | — | ✅ Auto-update | — |
| Reached school/office | ✅ Push | — | ✅ Dashboard | — |
| Overspeeding | — | ✅ Alert | ✅ Alert | — |
| Route deviation | ✅ Push | — | ✅ Alert | ✅ Push |
| Harsh braking | — | — | ✅ Alert | — |
| SOS/Emergency | ✅ Push + SMS | — | ✅ Critical Alert | ✅ Push |
| Wrong stop | ✅ Push + SMS | ✅ Alert | ✅ Alert | — |
| Camera tamper | — | — | ✅ Alert | — |
| Vehicle delay | ✅ Push | — | ✅ Alert | ✅ Push |
| Holiday/cancellation | ✅ Push + SMS | ✅ Push | ✅ Dashboard | ✅ Push |

---

## 3.7 Expected UI/UX Analysis

`[INFERENCE]` `Confidence: MEDIUM` — Based on common patterns in similar products:

### 3.7.1 Admin Dashboard Expected Screens

| Screen | Components | Purpose |
|--------|-----------|---------|
| **Dashboard Home** | Map view, fleet status widgets, active alerts, daily summary | Overview of all operations |
| **Live Tracking** | Full-screen map, vehicle markers, route polylines, speed indicators | Real-time fleet monitoring |
| **Vehicle Management** | Vehicle list, CRUD, device assignment, maintenance schedule | Fleet inventory |
| **Route Management** | Route editor, stop management, optimization tool | Route configuration |
| **Student/Employee Management** | List view, RFID assignment, profile management, parent linking | User data management |
| **Attendance Reports** | Date-filtered attendance logs, student-wise, route-wise | Attendance analytics |
| **Trip History** | Trip list, playback viewer, timeline, speed graphs | Historical analysis |
| **Alert Management** | Alert list, severity filters, acknowledgment workflow | Incident management |
| **CCTV Module** | Camera grid view, live streaming, playback calendar | Video surveillance |
| **Reports & Analytics** | Chart builder, fuel reports, driver scorecard, export to PDF/Excel | Business intelligence |
| **Settings** | Organization profile, notification preferences, user management, roles | System configuration |
| **GenAI Assistant** | Chat interface, AI-generated insights, natural language queries | `[FACT]` AI dashboards mentioned |

### 3.7.2 Login Portal Analysis
`[FACT]` — The login URL is `https://track.neotrackweb.com/login.php`, which now redirects to `https://track.neotrack.ai/dashboard`. This indicates:
- A recent domain migration from neotrackweb.com to neotrack.ai
- PHP-based authentication system
- The tracking platform is separate from the marketing website
- Dashboard is the default post-login page

---

## 3.8 Missing Features & Gaps

`[INFERENCE]` `Confidence: HIGH` — Features NOT mentioned anywhere on NeoTrack's public presence:

| Category | Missing Feature | Impact |
|----------|----------------|--------|
| **Self-Service** | No self-serve signup or pricing page | High friction for potential customers |
| **API Documentation** | No public API docs | Cannot attract integrators or developers |
| **Mobile Ecosystem** | No super-app (separate apps for each role) | App fatigue for schools managing multiple stakeholders |
| **Offline Mode** | No mention of offline capabilities | Critical gap for rural India connectivity |
| **Multi-tenancy** | No mention of white-labeling | Cannot serve as platform for other companies |
| **Parent Community** | No social features or forums | Missed engagement opportunity |
| **Gamification** | No driver/student rewards | No behavioral incentive system |
| **Predictive Analytics** | No mention of predictive features | Reactive, not proactive |
| **EV Support** | No electric vehicle monitoring | Missing emerging segment |
| **Accessibility** | No mention of WCAG compliance | Legal and inclusive design risk |
| **Dark Mode** | No mention | Standard modern UX expectation |
| **Attendance Safety** | No Bus-Specific RFID Whitelisting | High risk of students boarding the wrong bus without instant warning |
| **Emergency Trigger** | No Rapid-Tap RFID SOS capability | Drivers or children cannot trigger silent emergency alerts easily under threat or accident without accessing their phone |

---

> **Engineering Note:** NeoTrack has built a comprehensive feature set for a bootstrapped company. However, the product appears to have grown organically without a cohesive platform strategy. The school and employee transport solutions seem to share underlying infrastructure but are marketed as separate products, creating brand confusion.

> **Business Note:** The most significant product gap is the lack of self-serve onboarding and transparent pricing. In 2026, requiring a sales call for pricing is a significant friction point, especially for smaller schools that may not have the time or inclination to go through a sales process.

> **Security Note:** The CCTV/video surveillance feature involves processing and storing video of minors. This has significant implications under DPDP Act (India), COPPA (USA), and GDPR (if serving European markets). NeoTrack's privacy policy should be carefully analyzed for compliance gaps.

> **Scalability Note:** The "1-year GPS data retention (24x7)" claim implies massive data storage requirements. For 650 schools with ~10 buses each, with GPS pings every 5 seconds, this equates to approximately 1.26 billion GPS records per year — a significant database engineering challenge on their Linode VPS infrastructure.

> **Startup Opportunity:** Build a unified platform with role-based views rather than separate products. One platform, one mobile app, dynamically configured based on the user's role (parent, driver, admin, employee). This reduces development cost, simplifies onboarding, and creates a platform moat.
