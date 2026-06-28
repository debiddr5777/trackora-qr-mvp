# 09 — Database Design

> **Classification:** INTERNAL — CONFIDENTIAL  
> **Last Updated:** June 2026

---

## 9.1 Complete Entity-Relationship Diagram

```mermaid
erDiagram
    ORGANIZATION ||--o{ USER : has
    ORGANIZATION ||--o{ VEHICLE : owns
    ORGANIZATION ||--o{ ROUTE : defines
    ORGANIZATION ||--o{ DEVICE : registers
    ORGANIZATION {
        uuid id PK
        string name
        string type "school|corporate|fleet"
        string address
        string city
        string state
        string country
        string phone
        string email
        string logo_url
        jsonb settings
        timestamp created_at
        timestamp updated_at
        boolean is_active
    }

    USER ||--o{ USER_ROLE : has
    USER ||--o{ STUDENT : parent_of
    USER ||--o{ NOTIFICATION : receives
    USER {
        uuid id PK
        uuid org_id FK
        string email
        string phone
        string password_hash
        string first_name
        string last_name
        string avatar_url
        string language "en|ta|hi|ar"
        boolean is_active
        timestamp last_login
        timestamp created_at
    }

    USER_ROLE {
        uuid id PK
        uuid user_id FK
        string role "super_admin|org_admin|transport_mgr|driver|parent|employee|caretaker"
        jsonb permissions
        timestamp created_at
    }

    STUDENT ||--o{ RFID_CARD : assigned
    STUDENT ||--o{ ATTENDANCE : has
    STUDENT {
        uuid id PK
        uuid org_id FK
        uuid parent_id FK
        string name
        string class_grade
        string section
        string roll_number
        string photo_url
        string blood_group
        string emergency_contact
        string pickup_address
        float pickup_lat
        float pickup_lng
        string drop_address
        float drop_lat
        float drop_lng
        uuid route_id FK
        uuid stop_id FK
        boolean is_active
        timestamp created_at
    }

    VEHICLE ||--o{ DEVICE : has
    VEHICLE ||--o{ TRIP : assigned_to
    VEHICLE {
        uuid id PK
        uuid org_id FK
        string registration_number
        string make
        string model
        int year
        string color
        int seating_capacity
        string fuel_type
        string insurance_expiry
        string fitness_expiry
        string permit_number
        uuid current_driver_id FK
        boolean is_active
        timestamp created_at
    }

    DEVICE ||--o{ GPS_LOG : generates
    DEVICE {
        uuid id PK
        uuid org_id FK
        uuid vehicle_id FK
        string device_type "gps_tracker|rfid_reader|mdvr|dashcam"
        string serial_number
        string imei
        string sim_number
        string firmware_version
        string hardware_version
        timestamp last_heartbeat
        jsonb config
        boolean is_online
        boolean is_active
        timestamp installed_at
        timestamp created_at
    }

    RFID_CARD {
        uuid id PK
        uuid student_id FK
        uuid org_id FK
        string card_uid
        string card_type "uhf|hf|nfc"
        boolean is_active
        timestamp issued_at
        timestamp deactivated_at
    }

    ROUTE ||--o{ STOP : contains
    ROUTE ||--o{ TRIP : follows
    ROUTE {
        uuid id PK
        uuid org_id FK
        string name
        string type "morning_pickup|afternoon_drop|shift_1|custom"
        float total_distance_km
        int estimated_duration_min
        jsonb route_polyline
        jsonb optimized_polyline
        boolean is_active
        timestamp created_at
    }

    STOP {
        uuid id PK
        uuid route_id FK
        string name
        float latitude
        float longitude
        int sequence_order
        string address
        int estimated_arrival_offset_sec
        int radius_meters
        timestamp created_at
    }

    TRIP ||--o{ TRIP_STOP : visits
    TRIP ||--o{ ATTENDANCE : records
    TRIP {
        uuid id PK
        uuid org_id FK
        uuid vehicle_id FK
        uuid driver_id FK
        uuid route_id FK
        string status "scheduled|in_progress|completed|cancelled"
        timestamp scheduled_start
        timestamp actual_start
        timestamp actual_end
        float total_distance_km
        int total_duration_sec
        jsonb trip_summary
        timestamp created_at
    }

    TRIP_STOP {
        uuid id PK
        uuid trip_id FK
        uuid stop_id FK
        string status "pending|arrived|skipped"
        timestamp eta
        timestamp actual_arrival
        int passengers_boarded
        int passengers_deboarded
    }

    ATTENDANCE {
        uuid id PK
        uuid org_id FK
        uuid trip_id FK
        uuid student_id FK
        uuid rfid_card_id FK
        string event_type "board|deboard"
        uuid stop_id FK
        float latitude
        float longitude
        timestamp event_time
        string method "rfid|manual|face|biometric"
        boolean is_valid
    }

    GPS_LOG {
        uuid device_id FK
        timestamp recorded_at
        float latitude
        float longitude
        float altitude
        float speed_kmh
        float heading
        int satellite_count
        float hdop
        float vehicle_voltage
        float battery_voltage
        boolean ignition
        boolean gps_valid
        int gsm_signal
        float accel_x
        float accel_y
        float accel_z
    }

    ALERT ||--o{ NOTIFICATION : triggers
    ALERT {
        uuid id PK
        uuid org_id FK
        uuid vehicle_id FK
        uuid trip_id FK
        string alert_type "overspeeding|harsh_brake|route_deviation|sos|tamper|camera_offline|geofence"
        string severity "critical|high|medium|low"
        string status "active|acknowledged|resolved"
        string description
        jsonb metadata
        float latitude
        float longitude
        timestamp triggered_at
        timestamp acknowledged_at
        timestamp resolved_at
        uuid acknowledged_by FK
    }

    NOTIFICATION {
        uuid id PK
        uuid user_id FK
        uuid alert_id FK
        string channel "push|sms|whatsapp|email"
        string status "pending|sent|delivered|failed"
        string title
        string body
        jsonb payload
        timestamp sent_at
        timestamp delivered_at
        timestamp read_at
    }

    AUDIT_LOG {
        uuid id PK
        uuid user_id FK
        uuid org_id FK
        string entity_type
        uuid entity_id
        string action "create|update|delete|login|logout"
        jsonb old_values
        jsonb new_values
        string ip_address
        string user_agent
        timestamp created_at
    }
```

