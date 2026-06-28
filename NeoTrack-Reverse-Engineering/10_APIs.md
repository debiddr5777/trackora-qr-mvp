# 10 — API Design

> **Classification:** INTERNAL — CONFIDENTIAL  
> **Last Updated:** June 2026

---

## 10.1 API Design Principles

| Principle | Implementation |
|-----------|---------------|
| REST Level 3 (HATEOAS) | Links in responses for discoverability |
| Versioned | `/api/v1/`, `/api/v2/` |
| JSON API | Consistent envelope: `{data, meta, errors}` |
| Rate Limited | Per-user, per-endpoint rate limiting |
| Paginated | Cursor-based pagination for lists |
| Authenticated | JWT Bearer tokens, refresh token rotation |
| Documented | OpenAPI 3.1 spec, auto-generated docs |

---

## 10.2 Authentication Endpoints

```
POST   /api/v1/auth/login              # Email + password login
POST   /api/v1/auth/login/otp          # OTP-based login (mobile)
POST   /api/v1/auth/refresh            # Refresh access token
POST   /api/v1/auth/logout             # Revoke tokens
POST   /api/v1/auth/forgot-password    # Initiate password reset
POST   /api/v1/auth/reset-password     # Complete password reset
POST   /api/v1/auth/verify-otp         # Verify OTP
GET    /api/v1/auth/me                  # Get current user profile
PUT    /api/v1/auth/me                  # Update current user profile
POST   /api/v1/auth/change-password    # Change password (authenticated)
```

### Login Request/Response

```json
// POST /api/v1/auth/login
// Request
{
  "email": "admin@school.com",
  "password": "secureP@ss123"
}

// Response 200 OK
{
  "data": {
    "access_token": "eyJhbGciOiJSUzI1NiIs...",
    "refresh_token": "dGhpcyBpcyBhIHJlZnJl...",
    "token_type": "Bearer",
    "expires_in": 3600,
    "user": {
      "id": "550e8400-e29b-41d4-a716-446655440000",
      "email": "admin@school.com",
      "name": "Rajesh Kumar",
      "role": "org_admin",
      "organization": {
        "id": "660e8400-e29b-41d4-a716-446655440000",
        "name": "Delhi Public School",
        "type": "school"
      }
    }
  }
}

// Response 401 Unauthorized
{
  "errors": [{
    "code": "AUTH_INVALID_CREDENTIALS",
    "message": "Invalid email or password"
  }]
}
```

### JWT Claims Structure

```json
{
  "sub": "550e8400-e29b-41d4-a716-446655440000",
  "email": "admin@school.com",
  "org_id": "660e8400-e29b-41d4-a716-446655440000",
  "role": "org_admin",
  "permissions": ["vehicles:read", "vehicles:write", "routes:read", "routes:write"],
  "iat": 1719561600,
  "exp": 1719565200,
  "iss": "tracking.ourproduct.com"
}
```

---

## 10.3 Organization & User Management

```
# Organizations
GET    /api/v1/organizations                    # List orgs (super admin)
POST   /api/v1/organizations                    # Create org
GET    /api/v1/organizations/:id                # Get org details
PUT    /api/v1/organizations/:id                # Update org
DELETE /api/v1/organizations/:id                # Soft delete org

# Users
GET    /api/v1/users                            # List users (org-scoped)
POST   /api/v1/users                            # Create user
GET    /api/v1/users/:id                        # Get user
PUT    /api/v1/users/:id                        # Update user
DELETE /api/v1/users/:id                        # Deactivate user
POST   /api/v1/users/bulk-import                # CSV/Excel import

# Students
GET    /api/v1/students                         # List students
POST   /api/v1/students                         # Create student
GET    /api/v1/students/:id                     # Get student with parent info
PUT    /api/v1/students/:id                     # Update student
DELETE /api/v1/students/:id                     # Deactivate
POST   /api/v1/students/bulk-import             # Bulk import from school ERP
GET    /api/v1/students/:id/attendance          # Student attendance history
POST   /api/v1/students/:id/rfid               # Assign RFID card
```

---

## 10.4 Vehicle & Fleet Management

