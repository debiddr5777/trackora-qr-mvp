# 06 — Backend Architecture

> **Classification:** INTERNAL — CONFIDENTIAL  
> **Last Updated:** June 2026

---

## 6.1 NeoTrack's Current Architecture (Inferred)

`[INFERENCE]` `Confidence: HIGH` — Based on HTTP headers, career postings, DNS records, and technology fingerprinting:

```
┌─────────────────────────────────────────────────────────────────────┐
│           NEOTRACK CURRENT ARCHITECTURE (INFERRED)                  │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌─────────────────┐    ┌──────────────────────────────────────┐   │
│  │ Marketing Site   │    │  Tracking Platform                   │   │
│  │ neotrack.ai      │    │  track.neotrack.ai                   │   │
│  │                  │    │                                      │   │
│  │ WordPress +      │    │  PHP (CodeIgniter)                   │   │
│  │ Elementor        │    │  Apache 2.4.52 (Ubuntu)              │   │
│  │ Yoast SEO        │    │  MySQL/MariaDB                       │   │
│  │                  │    │  jQuery + HTML5 + CSS3                │   │
│  │ Linode VPS       │    │  Google Maps API                     │   │
│  │ 172.232.97.77    │    │  Linode VPS                          │   │
│  │ (Singapore)      │    │  139.162.26.113                      │   │
│  └─────────────────┘    └──────────────────────────────────────┘   │
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ External Services                                            │   │
│  │ ├── Twilio (SMS notifications)                              │   │
│  │ ├── Google Workspace (Email)                                │   │
│  │ ├── Zoho (Alt email / CRM)                                  │   │
│  │ ├── Anthropic Claude API (GenAI features)                   │   │
│  │ ├── Google Maps API (Mapping)                               │   │
│  │ └── FCM/APNs (Push notifications)                           │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ Mobile Applications                                          │   │
│  │ ├── Parent App (Android/iOS)                                │   │
│  │ ├── Driver App (Android)                                     │   │
│  │ └── Employee App (Android/iOS)                              │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ IoT Devices                                                  │   │
│  │ ├── GPS Trackers → Raw TCP / MQTT to server                 │   │
│  │ ├── RFID Readers → Via GPS tracker serial                   │   │
│  │ └── MDVR Systems → 4G cloud upload                         │   │
│  └─────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────┘
```

### Key Architectural Observations

| Observation | Evidence | Impact |
|------------|----------|--------|
| **Monolithic PHP application** | CodeIgniter framework, single login.php endpoint | All business logic in one codebase, difficult to scale independently |
| **Single-server hosting** | Linode VPS, separate IPs for site and app | No load balancing, single point of failure |
| **No CDN evidence** | No Cloudflare/AWS CloudFront headers | Slower global access, no DDoS protection |
| **Apache web server** | HTTP Server header | Not the most performant choice for real-time tracking |
| **No WebSocket evidence** | `[INFERENCE]` — likely polling-based tracking | Higher latency, more server load vs. WebSocket push |
| **HSTS enabled** | Strict-Transport-Security header present | ✅ Good security practice |
| **CSP present** | Content-Security-Policy: object-src 'none' | ✅ Basic CSP, but minimal |
| **XSS Protection** | X-XSS-Protection: 1; mode=block | ✅ Present but deprecated header |

---

## 6.2 Recommended Architecture for Competing Product

### 6.2.1 High-Level System Architecture