---

## 9.2 GPS Time-Series Table (TimescaleDB)

```sql
-- TimescaleDB hypertable for GPS data (billions of rows)
CREATE TABLE gps_logs (
    device_id     UUID NOT NULL,
    recorded_at   TIMESTAMPTZ NOT NULL,
    latitude      DOUBLE PRECISION NOT NULL,
    longitude     DOUBLE PRECISION NOT NULL,
    altitude      REAL,
    speed_kmh     REAL,
    heading       REAL,
    satellite_count SMALLINT,
    hdop          REAL,
    vehicle_voltage REAL,
    battery_voltage REAL,
    ignition      BOOLEAN,
    gps_valid     BOOLEAN,
    gsm_signal    SMALLINT,
    accel_x       REAL,
    accel_y       REAL,
    accel_z       REAL,
    PRIMARY KEY (device_id, recorded_at)
);

-- Convert to hypertable with automatic partitioning
SELECT create_hypertable('gps_logs', 'recorded_at',
    chunk_time_interval => INTERVAL '1 day',
    if_not_exists => TRUE
);

-- Enable compression for old data (90%+ space savings)
ALTER TABLE gps_logs SET (
    timescaledb.compress,
    timescaledb.compress_segmentby = 'device_id',
    timescaledb.compress_orderby = 'recorded_at DESC'
);

-- Auto-compress data older than 7 days
SELECT add_compression_policy('gps_logs', INTERVAL '7 days');

-- Auto-drop data older than 400 days (keep ~13 months)
SELECT add_retention_policy('gps_logs', INTERVAL '400 days');

-- Continuous aggregate for hourly summaries
CREATE MATERIALIZED VIEW gps_hourly_stats
WITH (timescaledb.continuous) AS
SELECT
    device_id,
    time_bucket('1 hour', recorded_at) AS bucket,
    COUNT(*) AS point_count,
    AVG(speed_kmh) AS avg_speed,
    MAX(speed_kmh) AS max_speed,
    SUM(CASE WHEN speed_kmh > 0 THEN 1 ELSE 0 END) AS moving_count,
    first(latitude, recorded_at) AS start_lat,
    first(longitude, recorded_at) AS start_lng,
    last(latitude, recorded_at) AS end_lat,
    last(longitude, recorded_at) AS end_lng
FROM gps_logs
GROUP BY device_id, time_bucket('1 hour', recorded_at);

-- Auto-refresh hourly aggregates
SELECT add_continuous_aggregate_policy('gps_hourly_stats',
    start_offset => INTERVAL '3 hours',
    end_offset => INTERVAL '1 hour',
    schedule_interval => INTERVAL '1 hour'
);

-- Indexes for common queries
CREATE INDEX idx_gps_device_time ON gps_logs (device_id, recorded_at DESC);
CREATE INDEX idx_gps_location ON gps_logs USING gist (
    ST_MakePoint(longitude, latitude)
) WHERE gps_valid = TRUE;
```

---

## 9.3 Storage Estimation

| Scale | Vehicles | GPS Events/Day | Raw Size/Day | Compressed/Day | Yearly Storage |
|-------|----------|-----------------|--------------|-----------------|----------------|
| 1K vehicles | 1,000 | 17.3M | 2.8 GB | 280 MB | 102 GB |
| 10K vehicles | 10,000 | 173M | 28 GB | 2.8 GB | 1.02 TB |
| 100K vehicles | 100,000 | 1.73B | 280 GB | 28 GB | 10.2 TB |

> **Calculation:** 1 GPS event ≈ 160 bytes raw. At 5-second intervals, 8 hours active tracking/day per vehicle:
> `1 vehicle × (8 hours × 3600 / 5 seconds) × 160 bytes = ~920 KB/day`
> TimescaleDB compression typically achieves 90%+ compression ratio.

---

> **Engineering Note:** The database design separates high-volume time-series data (GPS logs in TimescaleDB) from transactional data (users, organizations, trips in PostgreSQL) and analytical data (aggregated reports in ClickHouse). This polyglot persistence approach is essential for handling the different access patterns — GPS data is write-heavy and time-ordered, user data is read-heavy and relational, and analytics data requires column-oriented storage for fast aggregation.