```
# Vehicles
GET    /api/v1/vehicles                         # List vehicles
POST   /api/v1/vehicles                         # Register vehicle
GET    /api/v1/vehicles/:id                     # Get vehicle details
PUT    /api/v1/vehicles/:id                     # Update vehicle
DELETE /api/v1/vehicles/:id                     # Deactivate
GET    /api/v1/vehicles/:id/position            # Get current position
GET    /api/v1/vehicles/:id/history             # GPS history (date range)
GET    /api/v1/vehicles/:id/trips               # Trip history
GET    /api/v1/vehicles/:id/alerts              # Alert history
GET    /api/v1/vehicles/:id/devices             # List devices on vehicle

# Devices
GET    /api/v1/devices                          # List devices
POST   /api/v1/devices                          # Register device
GET    /api/v1/devices/:id                      # Get device details
PUT    /api/v1/devices/:id                      # Update device config
POST   /api/v1/devices/:id/command              # Send command to device
GET    /api/v1/devices/:id/status               # Device health status
POST   /api/v1/devices/:id/firmware             # Trigger OTA update
```

---

## 10.5 Tracking & Real-Time

```
# Live Tracking
GET    /api/v1/tracking/live                    # All vehicles live positions (org-scoped)
GET    /api/v1/tracking/live/:vehicle_id        # Single vehicle live position
GET    /api/v1/tracking/history/:vehicle_id     # Historical track (query params: from, to)
GET    /api/v1/tracking/playback/:vehicle_id    # Playback data with interpolation
GET    /api/v1/tracking/eta/:vehicle_id/:stop_id  # ETA for vehicle to specific stop

# WebSocket Endpoints
WS     /ws/tracking/:vehicle_id                 # Real-time position updates
WS     /ws/alerts                               # Real-time alert stream
WS     /ws/dashboard                            # Dashboard metrics stream
```

---

## 10.6 Routes & Trips

```
# Routes
GET    /api/v1/routes                           # List routes
POST   /api/v1/routes                           # Create route
GET    /api/v1/routes/:id                       # Get route with stops
PUT    /api/v1/routes/:id                       # Update route
DELETE /api/v1/routes/:id                       # Delete route
POST   /api/v1/routes/optimize                  # AI route optimization
GET    /api/v1/routes/:id/stops                 # List stops
POST   /api/v1/routes/:id/stops                 # Add stop
PUT    /api/v1/routes/:id/stops/:stop_id        # Update stop
DELETE /api/v1/routes/:id/stops/:stop_id        # Remove stop

# Trips
GET    /api/v1/trips                            # List trips
POST   /api/v1/trips                            # Create/schedule trip
GET    /api/v1/trips/:id                        # Get trip details
PUT    /api/v1/trips/:id                        # Update trip
POST   /api/v1/trips/:id/start                  # Start trip
POST   /api/v1/trips/:id/end                    # End trip
POST   /api/v1/trips/:id/cancel                 # Cancel trip
GET    /api/v1/trips/:id/attendance              # Trip attendance
GET    /api/v1/trips/:id/stops                   # Trip stop statuses

# Roster (Employee Transport)
GET    /api/v1/roster                           # Get current roster
POST   /api/v1/roster                           # Create roster entry
POST   /api/v1/roster/import                    # Bulk import (Excel/CSV)
PUT    /api/v1/roster/:id                       # Update roster entry
DELETE /api/v1/roster/:id                       # Remove from roster
POST   /api/v1/roster/generate-trips            # Auto-generate trips from roster
```

---

## 10.7 Alerts & Notifications

```
# Alerts
GET    /api/v1/alerts                           # List alerts (filterable)
GET    /api/v1/alerts/:id                       # Get alert details
PUT    /api/v1/alerts/:id/acknowledge           # Acknowledge alert
PUT    /api/v1/alerts/:id/resolve               # Resolve alert
GET    /api/v1/alerts/summary                   # Alert statistics

# Alert Rules
GET    /api/v1/alert-rules                      # List alert rules
POST   /api/v1/alert-rules                      # Create custom rule
PUT    /api/v1/alert-rules/:id                  # Update rule
DELETE /api/v1/alert-rules/:id                  # Delete rule

# Notifications
GET    /api/v1/notifications                    # User notifications
PUT    /api/v1/notifications/:id/read           # Mark as read
PUT    /api/v1/notifications/read-all           # Mark all as read
GET    /api/v1/notification-preferences         # Get preferences
PUT    /api/v1/notification-preferences         # Update preferences
```

---

## 10.8 Attendance