```mermaid
graph TB
    subgraph "Client Layer"
        WEB[Admin Dashboard<br/>React + TypeScript]
        PARENT[Parent App<br/>Flutter]
        DRIVER[Driver App<br/>Flutter]
        EMP[Employee App<br/>Flutter]
    end
    
    subgraph "Edge / CDN"
        CDN[Cloudflare / AWS CloudFront]
        WAF[Web Application Firewall]
    end
    
    subgraph "API Gateway"
        KONG[Kong / AWS API Gateway]
        AUTH[Auth Service<br/>JWT + OAuth2]
        RATE[Rate Limiter]
    end
    
    subgraph "Application Services (K8s)"
        TRACK[Tracking Service<br/>Go - High Performance]
        ROUTE[Route Service<br/>Python - ML]
        ALERT[Alert Engine<br/>Go - Low Latency]
        NOTIFY[Notification Service<br/>Node.js]
        RFID[RFID Processing<br/>Go]
        USER[User Service<br/>Node.js / FastAPI]
        REPORT[Reporting Service<br/>Python]
        AI[AI Service<br/>Python - LangChain]
        VIDEO[Video Service<br/>Go]
        FLEET[Fleet Service<br/>Node.js]
    end
    
    subgraph "Data Layer"
        PG[(PostgreSQL<br/>Primary DB)]
        TS[(TimescaleDB<br/>GPS Time-Series)]
        REDIS[(Redis<br/>Cache + Pub/Sub)]
        KAFKA[Apache Kafka<br/>Event Streaming]
        S3[(S3 / MinIO<br/>Video + Blob Storage)]
        ES[(Elasticsearch<br/>Search + Logs)]
        CLICK[(ClickHouse<br/>Analytics)]
    end
    
    subgraph "IoT Ingestion"
        MQTT_B[EMQX MQTT Broker<br/>Clustered]
        TCP_GW[TCP Gateway<br/>Protocol Translation]
        INGEST[Ingestion Service<br/>Go - High Throughput]
    end
    
    subgraph "IoT Devices"
        GPS[GPS Trackers]
        RFID_DEV[RFID Readers]
        MDVR[MDVR / Cameras]
        DASH[AI Dashcams]
    end
    
    WEB --> CDN
    PARENT --> CDN
    DRIVER --> CDN
    EMP --> CDN
    CDN --> WAF --> KONG
    KONG --> AUTH
    KONG --> TRACK & ROUTE & ALERT & NOTIFY & RFID & USER & REPORT & AI & VIDEO & FLEET
    
    GPS --> MQTT_B
    GPS --> TCP_GW
    RFID_DEV --> GPS
    MDVR --> VIDEO
    DASH --> VIDEO
    MQTT_B --> INGEST
    TCP_GW --> INGEST
    INGEST --> KAFKA
    
    KAFKA --> TRACK & ALERT & RFID & REPORT
    TRACK --> TS & REDIS
    ALERT --> REDIS & NOTIFY
    USER --> PG
    REPORT --> CLICK
    AI --> ES & PG
    VIDEO --> S3
    FLEET --> PG
    NOTIFY --> REDIS
    ROUTE --> PG & REDIS
```

### 6.2.2 Technology Choice Justification

| Component | Technology | Why NOT NeoTrack's Choice | Why This |
|-----------|-----------|--------------------------|----------|
| **API Framework** | Go (Tracking), FastAPI (User), Node.js (Notification) | PHP/CodeIgniter is slow for real-time, poor concurrency | Go handles 100K+ concurrent connections; FastAPI has best Python DX; Node.js is ideal for I/O-heavy notification work |
| **Database (Primary)** | PostgreSQL | MySQL lacks advanced features (JSONB, full-text, CTEs) | Industry standard, superior for complex queries, RBAC, and extensibility |
| **Database (Time-Series)** | TimescaleDB | MySQL cannot handle billions of GPS records efficiently | Purpose-built for time-series IoT data, automatic partitioning, compression |
| **Cache** | Redis | `[INFERENCE]` NeoTrack likely uses PHP sessions | Sub-millisecond latency, pub/sub for real-time, sorted sets for leaderboards |
| **Message Queue** | Apache Kafka | `[INFERENCE]` NeoTrack likely uses synchronous processing | Event sourcing, replay capability, exactly-once semantics, massive throughput |
| **Search** | Elasticsearch | Not available in PHP/CodeIgniter stack | Full-text search, log aggregation, geospatial queries |
| **Analytics** | ClickHouse | Not available | Column-oriented, handles billions of rows, sub-second queries |
| **MQTT Broker** | EMQX | `[INFERENCE]` Unknown | Enterprise-grade, clustered, 10M+ connections, rule engine |
| **Object Storage** | S3 / MinIO | Linode block storage | Unlimited capacity for video, cost-effective, lifecycle policies |
| **Container Orchestration** | Kubernetes | Bare VPS | Auto-scaling, self-healing, rolling deployments, infrastructure as code |
| **Frontend** | React + TypeScript | jQuery + raw HTML/CSS | Component-based, type-safe, massive ecosystem, superior DX |
| **Mobile** | Flutter | Native (Java/Kotlin + Swift) | Single codebase for iOS + Android, hot reload, beautiful UI |

