# 11 — Security Analysis

> **Classification:** INTERNAL — CONFIDENTIAL  
> **Last Updated:** June 2026

---

## 11.1 NeoTrack Security Posture Assessment

### 11.1.1 Observable Security Headers

`[FACT]` — From HTTP response headers (neotrack.ai):

| Header | Value | Assessment |
|--------|-------|-----------|
| `Strict-Transport-Security` | `max-age=15768000;includeSubdomains` | ✅ GOOD — HSTS enabled, but max-age should be 31536000 (1 year) |
| `Content-Security-Policy` | `object-src 'none'` | ⚠️ MINIMAL — Only blocks Flash/Java applets. Missing script-src, style-src, img-src directives |
| `X-XSS-Protection` | `1; mode=block` | ⚠️ DEPRECATED — This header is deprecated in modern browsers |
| `X-Content-Type-Options` | Not present | ❌ MISSING — Should be `nosniff` |
| `X-Frame-Options` | Not present | ❌ MISSING — Clickjacking vulnerability |
| `Referrer-Policy` | Not present | ❌ MISSING |
| `Permissions-Policy` | Not present | ❌ MISSING |
| `Server` | `Apache/2.4.52 (Ubuntu)` | ❌ BAD — Server version disclosed, should be hidden |

### 11.1.2 Security Score

| Category | Score | Details |
|----------|-------|---------|
| **HTTP Headers** | 3/10 | Major headers missing, server version exposed |
| **TLS Configuration** | `[INFERENCE]` 7/10 | HSTS present, but version details unknown |
| **DNS Security** | 4/10 | No DMARC, DKIM records visible; basic SPF only |
| **CDN/WAF** | 1/10 | No CDN or WAF detected — directly exposed Apache server |
| **Architecture** | 3/10 | Single server, no load balancing, PHP monolith |

---

## 11.2 Threat Model (STRIDE)

```
┌──────────────────────────────────────────────────────────────────────┐
│                    THREAT MODEL - STRIDE                             │
├────────────┬───────────────┬──────────────┬─────────────────────────┤
│ Category   │ Threat        │ Risk Level   │ Mitigation              │
├────────────┼───────────────┼──────────────┼─────────────────────────┤
│ Spoofing   │ Device identity│ HIGH        │ mTLS, device certs      │
│            │ spoofing       │             │                         │
│            │ User credential│ HIGH        │ MFA, rate limiting      │
│            │ theft          │             │                         │
│            │ GPS spoofing   │ MEDIUM      │ Multi-source validation │
├────────────┼───────────────┼──────────────┼─────────────────────────┤
│ Tampering  │ GPS data       │ HIGH        │ Signed payloads, TLS    │
│            │ manipulation   │             │                         │
│            │ RFID card      │ MEDIUM      │ Encrypted RFID, dedup   │
│            │ cloning        │             │                         │
│            │ Firmware        │ HIGH        │ Secure boot, signed FW  │
│            │ modification   │             │                         │
├────────────┼───────────────┼──────────────┼─────────────────────────┤
│ Repudiation│ Driver denies  │ MEDIUM      │ Audit logs, video       │
│            │ route deviation│             │                         │
│            │ Admin denies   │ LOW         │ Comprehensive audit log │
│            │ config change  │             │                         │
├────────────┼───────────────┼──────────────┼─────────────────────────┤
│ Info       │ Child location │ CRITICAL    │ Encryption, access ctrl,│
│ Disclosure │ data leak      │             │ data minimization       │
│            │ Video footage  │ CRITICAL    │ Encrypted storage,      │
│            │ unauthorized   │             │ time-limited access     │
│            │ access         │             │                         │
│            │ API key        │ HIGH        │ Key rotation, vault     │
│            │ exposure       │             │                         │
├────────────┼───────────────┼──────────────┼─────────────────────────┤
│ Denial of  │ Server         │ HIGH        │ CDN, WAF, rate limiting │
│ Service    │ overload       │             │                         │
│            │ MQTT broker    │ HIGH        │ Auth, connection limits │
│            │ flood          │             │                         │
│            │ GPS data       │ MEDIUM      │ Dedup, throttling       │
│            │ flood          │             │                         │
├────────────┼───────────────┼──────────────┼─────────────────────────┤
│ Elevation  │ Parent → Admin │ HIGH        │ RBAC, JWT validation    │
│ of         │ privilege esc  │             │                         │
│ Privilege  │ Driver → All   │ MEDIUM      │ Scope-limited tokens    │
│            │ vehicles       │             │                         │
│            │ Cross-tenant   │ CRITICAL    │ Tenant isolation, row   │
│            │ data access    │             │ level security          │
└────────────┴───────────────┴──────────────┴─────────────────────────┘
```

