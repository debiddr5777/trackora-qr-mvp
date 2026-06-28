# 07 — Frontend & Admin Dashboard

> **Classification:** INTERNAL — CONFIDENTIAL  
> **Last Updated:** June 2026

---

## 7.1 NeoTrack's Current Frontend (Inferred)

`[FACT]` — From career postings and observable technology:

| Aspect | Finding | Evidence |
|--------|---------|---------|
| **Framework** | HTML5 + CSS3 + JavaScript + jQuery | Career postings |
| **CMS (Marketing)** | WordPress + Elementor | Sitemap references, Yoast SEO plugin |
| **Dashboard** | Server-rendered PHP (CodeIgniter views) | `login.php` endpoint, career postings |
| **Maps** | Google Maps API | `[INFERENCE]` Standard for India |
| **Charts** | `[INFERENCE]` Chart.js or Highcharts | Common with jQuery stacks |
| **Real-time** | `[INFERENCE]` AJAX polling (not WebSocket) | jQuery-based architecture |
| **Responsiveness** | `[INFERENCE]` Basic responsive, not mobile-optimized | Older technology choices |

> **Engineering Note:** A jQuery + server-rendered PHP dashboard in 2026 is a significant technical debt. Modern alternatives (React/Vue/Angular) provide dramatically better developer experience, performance, and user experience. This alone represents a major competitive opportunity.

---

## 7.2 Recommended Dashboard Architecture

### 7.2.1 Technology Stack

| Layer | Technology | Reasoning |
|-------|-----------|-----------|
| **Framework** | React 19 + TypeScript | Type safety, component model, massive ecosystem |
| **State Management** | Zustand + React Query | Lightweight, real-time-friendly |
| **Routing** | React Router v7 | Industry standard |
| **UI Library** | shadcn/ui + Radix UI | Accessible, customizable, premium feel |
| **Maps** | Mapbox GL JS or MapLibre | Superior performance to Google Maps for real-time tracking with 1000s of markers |
| **Charts** | Recharts or Apache ECharts | Built for React, great for dashboards |
| **Real-time** | WebSocket (native) + React Query subscriptions | Low latency live tracking |
| **Tables** | TanStack Table | Sorting, filtering, pagination, virtual scrolling |
| **Forms** | React Hook Form + Zod validation | Performance, type-safe validation |
| **Build** | Vite | Fastest development experience |
| **Testing** | Vitest + Playwright | Unit + E2E testing |

### 7.2.2 Dashboard Page Map

```
Admin Dashboard
├── 🏠 Dashboard Home
│   ├── Fleet status overview (active/inactive/maintenance)
│   ├── Map with all vehicles
│   ├── Active alerts (prioritized)
│   ├── Today's trip summary
│   ├── Attendance summary widget
│   └── Quick actions (start trip, add vehicle, etc.)
│
├── 🗺️ Live Tracking
│   ├── Full-screen map view
│   ├── Vehicle list sidebar (searchable, filterable)
│   ├── Vehicle detail popup (speed, driver, route, ETA)
│   ├── Route polyline overlay
│   ├── Stop markers with status
│   ├── Traffic layer toggle
│   └── Multi-vehicle selection
│
├── 🚌 Fleet Management
│   ├── Vehicle list (CRUD)
│   ├── Vehicle detail page
│   ├── Device assignment
│   ├── Maintenance schedule
│   ├── Document management (insurance, fitness, permit)
│   └── Vehicle utilization analytics
│
├── 🛤️ Routes
│   ├── Route list
│   ├── Route editor (drag-and-drop map builder)
│   ├── Stop management
│   ├── Route optimization wizard
│   ├── Manual vs. optimized comparison
│   └── Route templates
│
├── 🎫 Trips
│   ├── Trip scheduler
│   ├── Active trips view
│   ├── Trip history with playback
│   ├── Trip timeline view
│   └── Trip statistics
│
├── 📋 Attendance
│   ├── Today's attendance (live)
│   ├── Student-wise attendance history
│   ├── Route-wise attendance summary
│   ├── Absentee alerts
│   └── Attendance reports (exportable)
│
├── 👥 People
│   ├── Students (CRUD + bulk import)
│   ├── Parents (linked to students)
│   ├── Drivers (CRUD + scorecard)
│   ├── Staff / Caretakers
│   └── Employees (for corporate)
│
├── ⚠️ Alerts & Incidents
│   ├── Alert feed (real-time)
│   ├── Alert history with filters
│   ├── Alert rules configuration
│   ├── Incident reports
│   └── Escalation management
│
├── 🎥 CCTV / Video
│   ├── Camera grid view
│   ├── Live stream viewer
│   ├── Playback calendar
│   ├── Event-based clips
│   └── Download / share
│
├── 📊 Reports & Analytics
│   ├── Pre-built reports (fleet, safety, attendance, cost)
│   ├── Custom report builder
│   ├── Scheduled report delivery
│   ├── Export (PDF, Excel, CSV)
│   └── GenAI chat interface
│
├── ⚙️ Settings
│   ├── Organization profile
│   ├── User management + RBAC
│   ├── Notification preferences
│   ├── Alert thresholds
│   ├── Integration settings (API keys, webhooks)
│   ├── Billing & subscription
│   └── Audit log
│
└── 🤖 AI Assistant
    ├── Natural language query bar
    ├── AI-suggested actions
    ├── Automated insights
    └── Predictive alerts
```

---

> **CTO Note:** The dashboard is where admins spend 8+ hours daily. Every second of latency, every unnecessary click, and every confusing layout directly impacts customer satisfaction and retention. Invest heavily in dashboard UX — it's the most visible part of the product and the primary driver of NPS scores.
