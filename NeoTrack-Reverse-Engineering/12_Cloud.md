# 12 — Cloud Infrastructure

> **Classification:** INTERNAL — CONFIDENTIAL  
> **Last Updated:** June 2026

---

## 12.1 NeoTrack's Current Infrastructure

`[FACT]` — From DNS and HTTP analysis:

| Component | Current | Evidence |
|-----------|---------|---------|
| **Hosting Provider** | Linode (Akamai Cloud) | NS records → ns1-5.linode.com |
| **Marketing Site** | Linode VPS, Singapore (172.232.97.77) | DNS A record |
| **Tracking Platform** | Linode VPS (139.162.26.113) | DNS A record for track.neotrackweb.com |
| **CDN** | None detected | No CDN headers in HTTP response |
| **WAF** | None detected | Direct Apache exposure |
| **Load Balancer** | None detected | Single server response |
| **SSL** | Let's Encrypt (likely) | `[INFERENCE]` Standard for Linode |

> **CTO Note:** Running a safety-critical platform (school bus tracking) on a single Linode VPS without a CDN, WAF, or load balancer is a significant operational risk. A single server failure means ALL 650+ schools lose tracking simultaneously. This is the single most important competitive advantage to build from day one.

---

## 12.2 Recommended Cloud Architecture (AWS)

```
┌───────────────────────────────────────────────────────────────────────┐
│                       AWS CLOUD ARCHITECTURE                          │
├───────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  Region: ap-south-1 (Mumbai) — Primary                               │
│  Region: ap-southeast-1 (Singapore) — DR                             │
│                                                                       │
│  ┌─────────────────────────────────────────────────────────────┐     │
│  │ Edge Layer                                                   │     │
│  │ ├── CloudFront CDN (static assets, API caching)             │     │
│  │ ├── AWS WAF (OWASP rules, rate limiting, geo-blocking)      │     │
│  │ ├── Route 53 (DNS, health checks, failover)                 │     │
│  │ └── AWS Shield Advanced (DDoS protection)                   │     │
│  └─────────────────────────────────────────────────────────────┘     │
│                                                                       │
│  ┌─────────────────────────────────────────────────────────────┐     │
│  │ Compute Layer (EKS)                                          │     │
│  │ ├── EKS Cluster (Kubernetes 1.30+)                          │     │
│  │ ├── Node Groups:                                             │     │
│  │ │   ├── System: t3.medium (3 nodes) — K8s system pods       │     │
│  │ │   ├── Application: c6g.xlarge (3-10 nodes, auto-scaled)  │     │
│  │ │   ├── IoT: c6g.2xlarge (2-8 nodes) — MQTT, GPS ingestion│     │
│  │ │   └── ML: g5.xlarge (1-2 nodes) — ML inference            │     │
│  │ ├── Istio service mesh (mTLS, traffic management)           │     │
│  │ └── Karpenter (intelligent auto-scaling)                    │     │
│  └─────────────────────────────────────────────────────────────┘     │
│                                                                       │
│  ┌─────────────────────────────────────────────────────────────┐     │
│  │ Data Layer                                                    │     │
│  │ ├── RDS PostgreSQL (Multi-AZ, db.r6g.xlarge)               │     │
│  │ ├── TimescaleDB on EC2 (dedicated, i3en.xlarge)             │     │
│  │ ├── ElastiCache Redis Cluster (cache.r6g.large, 6 nodes)   │     │
│  │ ├── Amazon MSK (Kafka, 3-6 brokers)                        │     │
│  │ ├── OpenSearch (3 nodes, logs + search)                     │     │
│  │ ├── S3 (video storage, backups, static assets)              │     │
│  │ └── Secrets Manager / Parameter Store                       │     │
│  └─────────────────────────────────────────────────────────────┘     │
│                                                                       │
│  ┌─────────────────────────────────────────────────────────────┐     │
│  │ IoT Layer                                                     │     │
│  │ ├── EMQX on EKS (MQTT broker, 2-10 nodes)                  │     │
│  │ ├── NLB (Network Load Balancer) for MQTT (port 8883)        │     │
│  │ ├── IoT Gateway service on EKS                              │     │
│  │ └── AWS IoT Core (optional, for device management)          │     │
│  └─────────────────────────────────────────────────────────────┘     │
│                                                                       │
│  ┌─────────────────────────────────────────────────────────────┐     │
│  │ Monitoring & Observability                                    │     │
│  │ ├── Prometheus + Grafana (metrics)                          │     │
│  │ ├── OpenTelemetry (distributed tracing)                     │     │
│  │ ├── Loki (log aggregation)                                  │     │
│  │ ├── PagerDuty (alerting + on-call)                          │     │
│  │ └── AWS CloudWatch (infrastructure metrics)                 │     │
│  └─────────────────────────────────────────────────────────────┘     │
│                                                                       │
└───────────────────────────────────────────────────────────────────────┘
```

---

## 12.3 Cost Estimation

### Phase 1 (100 schools, 1,000 vehicles)

| Service | Specs | Monthly Cost (USD) |
|---------|-------|-------------------|
| EKS Cluster | 3 control plane | $73 |
| EC2 (app nodes) | 3x c6g.xlarge | $370 |
| EC2 (IoT nodes) | 2x c6g.xlarge | $245 |
| RDS PostgreSQL | db.r6g.large, Multi-AZ | $400 |
| TimescaleDB (EC2) | i3en.xlarge | $400 |
| ElastiCache Redis | 3x cache.r6g.large | $460 |
| MSK (Kafka) | 3x kafka.m5.large | $520 |
| S3 | 500 GB | $12 |
| CloudFront | 100 GB transfer | $10 |
| Route 53 | DNS + health checks | $10 |
| NAT Gateway | 2 AZs | $65 |
| Misc (monitoring, logs) | Various | $100 |
| **TOTAL** | — | **~$2,665/month** |
| **INR Equivalent** | — | **~₹2.2L/month** |

### Phase 3 (10,000 schools, 100,000 vehicles)

| Estimated monthly cost | **~$25,000-35,000/month (~₹21-29L/month)** |

> **Business Note:** At ₹2.2L/month cloud cost for 1,000 vehicles charging ₹800/vehicle/month, the infrastructure cost is <3% of revenue. This is excellent unit economics. Even at 100,000 vehicles, infrastructure remains <5% of revenue.

---

> **Engineering Note:** Starting on AWS (not Linode) ensures access to managed services (RDS, ElastiCache, MSK, EKS) that dramatically reduce operational burden. A 2-person DevOps team can manage this infrastructure, vs. the 5-6 people needed to run equivalent services on bare metal Linode VPS instances.