---

## 11.3 Compliance Requirements

### 11.3.1 Applicable Regulations

| Regulation | Jurisdiction | Applicability | Key Requirements |
|-----------|-------------|--------------|-----------------|
| **DPDP Act 2023** | India | MANDATORY | Consent, data minimization, right to erasure, breach notification within 72 hours, Data Protection Officer appointment |
| **AIS-140** | India | MANDATORY (hardware) | GPS+NavIC, SOS button, tamper-evident, Vahan server integration |
| **COPPA** | USA | IF serving US schools | Verifiable parental consent, data collection limitations for children under 13 |
| **FERPA** | USA | IF serving US schools | Educational records protection, parent access rights |
| **GDPR** | EU/UK | IF serving European clients | Full data protection compliance, DPO, data portability, right to be forgotten |
| **SOC 2 Type II** | Global | RECOMMENDED for enterprise | Security, availability, processing integrity, confidentiality, privacy controls |
| **ISO 27001** | Global | RECOMMENDED | Information security management system |
| **CBSE Guidelines** | India | RECOMMENDED | School-specific safety and tracking requirements |

### 11.3.2 Child Data Protection (Critical)

```
┌──────────────────────────────────────────────────────────────────┐
│                 CHILD DATA PROTECTION FRAMEWORK                   │
├──────────────────────────────────────────────────────────────────┤
│                                                                   │
│  Data Categories for Children:                                    │
│  ├── PII: Name, class, photo, blood group, address               │
│  ├── Location: Real-time GPS position (via bus association)      │
│  ├── Biometric: Face data (if face recognition used)             │
│  ├── Behavioral: Board/deboard patterns, attendance history      │
│  └── Visual: Video/audio recordings from CCTV                   │
│                                                                   │
│  Required Controls:                                               │
│  ├── Verifiable parental consent (DPDP Act + COPPA)             │
│  ├── Purpose limitation (only for transport safety)             │
│  ├── Data minimization (collect only what's necessary)          │
│  ├── Retention limits (delete after purpose fulfilled)          │
│  ├── Access controls (only authorized staff + parents)          │
│  ├── Encryption at rest and in transit                          │
│  ├── Right to erasure (parent can request deletion)             │
│  ├── No profiling or automated decision-making on children      │
│  ├── No third-party data sharing without explicit consent       │
│  └── Annual privacy impact assessment                           │
│                                                                   │
│  Special Considerations:                                          │
│  ├── Video of children = highest sensitivity category            │
│  ├── Location tracking of children = requires enhanced controls │
│  ├── RFID tracking = must not be used for surveillance           │
│  └── Face recognition on children = legally complex, avoid if    │
│       possible or obtain explicit consent                        │
│                                                                   │
└──────────────────────────────────────────────────────────────────┘
```

---

## 11.4 OWASP Top 10 — Application Security

| # | Vulnerability | Risk for Transport Platform | Mitigation |
|---|--------------|---------------------------|------------|
| A01 | **Broken Access Control** | CRITICAL — Multi-tenant, multi-role platform; cross-tenant data leak | Row-level security (RLS) in PostgreSQL, JWT scope validation, automated RBAC testing |
| A02 | **Cryptographic Failures** | HIGH — Child location data, video footage | TLS 1.3, AES-256-GCM at rest, key management via HashiCorp Vault |
| A03 | **Injection** | MEDIUM — CodeIgniter has some built-in protections | Parameterized queries, ORM, input validation, WAF rules |
| A04 | **Insecure Design** | HIGH — Monolithic design limits security boundaries | Security-by-design principles, threat modeling per feature |
| A05 | **Security Misconfiguration** | HIGH — Apache version disclosed, missing headers | Infrastructure as Code, security scanning in CI/CD, CIS benchmarks |
| A06 | **Vulnerable Components** | MEDIUM — PHP/jQuery may have known CVEs | SBOM management, Dependabot/Snyk, automated patching |
| A07 | **Auth Failures** | HIGH — Session management in PHP | JWT with short expiry, refresh token rotation, MFA for admin |
| A08 | **Data Integrity Failures** | MEDIUM — OTA firmware updates | Firmware signing, CI/CD pipeline integrity |
| A09 | **Logging & Monitoring** | HIGH — Likely minimal logging on Linode VPS | ELK stack, OpenTelemetry, SIEM integration |
| A10 | **SSRF** | MEDIUM — If server makes external requests | URL allowlisting, network segmentation, egress filtering |

---

## 11.5 IoT-Specific Security

### 11.5.1 OWASP IoT Top 10