```
# Attendance
GET    /api/v1/attendance                       # List attendance records
POST   /api/v1/attendance                       # Manual attendance entry
GET    /api/v1/attendance/summary               # Attendance summary
GET    /api/v1/attendance/report                 # Attendance report (date range)
GET    /api/v1/attendance/student/:student_id    # Student attendance history
GET    /api/v1/attendance/trip/:trip_id           # Trip attendance

# RFID Events (internal, from IoT gateway)
POST   /api/v1/internal/rfid/event              # RFID tag scan event
```

---

## 10.9 Reports & Analytics

```
# Reports
GET    /api/v1/reports/fleet-summary            # Fleet overview statistics
GET    /api/v1/reports/trip-summary              # Trip statistics
GET    /api/v1/reports/driver-scorecard          # Driver performance scores
GET    /api/v1/reports/fuel-analysis             # Fuel consumption analysis
GET    /api/v1/reports/route-efficiency           # Route efficiency metrics
GET    /api/v1/reports/attendance-summary         # Attendance analytics
GET    /api/v1/reports/safety-summary            # Safety metrics
GET    /api/v1/reports/sla-performance           # SLA compliance
POST   /api/v1/reports/export                    # Export report (PDF/Excel)
POST   /api/v1/reports/schedule                  # Schedule recurring report

# AI Analytics
POST   /api/v1/ai/chat                          # GenAI chat (natural language queries)
GET    /api/v1/ai/insights                      # AI-generated insights
GET    /api/v1/ai/predictions/eta               # Predicted ETAs
GET    /api/v1/ai/predictions/maintenance        # Predictive maintenance
GET    /api/v1/ai/anomalies                     # Detected anomalies
```

---

## 10.10 Webhooks

```
# Webhook Management
GET    /api/v1/webhooks                         # List registered webhooks
POST   /api/v1/webhooks                         # Register webhook
PUT    /api/v1/webhooks/:id                     # Update webhook
DELETE /api/v1/webhooks/:id                     # Remove webhook
POST   /api/v1/webhooks/:id/test                # Test webhook delivery

# Webhook Events
# alert.created       - New alert triggered
# alert.resolved      - Alert resolved
# trip.started        - Trip started
# trip.completed      - Trip completed
# attendance.boarded  - Student/employee boarded
# attendance.deboarded - Student/employee deboarded
# device.offline      - Device went offline
# sos.triggered       - SOS button pressed
```

### Webhook Payload Example

```json
// POST to registered webhook URL
{
  "event": "attendance.boarded",
  "timestamp": "2026-06-28T08:15:30Z",
  "data": {
    "student_id": "...",
    "student_name": "Ananya Sharma",
    "trip_id": "...",
    "vehicle_id": "...",
    "stop_name": "MG Road Stop",
    "latitude": 11.0168,
    "longitude": 76.9558,
    "method": "rfid"
  },
  "organization_id": "...",
  "signature": "sha256=abc123..." 
}
```

---

## 10.11 Standard Response Envelope

```json
// Success Response
{
  "data": { ... },
  "meta": {
    "page": 1,
    "per_page": 20,
    "total": 150,
    "total_pages": 8,
    "next_cursor": "eyJpZCI6MTUwfQ=="
  }
}

// Error Response
{
  "errors": [
    {
      "code": "VALIDATION_ERROR",
      "message": "Vehicle registration number is required",
      "field": "registration_number",
      "status": 422
    }
  ],
  "meta": {
    "request_id": "req_abc123",
    "timestamp": "2026-06-28T09:00:00Z"
  }
}
```

### HTTP Status Codes

| Code | Usage |
|------|-------|
| `200` | Successful GET, PUT |
| `201` | Successful POST (created) |
| `204` | Successful DELETE |
| `400` | Bad request (malformed JSON) |
| `401` | Unauthorized (missing/invalid token) |
| `403` | Forbidden (insufficient permissions) |
| `404` | Resource not found |
| `409` | Conflict (duplicate) |
| `422` | Validation error |
| `429` | Rate limit exceeded |
| `500` | Internal server error |

---

> **Engineering Note:** This API design follows patterns from Stripe (consistent envelope, idempotency), GitHub (clear versioning), and Twilio (webhook verification via HMAC signatures). NeoTrack almost certainly does not have a public API of this quality — their PHP/CodeIgniter backend likely uses a mix of form-posted endpoints and ad-hoc JSON responses. A clean, well-documented API is itself a competitive advantage, especially when targeting enterprise customers who need to integrate with HR/ERP systems.