---

## 6.3 Microservices Design

### 6.3.1 Service Catalog

| Service | Language | Responsibilities | DB | Queue |
|---------|----------|-----------------|-----|-------|
| **tracking-service** | Go | GPS data ingestion, real-time position, route tracking | TimescaleDB | Kafka consumer |
| **alert-engine** | Go | Rule evaluation, threshold checks, alert generation | Redis | Kafka consumer |
| **notification-service** | Node.js | SMS (Twilio), Push (FCM/APNs), WhatsApp, Email | PostgreSQL | Kafka consumer |
| **user-service** | FastAPI | User CRUD, authentication, RBAC, organization management | PostgreSQL | — |
| **route-service** | Python | Route optimization, clustering, ML predictions | PostgreSQL, Redis | Kafka consumer |
| **rfid-service** | Go | RFID event processing, attendance logging | PostgreSQL | Kafka consumer |
| **fleet-service** | Node.js | Vehicle management, device registry, maintenance | PostgreSQL | — |
| **report-service** | Python | Report generation, analytics, data aggregation | ClickHouse, PostgreSQL | Kafka consumer |
| **ai-service** | Python | GenAI chat, predictive analytics, anomaly detection | PostgreSQL, Elasticsearch | — |
| **video-service** | Go | Video ingestion, transcoding, storage management | S3/MinIO | Kafka consumer |
| **auth-service** | Go | JWT issuance, token refresh, OAuth2, SSO | PostgreSQL, Redis | — |
| **gateway-service** | Kong/Envoy | API routing, rate limiting, request transformation | — | — |
| **iot-gateway** | Go | MQTT/TCP protocol translation, device authentication | Redis | Kafka producer |

### 6.3.2 Inter-Service Communication

```
┌──────────────────────────────────────────────────────────────┐
│           COMMUNICATION PATTERNS                              │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  Synchronous (Request/Response):                             │
│  ├── Client → API Gateway → Service (REST/gRPC)             │
│  ├── Service → Service (gRPC for internal calls)            │
│  └── Example: User login, vehicle lookup, route query       │
│                                                               │
│  Asynchronous (Event-Driven):                                │
│  ├── IoT Device → MQTT Broker → Kafka → Services            │
│  ├── Service → Kafka → Service (events)                      │
│  └── Example: GPS data → Alert evaluation → Notification    │
│                                                               │
│  Real-Time (Push):                                            │
│  ├── Server → WebSocket → Client (live tracking)            │
│  ├── Server → SSE → Client (dashboard updates)              │
│  └── Server → FCM/APNs → Mobile (push notifications)        │
│                                                               │
│  Batch (Scheduled):                                           │
│  ├── Report generation (daily/weekly/monthly)                │
│  ├── Route optimization (nightly)                            │
│  └── Analytics aggregation (hourly)                          │
└──────────────────────────────────────────────────────────────┘
```

---

## 6.4 Real-Time Tracking Architecture

```mermaid
sequenceDiagram
    participant GPS as GPS Tracker
    participant MQTT as MQTT Broker (EMQX)
    participant IOT as IoT Gateway (Go)
    participant KAFKA as Apache Kafka
    participant TRACK as Tracking Service
    participant ALERT as Alert Engine
    participant CACHE as Redis
    participant WS as WebSocket Server
    participant APP as Parent/Admin App
    participant TS as TimescaleDB

    GPS->>MQTT: Publish GPS data (every 5 sec)
    MQTT->>IOT: Forward to IoT Gateway
    IOT->>IOT: Validate device auth, parse packet
    IOT->>KAFKA: Produce to 'gps-events' topic
    
    par Tracking Pipeline
        KAFKA->>TRACK: Consume GPS event
        TRACK->>CACHE: Update latest position (Redis GEO)
        TRACK->>TS: Persist to TimescaleDB (batch insert)
        TRACK->>CACHE: Update ETA calculations
    and Alert Pipeline
        KAFKA->>ALERT: Consume GPS event
        ALERT->>ALERT: Evaluate rules (speed, geofence, route deviation)
        alt Alert triggered
            ALERT->>KAFKA: Produce to 'alerts' topic
            KAFKA->>TRACK: Update tracking state
        end
    end
    
    CACHE-->>WS: Pub/Sub: position update
    WS-->>APP: WebSocket push: new position
    
    APP->>WS: Subscribe to vehicle ID
    WS->>CACHE: Get latest position
    CACHE-->>WS: Return position
    WS-->>APP: Initial position data
```

