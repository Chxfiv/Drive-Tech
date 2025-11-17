# Entity-Relationship Diagram
## Smart Traffic & Accident Database Management System

### 📊 Database Schema Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    SMART TRAFFIC MANAGEMENT SYSTEM                         │
│                           ER DIAGRAM                                       │
└─────────────────────────────────────────────────────────────────────────────┘
```

## 🏗️ Entities and Relationships

### 1. **USER** 👤
```
┌─────────────────┐
│      USER       │
├─────────────────┤
│ • id (PK)       │
│ • username      │
│ • email         │
│ • password_hash │
│ • role          │
│ • created_at    │
│ • last_login    │
│ • is_active     │
│ • failed_attempts│
│ • locked_until  │
└─────────────────┘
```

### 2. **TRAFFIC_FLOW** 🚗
```
┌─────────────────┐
│  TRAFFIC_FLOW   │
├─────────────────┤
│ • id (PK)       │
│ • location      │
│ • vehicle_count │
│ • congestion_level│
│ • timestamp     │
│ • road_id (FK)  │
│ • weather_id (FK)│
└─────────────────┘
```

### 3. **ACCIDENT** 🚨
```
┌─────────────────┐
│    ACCIDENT     │
├─────────────────┤
│ • id (PK)       │
│ • location      │
│ • date          │
│ • severity      │
│ • casualties    │
│ • reason        │
│ • vehicle_id (FK)│
│ • road_id (FK)  │
│ • weather_id (FK)│
└─────────────────┘
```

### 4. **VEHICLE** 🚙
```
┌─────────────────┐
│     VEHICLE     │
├─────────────────┤
│ • id (PK)       │
│ • vehicle_number│
│ • vehicle_type  │
│ • model         │
│ • owner_name    │
│ • owner_contact │
│ • registration_date│
└─────────────────┘
```

### 5. **ROAD_CONDITION** 🛣️
```
┌─────────────────┐
│ ROAD_CONDITION  │
├─────────────────┤
│ • id (PK)       │
│ • road_name     │
│ • condition_status│
│ • potholes      │
│ • construction_zones│
│ • maintenance_log│
│ • last_updated  │
└─────────────────┘
```

### 6. **WEATHER** 🌤️
```
┌─────────────────┐
│     WEATHER     │
├─────────────────┤
│ • id (PK)       │
│ • condition     │
│ • temperature   │
│ • visibility    │
│ • humidity      │
│ • timestamp     │
└─────────────────┘
```

## 🔗 Relationships

### **One-to-Many Relationships:**

1. **ROAD_CONDITION → TRAFFIC_FLOW**
   ```
   ROAD_CONDITION (1) ──────── (M) TRAFFIC_FLOW
   ```

2. **WEATHER → TRAFFIC_FLOW**
   ```
   WEATHER (1) ──────── (M) TRAFFIC_FLOW
   ```

3. **VEHICLE → ACCIDENT**
   ```
   VEHICLE (1) ──────── (M) ACCIDENT
   ```

4. **ROAD_CONDITION → ACCIDENT**
   ```
   ROAD_CONDITION (1) ──────── (M) ACCIDENT
   ```

5. **WEATHER → ACCIDENT**
   ```
   WEATHER (1) ──────── (M) ACCIDENT
   ```

## 📋 Complete ER Diagram

```
                    ┌─────────────┐
                    │    USER     │
                    │ (Standalone)│
                    └─────────────┘

┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   WEATHER   │    │ROAD_CONDITION│   │   VEHICLE   │
│     (1)     │    │     (1)     │    │     (1)     │
└──────┬──────┘    └──────┬──────┘    └──────┬──────┘
       │                  │                  │
       │                  │                  │
       ▼                  ▼                  ▼
┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│TRAFFIC_FLOW │    │TRAFFIC_FLOW │    │  ACCIDENT   │
│     (M)     │    │     (M)     │    │     (M)     │
└─────────────┘    └─────────────┘    └─────────────┘
       ▲                  ▲                  ▲
       │                  │                  │
       │                  │                  │
┌──────┴──────┐    ┌──────┴──────┐    ┌──────┴──────┐
│   WEATHER   │    │ROAD_CONDITION│   │ROAD_CONDITION│
│     (1)     │    │     (1)     │    │     (1)     │
└─────────────┘    └─────────────┘    └─────────────┘
                                             ▲
                                             │
                                      ┌──────┴──────┐
                                      │   WEATHER   │
                                      │     (1)     │
                                      └─────────────┘
```

## 🔑 Primary Keys (PK)
- **USER**: `id`
- **TRAFFIC_FLOW**: `id`
- **ACCIDENT**: `id`
- **VEHICLE**: `id`
- **ROAD_CONDITION**: `id`
- **WEATHER**: `id`

## 🔗 Foreign Keys (FK)
- **TRAFFIC_FLOW**: `road_id` → ROAD_CONDITION.id
- **TRAFFIC_FLOW**: `weather_id` → WEATHER.id
- **ACCIDENT**: `vehicle_id` → VEHICLE.id
- **ACCIDENT**: `road_id` → ROAD_CONDITION.id
- **ACCIDENT**: `weather_id` → WEATHER.id

## 📊 Indexes for Performance
- **USER**: username, email, role, is_active, last_login
- **TRAFFIC_FLOW**: location, congestion_level, timestamp
- **ACCIDENT**: location, date, severity
- **VEHICLE**: vehicle_number, vehicle_type, owner_name
- **ROAD_CONDITION**: road_name, condition_status, construction_zones, last_updated
- **WEATHER**: condition, timestamp

## 🎯 Business Rules

1. **User Management**:
   - Each user has unique username and email
   - Password stored as hash (PBKDF2)
   - Account lockout after 5 failed attempts

2. **Traffic Flow**:
   - Must reference valid road and weather conditions
   - Congestion levels: low, medium, high
   - Timestamp automatically recorded

3. **Accidents**:
   - Can optionally reference a vehicle
   - Must reference road and weather conditions
   - Severity levels: minor, moderate, severe, fatal

4. **Vehicles**:
   - Unique vehicle numbers
   - Registration date automatically recorded

5. **Road Conditions**:
   - Status: good, moderate, poor
   - Construction zones boolean flag
   - Maintenance log for history

6. **Weather**:
   - Conditions: sunny, rainy, foggy, cloudy, snowy
   - Numerical values for temperature, visibility, humidity

## 🔄 Data Flow

```
Weather Data ──┐
               ├──→ Traffic Flow Analysis ──→ AI Prediction
Road Data ─────┤
               └──→ Accident Analysis ──────→ Risk Assessment

Vehicle Data ──→ Accident Records ──→ Safety Reports
```

## 📈 Normalization Level: **3NF**

- **1NF**: All attributes are atomic
- **2NF**: No partial dependencies on composite keys
- **3NF**: No transitive dependencies

## 🛡️ Security Features

- Password hashing with PBKDF2
- Account lockout mechanism
- Role-based access control
- Input validation and sanitization
- SQL injection prevention through ORM

---

**📝 Note**: This ER diagram represents the complete database structure for the Smart Traffic & Accident Database Management System with AI capabilities.




