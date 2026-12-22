# FloodSense-TN

**State flood intelligence and early warning platform for Tamil Nadu**

FloodSense-TN brings satellite flood detection, rainfall, reservoir flows, alerts and reports into one workspace. It is decision support, not an official warning service. Follow TNSDMA and IMD for official alerts.

> **Project status: UI prototype.** The screens are static mock-ups. The architecture below is the target design; the services are not connected yet.

## Contents
[Features](#features) · [Screens](#screens) · [Architecture](#architecture) · [Data](#data) · [API](#proposed-api) · [Structure](#proposed-structure) · [Roadmap](#roadmap) · [Limitations](#limitations)

## Features
| Module | Purpose |
|---|---|
| Overview | State rainfall and reservoir position |
| Detection | Sentinel-1 SAR flood segmentation |
| River Flows | Inflow, outflow and storage |
| AI Intelligence | Summaries grounded in stored data |
| Agentic Workflow | Data fusion, assessment, simulation, response |
| Alerts | Create, acknowledge, assign, resolve |
| Knowledge Assistant | Question answering with sources |
| District Explorer and Rainfall | District-level detail |
| Reports and Data Catalogue | Exports, provenance, imports |
| System Health and Administration | Service status, users, roles |

## Screens
| Landing | Login |
|---|---|
| ![Landing page](app-theme/Landing-Page.png) | ![Login page](app-theme/Login-Page.png) |

| Overview | Detection |
|---|---|
| ![Overview](app-theme/Overview.png) | ![Detection](app-theme/Detection.png) |

| River Flows | AI Intelligence |
|---|---|
| ![River flows](app-theme/River-Flows.png) | ![AI intelligence](app-theme/AI-Intelligence.png) |

| Agentic Workflow | Alerts |
|---|---|
| ![Agentic workflow](app-theme/Agentic-Workflow.png) | ![Alerts](app-theme/Alerts.png) |

| Knowledge Assistant | District Explorer |
|---|---|
| ![Knowledge assistant](app-theme/Knowledge-Assistant.png) | ![District explorer](app-theme/District-Explorer.png) |

| Rainfall | Reports |
|---|---|
| ![Rainfall](app-theme/Rainfall-Intelligence.png) | ![Reports](app-theme/Reports.png) |

| Data Catalogue | System Health |
|---|---|
| ![Data catalogue](app-theme/Data-Catalogue.png) | ![System health](app-theme/System-Health.png) |

| Administration | Water Storage Comparison |
|---|---|
| ![Administration](app-theme/Administration.png) | ![Storage comparison](app-theme/Water-Storage-Comparison.png) |

## Architecture

### 1. System context
```mermaid
flowchart LR
  O["Duty officer"] --> F["FloodSense-TN"]
  A["Analyst"] --> F
  D["Administrator"] --> F
  F --> S["Sentinel-1 via Planetary Computer"]
  F --> W["State reservoir data"]
  F --> R["IMD rainfall data"]
  F --> L["Gemini or Groq (optional)"]
```

### 2. System architecture
```mermaid
flowchart TB
  subgraph Client
    UI["React + TypeScript + Vite"]
  end
  subgraph Server
    API["FastAPI"]
    JOB["Background workers"]
    ML["U-Net + ResNet34"]
  end
  subgraph Storage
    DB[("MongoDB Atlas")]
    OBJ[("Raster storage")]
    VEC[("Qdrant")]
  end
  UI -->|REST| API
  API --> DB
  API --> VEC
  API --> JOB
  JOB --> ML
  JOB --> OBJ
  JOB --> DB
```

### 3. Frontend layer
```mermaid
flowchart TB
  Shell["App shell and router"] --> Public["Landing and login"]
  Shell --> App["Protected pages"]
  App --> Maps["Leaflet maps"]
  App --> Charts["Charts"]
  App --> Tables["Tables and filters"]
  Maps --> Client["Typed API client"]
  Charts --> Client
  Tables --> Client
  Client --> States["Loading, empty, stale and error states"]
```

### 4. Backend layer
```mermaid
flowchart LR
  R["Routers"] --> V["Pydantic validation"] --> S["Services"]
  S --> Sat["Satellite"]
  S --> Hyd["Hydrology"]
  S --> Risk["Risk"]
  S --> Al["Alerts"]
  S --> Rep["Reports"]
  S --> Repo["Repositories"] --> DB[("MongoDB")]
```

### 5. Database model
```mermaid
erDiagram
  DISTRICT ||--o{ SATELLITE_SCENE : covers
  SATELLITE_SCENE ||--o{ ANALYSIS_JOB : input
  ANALYSIS_JOB ||--o| FLOOD_RESULT : produces
  DISTRICT ||--o{ RAINFALL_OBSERVATION : records
  DISTRICT ||--o{ RESERVOIR : contains
  RESERVOIR ||--o{ RESERVOIR_OBSERVATION : records
  DISTRICT ||--o{ ALERT : has
  DISTRICT ||--o{ REPORT : has
  USER ||--o{ AUDIT_LOG : writes
  DATA_SOURCE ||--o{ RAINFALL_OBSERVATION : attributes
  DATA_SOURCE ||--o{ RESERVOIR_OBSERVATION : attributes
```

### 6. Satellite and AI pipeline
```mermaid
flowchart LR
  A["District boundary"] --> B["STAC search"] --> C["Sign and fetch VV and VH"]
  C --> D["Check CRS, units and nodata"] --> E["Preprocess to match training"]
  E --> F["U-Net inference"] --> G["Georeferenced water mask"]
  G --> H["Area in projected CRS"] --> I["Map and database"]
```

### 7. Data ingestion
```mermaid
flowchart LR
  P["Public source or manual upload"] --> V{"Valid?"}
  V -->|No| Q["Reject and log"]
  V -->|Yes| T["Add source and timestamp"]
  T --> DB[("MongoDB")]
  DB --> Fr{"Fresh?"}
  Fr -->|Yes| Cur["Show as latest"]
  Fr -->|No| St["Show as stale"]
```

### 8. Risk assessment
```mermaid
flowchart TB
  In["Rainfall, flows, satellite extent, history"] --> Q{"Enough fresh evidence?"}
  Q -->|No| N["Insufficient data"]
  Q -->|Yes| Sc["Weighted score: extent 40, change 30, hydraulics 30"]
  Sc --> E["Explain evidence and confidence"]
  E --> Al["Draft internal alert"]
```

### 9. Alert lifecycle
```mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> Open : issued by officer
  Open --> Acknowledged
  Acknowledged --> Assigned
  Assigned --> Resolved
  Resolved --> [*]
```

### 10. Agentic workflow
```mermaid
flowchart LR
  A["Data fusion"] --> B["Intelligence"] --> C["Simulation"] --> D["Response"]
  A -.->|missing inputs| G["Report data gaps"]
  C -.->|no flood extent| X["Skip projection"]
  D --> H["Human review before sending"]
```

### 11. Knowledge assistant
```mermaid
sequenceDiagram
  actor U as User
  participant A as FastAPI
  participant M as MongoDB
  participant Q as Qdrant
  participant L as LLM
  U->>A: Question and district
  A->>M: Fetch observations
  A->>Q: Retrieve documents
  A->>L: Question with evidence
  L-->>A: Draft answer
  A-->>U: Answer with sources and dates
```

### 12. Authentication
```mermaid
sequenceDiagram
  actor U as User
  participant W as Web app
  participant A as FastAPI
  participant D as MongoDB
  U->>W: Email and password
  W->>A: POST /auth/login
  A->>D: Find user and verify hash
  alt Valid
    A-->>W: Short-lived JWT with role
  else Invalid
    A-->>W: 401 Unauthorized
  end
```

### 13. Deployment
```mermaid
flowchart LR
  B["Browser"] -->|HTTPS| CDN["Static frontend hosting"]
  B -->|HTTPS| API["API container"]
  API --> W["Worker container"]
  API --> DB[("MongoDB Atlas")]
  API --> V[("Qdrant")]
  W --> O[("Object storage")]
  Sec["Server-side secrets"] --> API
  Sec --> W
```

### 14. User flow
```mermaid
flowchart LR
  L["Landing"] --> In["Login"] --> O["Overview"]
  O --> D["District Explorer"] --> Det["Detection"] --> Ag["Agentic Workflow"] --> Al["Alerts"] --> R["Reports"]
  O --> RF["River Flows"]
  O --> Ra["Rainfall"]
  O --> K["Knowledge Assistant"]
  O --> Ad["Administration"]
```

## Technology stack
| Layer | Choice |
|---|---|
| Frontend | React, TypeScript, Vite, Leaflet |
| Backend | Python, FastAPI, Pydantic |
| Database | MongoDB Atlas |
| Geospatial | Rasterio, GeoPandas, NumPy, OpenCV |
| Model | PyTorch, U-Net with ResNet34 encoder |
| Retrieval | Qdrant; Gemini or Groq (optional) |

## Data
| Data | Source | Note |
|---|---|---|
| Reservoir levels and flows | [tnagriculture.in](https://tnagriculture.in/ARS/home/reservoir) | Snapshot of 22 Dec 2026 |
| Monsoon rainfall | News reports citing the weather office | Verify with IMD |
| District boundaries | [udit-001/india-maps-data](https://github.com/udit-001/india-maps-data) | 37 of 38 districts |
| Satellite | Sentinel-1 RTC, Planetary Computer | Not connected |

## Proposed API
| Method | Path | Purpose |
|---|---|---|
| POST | `/auth/login` | Sign in |
| GET | `/districts` | List districts |
| GET | `/rainfall` | Rainfall observations |
| GET | `/reservoirs` | Levels and flows |
| GET | `/scenes` | Search satellite scenes |
| POST | `/analysis-jobs` | Start an analysis |
| GET | `/analysis-jobs/{id}` | Job status and result |
| GET, POST | `/alerts` | List or create alerts |
| PATCH | `/alerts/{id}` | Acknowledge, assign, resolve |
| POST | `/reports` | Generate a report |
| POST | `/assistant/query` | Ask with sources |

## Proposed structure
```text
floodsense-tn/
├── frontend/src/{pages,components,api}
├── backend/app/{routers,services,repositories,models}
├── ml/{preprocessing,inference,checkpoints}
├── data/boundaries
├── app-theme/          # screenshots used above
└── README.md
```

## Security
Keep secrets in server-side environment variables, hash passwords, enforce roles on every protected route, validate uploads and restrict CORS.

## Roadmap
- [x] UI screen designs
- [x] Target architecture
- [ ] Complete 38-district boundaries
- [ ] FastAPI and MongoDB
- [ ] Sentinel-1 retrieval
- [ ] Model validation on Tamil Nadu reference data
- [ ] Alerts, reports and assistant
- [ ] Tests and deployment

## Limitations
- Detected water is not necessarily floodwater.
- The model is not validated for Tamil Nadu, so no accuracy is claimed.
- Mayiladuthurai is missing from the map.
- Users, audit entries and AI text in the screens are samples.

## Author
Karthikeyan Thirunavukkarasu · [github.com/karthiikofcl07](https://github.com/karthiikofcl07)
