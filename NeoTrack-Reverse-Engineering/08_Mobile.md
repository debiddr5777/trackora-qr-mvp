# 08 — Mobile Applications

> **Classification:** INTERNAL — CONFIDENTIAL  
> **Last Updated:** June 2026

---

## 8.1 NeoTrack's Mobile Apps

`[FACT]` — From app store research:

| App | Platform | Rating | Developer |
|-----|----------|--------|-----------|
| **NeoTrack - School Bus Tracking** | Android + iOS | 4.6-4.7 stars | Neosay Technologies and Solutions |
| **NeoTrack Driver App** | Android | Not publicly available rating | Neosay Technologies |
| **NeoTrack Employee App** | Android + iOS | Not publicly available rating | Neosay Technologies |

### 8.1.1 User Reviews Analysis

| Category | Positive Feedback | Negative Feedback |
|----------|------------------|------------------|
| **Tracking** | Real-time tracking works well, helps plan time | Sometimes location doesn't update, delays |
| **Notifications** | Helpful when working correctly | Notifications sometimes delayed or missing |
| **UX** | Simple and accessible | Some users find it confusing initially |
| **Performance** | Generally stable | Occasional crashes reported |
| **Support** | Responsive when contacted | School implementation quality varies |

> **Startup Opportunity:** The most common complaints are about notification reliability and tracking accuracy. These are both server-side issues, not app issues. A well-architected backend with WebSocket push and reliable notification infrastructure would immediately differentiate on the #1 user pain point.

---

## 8.2 Recommended Mobile Architecture

### 8.2.1 Technology Choice: Flutter

| Reason | Explanation |
|--------|-------------|
| **Single Codebase** | One codebase for iOS + Android, 50% less mobile engineering cost |
| **Performance** | Compiles to native code, near-native performance |
| **Rich UI** | Material Design 3 + Cupertino widgets, smooth animations |
| **Hot Reload** | Instant UI changes during development |
| **Maps** | Google Maps / Mapbox Flutter plugins available |
| **Offline** | SQLite / Hive / Isar for local data storage |
| **Push** | firebase_messaging for FCM/APNs |
| **Background** | Background fetch for location updates |

### 8.2.2 App Architecture

```
flutter_app/
├── lib/
│   ├── core/
│   │   ├── api/           # Dio HTTP client, interceptors, retry logic
│   │   ├── auth/          # JWT management, biometric auth, session
│   │   ├── di/            # Dependency injection (get_it)
│   │   ├── theme/         # Design system, colors, typography
│   │   ├── routing/       # GoRouter configuration
│   │   └── utils/         # Common utilities, extensions
│   │
│   ├── features/
│   │   ├── tracking/      # Live map, vehicle tracking, ETA
│   │   ├── notifications/ # Push handling, notification center
│   │   ├── attendance/    # Attendance records, history
│   │   ├── trips/         # Trip schedule, history, details
│   │   ├── profile/       # User profile, settings
│   │   ├── sos/           # Emergency SOS functionality
│   │   └── onboarding/    # First-time user flow
│   │
│   ├── shared/
│   │   ├── widgets/       # Reusable UI components
│   │   ├── models/        # Data models (Freezed)
│   │   └── providers/     # State management (Riverpod)
│   │
│   └── main.dart
│
├── test/                  # Unit + widget tests
├── integration_test/      # Integration tests
└── pubspec.yaml
```

### 8.2.3 Role-Based App Configuration

Instead of separate apps (NeoTrack's approach), build ONE app with role-based UI:

```
Single App → Login → Role Detection → Dynamic UI
├── Parent Role → Tracking tab, Notifications, Child Profile, SOS
├── Driver Role → Trip Management, Navigation, Attendance, SOS
├── Employee Role → Vehicle Tracking, ETA, Trip Schedule, SOS
├── Admin Role → Dashboard, Fleet, Reports, Settings
└── Caretaker Role → Attendance Terminal, Student List, Handover
```

### 8.2.4 Offline-First Strategy

```
┌──────────────────────────────────────────────────────┐
│              OFFLINE-FIRST ARCHITECTURE               │
├──────────────────────────────────────────────────────┤
│                                                       │
│  Online Mode:                                         │
│  ├── WebSocket for real-time tracking                │
│  ├── API calls for CRUD operations                   │
│  ├── Push notifications via FCM/APNs                 │
│  └── Background sync of new data                    │
│                                                       │
│  Offline Mode:                                        │
│  ├── Last known vehicle positions cached locally     │
│  ├── Trip schedules cached for 7 days               │
│  ├── Student list + RFID assignments cached          │
│  ├── Attendance can be marked offline (synced later) │
│  ├── Offline indicator banner shown to user          │
│  ├── Automatic retry queue for failed requests       │
│  └── Emergency SOS works offline (via SMS fallback) │
│                                                       │
│  Sync Strategy:                                       │
│  ├── On app launch: sync critical data              │
│  ├── Every 5 min background fetch: new notifications│
│  ├── On connectivity restored: flush retry queue    │
│  └── Conflict resolution: server-wins for tracking  │
│                                                       │
└──────────────────────────────────────────────────────┘
```

### 8.2.5 Battery Optimization

| Technique | Implementation | Impact |
|-----------|---------------|--------|
| **Efficient location updates** | Use fused location provider, reduce GPS polling when stationary | 30-40% less battery |
| **WebSocket keep-alive** | Periodic ping/pong (30 sec), not continuous polling | 50% less network usage |
| **Image caching** | Cache map tiles and images locally | Less network, faster rendering |
| **Dark mode** | OLED-friendly dark theme | Up to 30% battery savings on OLED |
| **Background limits** | Use WorkManager for deferred tasks | Prevent background drain |
| **Lazy loading** | Load data on demand, not eagerly | Less memory, less processing |

---

> **Startup Note:** NeoTrack has separate apps for parents, drivers, and employees. This creates maintenance overhead (3 codebases to update) and forces users to download the "right" app. A single, role-adaptive app is cleaner, more efficient, and provides a unified brand experience. This is how companies like Uber (driver + rider in separate apps historically) are trending — toward unified platforms.
