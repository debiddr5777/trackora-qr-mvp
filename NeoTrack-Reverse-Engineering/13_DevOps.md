# 13 — DevOps & CI/CD

> **Classification:** INTERNAL — CONFIDENTIAL  
> **Last Updated:** June 2026

---

## 13.1 CI/CD Pipeline

```mermaid
graph LR
    A[Developer Push] --> B[GitHub Actions]
    B --> C{Lint + Type Check}
    C --> |Pass| D{Unit Tests}
    C --> |Fail| X[Block Merge]
    D --> |Pass| E{Integration Tests}
    D --> |Fail| X
    E --> |Pass| F[Build Docker Images]
    F --> G[Push to ECR]
    G --> H{Environment}
    H --> |Dev| I[Deploy to Dev K8s]
    H --> |Staging| J[Deploy to Staging K8s]
    H --> |Production| K{Canary Deploy}
    K --> L[5% Traffic]
    L --> M{Health Check OK?}
    M --> |Yes| N[25% → 50% → 100%]
    M --> |No| O[Auto Rollback]
    I --> P[Smoke Tests]
    J --> Q[E2E Tests + Load Tests]
```

### 13.1.1 GitHub Actions Workflow

```yaml
# .github/workflows/deploy.yml
name: Build, Test, Deploy

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main]

jobs:
  lint-and-test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Lint (Go)
        run: golangci-lint run ./...
      - name: Lint (TypeScript)
        run: npx eslint --ext .ts,.tsx .
      - name: Unit Tests
        run: go test ./... -race -coverprofile=coverage.out
      - name: Frontend Tests
        run: npx vitest run --coverage

  security-scan:
    runs-on: ubuntu-latest
    steps:
      - name: SAST (Semgrep)
        uses: semgrep/semgrep-action@v1
      - name: Dependency Audit
        run: npm audit --audit-level=high
      - name: Container Scan (Trivy)
        uses: aquasecurity/trivy-action@master

  build-and-push:
    needs: [lint-and-test, security-scan]
    runs-on: ubuntu-latest
    steps:
      - name: Build Docker Images
        run: docker build -t $ECR_REPO:$GITHUB_SHA .
      - name: Push to ECR
        run: docker push $ECR_REPO:$GITHUB_SHA

  deploy:
    needs: build-and-push
    runs-on: ubuntu-latest
    steps:
      - name: Deploy with Helm
        run: |
          helm upgrade --install $SERVICE_NAME ./charts/$SERVICE_NAME \
            --set image.tag=$GITHUB_SHA \
            --namespace production \
            --wait --timeout 300s
```

---

## 13.2 Infrastructure as Code

| Tool | Purpose |
|------|---------|
| **Terraform** | AWS infrastructure provisioning (EKS, RDS, MSK, VPC, etc.) |
| **Helm** | Kubernetes application packaging and deployment |
| **Kustomize** | Environment-specific K8s configuration overlays |
| **ArgoCD** | GitOps continuous delivery for Kubernetes |

### Terraform Module Structure

```
terraform/
├── modules/
│   ├── eks/           # EKS cluster, node groups, IAM
│   ├── rds/           # PostgreSQL RDS instances
│   ├── elasticache/   # Redis cluster
│   ├── msk/           # Kafka (MSK) cluster
│   ├── s3/            # S3 buckets for video, backups
│   ├── vpc/           # VPC, subnets, security groups
│   ├── cdn/           # CloudFront distribution
│   └── monitoring/    # Prometheus, Grafana, alerting
├── environments/
│   ├── dev/           # Dev environment variables
│   ├── staging/       # Staging environment
│   └── production/    # Production environment
└── main.tf
```

---

## 13.3 Monitoring & Observability

### 13.3.1 Metrics Stack

```
┌──────────────────────────────────────────────────────┐
│              OBSERVABILITY STACK                      │
├──────────────────────────────────────────────────────┤
│                                                       │
│  Metrics:     Prometheus → Grafana                   │
│  Logs:        OpenTelemetry → Loki → Grafana         │
│  Traces:      OpenTelemetry → Tempo → Grafana        │
│  Alerts:      Grafana Alerting → PagerDuty/Slack     │
│  Uptime:      Grafana Synthetic Monitoring           │
│  APM:         OpenTelemetry SDK in all services      │
│                                                       │
└──────────────────────────────────────────────────────┘
```

### 13.3.2 Key Dashboards

| Dashboard | Metrics |
|-----------|---------|
| **Platform Health** | Request rate, error rate, latency (p50/p95/p99), uptime |
| **IoT Ingestion** | GPS events/sec, MQTT connections, message queue lag |
| **Tracking** | Active vehicles, position update latency, WebSocket connections |
| **Alerts** | Alert volume, response time, false positive rate |
| **Database** | Query latency, connection pool, replication lag, storage |
| **Business** | Active schools, daily trips, attendance events, revenue |

### 13.3.3 Critical SLOs (Service Level Objectives)

| SLO | Target | Measurement |
|-----|--------|-------------|
| **Platform Availability** | 99.9% | Uptime per calendar month |
| **API Latency (p95)** | <500ms | 95th percentile response time |
| **GPS Processing Latency** | <2 seconds | Device → Map update on client |
| **Notification Delivery** | <30 seconds | Event → Push notification delivery |
| **MQTT Connection Success** | >99.5% | Successful device connections |
| **Data Durability** | 99.999999% | No data loss for GPS + attendance |

---

## 13.4 Deployment Strategy

| Strategy | Use Case | Rollback Time |
|----------|----------|---------------|
| **Canary Deployment** | Production releases — 5% → 25% → 50% → 100% | <2 minutes |
| **Blue-Green** | Major version upgrades, database migrations | <5 minutes |
| **Rolling Update** | Minor patches, config changes | <1 minute |
| **Feature Flags** | New feature rollout per customer | Instant (flag toggle) |

---

> **CTO Note:** NeoTrack's DevOps maturity is likely minimal — manual deployments to Linode VPS, no automated testing in pipeline, no canary deployments. This means they risk breaking production with every deployment. A fully automated CI/CD pipeline with canary deployments and automated rollback is not just a nice-to-have — it's essential for a platform that schools depend on every day.