---

## 6.5 Authentication & Authorization

### 6.5.1 Authentication Flow

```mermaid
sequenceDiagram
    participant User as User (App/Web)
    participant GW as API Gateway
    participant AUTH as Auth Service
    participant DB as PostgreSQL
    participant REDIS as Redis

    User->>GW: POST /auth/login {email, password}
    GW->>AUTH: Forward login request
    AUTH->>DB: Verify credentials (bcrypt)
    alt Credentials valid
        AUTH->>AUTH: Generate JWT (access + refresh)
        AUTH->>REDIS: Store refresh token (TTL: 30 days)
        AUTH-->>GW: {access_token, refresh_token, user_profile}
        GW-->>User: 200 OK + tokens
    else Invalid
        AUTH-->>GW: 401 Unauthorized
        GW-->>User: 401 Unauthorized
    end

    Note over User: Subsequent requests
    User->>GW: GET /api/vehicles (Authorization: Bearer <token>)
    GW->>GW: Validate JWT signature + expiry
    GW->>GW: Extract user_id, org_id, role from JWT claims
    GW->>AUTH: Check token not revoked (Redis lookup)
    GW->>GW: Apply RBAC policy
    alt Authorized
        GW->>GW: Route to appropriate service
    else Forbidden
        GW-->>User: 403 Forbidden
    end
```

### 6.5.2 RBAC Permission Matrix

| Permission | Super Admin | Org Admin | Transport Mgr | Driver | Parent | Employee |
|-----------|:-----------:|:---------:|:-------------:|:------:|:------:|:--------:|
| Manage Organizations | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ |
| Manage Users | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ |
| Manage Vehicles | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ |
| Manage Routes | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ |
| View Live Tracking | ✅ | ✅ | ✅ | ✅(own) | ✅(child) | ✅(own) |
| View Playback | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ |
| View Reports | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ |
| View CCTV | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ |
| Trigger SOS | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ |
| Manage Alerts | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ |
| View Attendance | ✅ | ✅ | ✅ | ❌ | ✅(child) | ✅(own) |
| Manage Roster | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ |
| Export Data | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ |
| System Config | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ |

---

## 6.6 Caching Strategy

| Cache Layer | Technology | Data | TTL | Purpose |
|-------------|-----------|------|-----|---------|
| **L1 - Application** | In-memory (Go map) | Hot vehicle positions | 5 sec | Sub-ms access for WebSocket broadcasts |
| **L2 - Distributed** | Redis | Latest positions, ETAs, user sessions | 30-300 sec | Shared state across service instances |
| **L3 - CDN** | CloudFront/Cloudflare | Static assets, API responses | 60-3600 sec | Reduce origin load |
| **L4 - Database** | PostgreSQL query cache | Frequently accessed queries | Query-dependent | Reduce DB load |

### Redis Data Structures

```
# Latest vehicle position (Redis GEO)
GEOADD vehicles:positions <longitude> <latitude> <vehicle_id>

# Vehicle metadata cache (Redis Hash)
HSET vehicle:<id> lat <lat> lng <lng> speed <speed> heading <heading> ts <timestamp>

# Active trips (Redis Sorted Set)
ZADD trips:active <start_timestamp> <trip_id>

# User sessions (Redis String with TTL)
SET session:<token> <user_json> EX 86400

# Rate limiting (Redis String with TTL)
INCR rate:<user_id>:<endpoint> EX 60

# ETA cache (Redis Hash)
HSET eta:<route_id>:<stop_id> eta_seconds <seconds> last_updated <timestamp>

# Pub/Sub channels (Redis Pub/Sub)
PUBLISH tracking:<vehicle_id> <position_json>
SUBSCRIBE tracking:<vehicle_id>
```

---

## 6.7 Scaling Strategy