| # | Vulnerability | Applicable to NeoTrack | Risk | Recommendation |
|---|--------------|----------------------|------|---------------|
| I1 | Weak/guessable passwords | Device authentication | HIGH | Per-device X.509 certificates |
| I2 | Insecure network services | MQTT without auth | HIGH | MQTT with TLS + client certs |
| I3 | Insecure ecosystem interfaces | APIs without proper auth | HIGH | API gateway with rate limiting |
| I4 | Lack of secure update mechanism | OTA without signing | CRITICAL | Signed firmware, rollback capability |
| I5 | Insecure/outdated components | Firmware with CVEs | MEDIUM | Regular firmware updates, SBOM |
| I6 | Insufficient privacy protection | Child location data | CRITICAL | Encryption, data minimization |
| I7 | Insecure data transfer | GPS data over network | HIGH | TLS for all communications |
| I8 | Lack of device management | No remote management | MEDIUM | Device management platform |
| I9 | Insecure default settings | Default passwords/configs | HIGH | Unique per-device credentials |
| I10 | Lack of physical hardening | Device tampering | MEDIUM | Tamper-evident enclosures, alerts |

---

## 11.6 Security Architecture for Competing Product

```
┌────────────────────────────────────────────────────────────────────────┐
│                    SECURITY ARCHITECTURE LAYERS                        │
├────────────────────────────────────────────────────────────────────────┤
│                                                                        │
│  Layer 1: PERIMETER                                                    │
│  ├── Cloudflare WAF + DDoS protection                                 │
│  ├── Rate limiting (per-IP, per-user, per-API)                        │
│  ├── Bot detection                                                     │
│  └── Geo-blocking (if required)                                       │
│                                                                        │
│  Layer 2: NETWORK                                                      │
│  ├── VPC with private subnets                                         │
│  ├── Network policies (K8s NetworkPolicy)                             │
│  ├── Service mesh (Istio) with mTLS between services                  │
│  └── Egress filtering (only allow required external endpoints)        │
│                                                                        │
│  Layer 3: APPLICATION                                                  │
│  ├── JWT authentication with RS256 signing                            │
│  ├── RBAC + ABAC (Attribute-Based Access Control)                     │
│  ├── Input validation (Zod/Joi schemas)                               │
│  ├── Output encoding                                                   │
│  ├── CORS strict configuration                                        │
│  ├── CSRF protection                                                   │
│  └── Security headers (full set)                                      │
│                                                                        │
│  Layer 4: DATA                                                         │
│  ├── Encryption at rest (AES-256-GCM, PostgreSQL TDE)                 │
│  ├── Encryption in transit (TLS 1.3 everywhere)                       │
│  ├── Row-level security in PostgreSQL (tenant isolation)              │
│  ├── PII tokenization (sensitive fields)                              │
│  ├── Backup encryption                                                 │
│  └── Key management (HashiCorp Vault / AWS KMS)                      │
│                                                                        │
│  Layer 5: SECRETS                                                      │
│  ├── HashiCorp Vault for all secrets                                  │
│  ├── No secrets in code or environment variables                      │
│  ├── Automatic secret rotation (database passwords, API keys)         │
│  ├── Certificate rotation (Let's Encrypt + auto-renewal)              │
│  └── Device certificate lifecycle management                         │
│                                                                        │
│  Layer 6: MONITORING                                                   │
│  ├── SIEM (Elastic SIEM or Datadog Security)                         │
│  ├── Intrusion detection (Falco for K8s)                              │
│  ├── Anomaly detection on API usage patterns                          │
│  ├── Audit logging (immutable, tamper-proof)                          │
│  └── Incident response runbooks                                       │
│                                                                        │
│  Layer 7: COMPLIANCE                                                   │
│  ├── Automated compliance scanning (Prowler for AWS)                  │
│  ├── DPDP Act compliance framework                                    │
│  ├── Data Processing Agreements (DPA) for sub-processors             │
│  ├── Privacy Impact Assessments (PIA)                                 │
│  ├── Annual penetration testing                                       │
│  └── SOC 2 Type II certification (target Year 2)                     │
│                                                                        │
└────────────────────────────────────────────────────────────────────────┘
```

---

> **CTO Note:** Security is the single biggest risk factor for a platform that tracks children's locations and stores video footage of minors. A single data breach could be company-ending — both from a regulatory perspective (DPDP Act fines) and a reputational perspective (parents will never trust the platform again). Security must be a first-class architectural concern, not an afterthought.

> **Startup Note:** Position security and compliance as a key differentiator from day one. Many competitors in this space have basic security. Being the first vendor to achieve SOC 2 certification in the school transport tracking space would be a powerful enterprise sales tool.
