# Falcon Architecture

## Vision

Falcon is an AI-powered trading intelligence platform focused exclusively on the NIFTY 50 Index.

The system is designed using a modular architecture where every component has a single responsibility.

---

# Core Principles

- Python is the intelligence layer.
- React is the visualization layer.
- Every AI engine analyzes the same market snapshot.
- The Master Brain makes the final recommendation.
- Components communicate through standardized models.

---

# High-Level Architecture

```
React Dashboard
        │
REST API + WebSocket
        │
────────────────────────────
        Falcon Core
────────────────────────────
API Layer
Service Layer
Market Bus
AI Engines
Fusion Engine
Master Brain
Recommendation Engine
────────────────────────────
PostgreSQL
TimescaleDB
Redis
```

---

# AI Pipeline

```
Market Provider
        │
        ▼
Data Normalizer
        │
        ▼
Market Snapshot
        │
        ▼
Technical Engine
News Engine
Volume Engine
Sector Engine
Risk Engine
Options Engine
Liquidity Engine
        │
        ▼
Fusion Engine
        │
        ▼
Master Brain
        │
        ▼
Recommendation
```

---

# Core Models

- MarketSnapshot
- EngineResult
- Recommendation

These models form the communication contract across the platform.