### 6.7.1 Scale Targets

| Scale | Schools | Vehicles | GPS Events/sec | Users | Storage/year |
|-------|---------|----------|-----------------|-------|-------------|
| **Phase 1** | 100 | 1,000 | 200 | 50K | 500 GB |
| **Phase 2** | 1,000 | 10,000 | 2,000 | 500K | 5 TB |
| **Phase 3** | 10,000 | 100,000 | 20,000 | 5M | 50 TB |
| **Phase 4** | 50,000 | 500,000 | 100,000 | 25M | 250 TB |

### 6.7.2 Horizontal Scaling Plan

| Component | Scaling Strategy | Phase 1 | Phase 3 |
|-----------|-----------------|---------|---------|
| **IoT Gateway** | Horizontal (stateless) | 2 pods | 20 pods |
| **Tracking Service** | Horizontal (stateless) | 2 pods | 15 pods |
| **Alert Engine** | Horizontal (Kafka partitions) | 2 pods | 10 pods |
| **MQTT Broker** | EMQX cluster | 2 nodes | 10 nodes |
| **PostgreSQL** | Read replicas + Citus | 1 primary | 1 primary + 4 read + sharding |
| **TimescaleDB** | Multi-node + compression | 1 node | 5 nodes |
| **Redis** | Redis Cluster | 3 nodes | 9 nodes |
| **Kafka** | Partition scaling | 3 brokers | 12 brokers |
| **Elasticsearch** | Cluster scaling | 3 nodes | 9 nodes |

---

## 6.8 Disaster Recovery

```
┌──────────────────────────────────────────────────────────────────┐
│                  DISASTER RECOVERY PLAN                           │
├──────────────────────────────────────────────────────────────────┤
│                                                                   │
│  RPO (Recovery Point Objective): < 1 minute                      │
│  RTO (Recovery Time Objective): < 15 minutes                     │
│                                                                   │
│  Multi-Region Architecture:                                       │
│  ├── Primary: AWS Mumbai (ap-south-1)                            │
│  ├── Secondary: AWS Singapore (ap-southeast-1)                   │
│  └── Tertiary: AWS Bahrain (me-south-1) — for MENA              │
│                                                                   │
│  Database Replication:                                            │
│  ├── PostgreSQL: Synchronous replication to standby              │
│  ├── TimescaleDB: Async replication (1-min lag acceptable)       │
│  ├── Redis: Redis Cluster with cross-region replicas             │
│  └── Kafka: MirrorMaker 2 for cross-region replication           │
│                                                                   │
│  Backup Strategy:                                                 │
│  ├── Full DB backup: Daily (stored in S3, encrypted)             │
│  ├── Incremental backup: Hourly                                   │
│  ├── WAL archiving: Continuous (for point-in-time recovery)      │
│  ├── Retention: 90 days for backups, 1 year for archives         │
│  └── Recovery testing: Monthly automated DR drill                │
│                                                                   │
│  Failover Process:                                                │
│  ├── Automated health checks every 10 seconds                   │
│  ├── Auto-failover for stateless services (K8s)                 │
│  ├── Semi-auto failover for databases (PgBouncer + Patroni)     │
│  └── DNS failover via Route53 health checks                     │
│                                                                   │
└──────────────────────────────────────────────────────────────────┘
```

---

> **CTO Note:** NeoTrack's single-server Linode architecture is their biggest technical vulnerability. A server failure means ALL customers go offline simultaneously. Our architecture must be designed for zero-downtime from day one. This is not over-engineering — for a safety-critical system (school bus tracking), downtime is unacceptable.

> **Engineering Note:** The choice of Go for high-throughput services (tracking, alerts, IoT gateway) is critical. A single Go process can handle 100K+ concurrent WebSocket connections, compared to PHP's process-per-request model. This alone gives us 100x better resource efficiency for real-time tracking.

> **Scalability Note:** The TimescaleDB choice for GPS time-series data is crucial. At 10,000 schools with 100,000 vehicles, each transmitting every 5 seconds, we're processing 20,000 GPS events per second — approximately 1.7 billion events per day. TimescaleDB's automatic partitioning, compression (90%+), and continuous aggregation make this manageable. MySQL or PostgreSQL without time-series extensions would collapse under this load.
