# FloodSense-TN
### Tamil Nadu Flood Intelligence, Monitoring & Disaster Response Platform

> **Mapping Floods. Predicting Risks. Protecting Tamil Nadu.**

FloodSense-TN is a statewide geospatial intelligence platform designed to support flood monitoring, satellite-based flood extent analysis, environmental observation, district-level risk assessment, and disaster-response coordination across all **38 districts of Tamil Nadu, India**.

The platform brings geospatial data, satellite imagery, machine-learning inference, environmental observations, operational alerts, and analytical reporting into a unified web application. It is designed for state and district administrators, disaster-response teams, GIS analysts, researchers, and other authorized users.

---

## Table of Contents

- [Overview](#overview)
- [Objectives](#objectives)
- [Key Capabilities](#key-capabilities)
- [Coverage](#coverage)
- [System Architecture](#system-architecture)
- [Technology Stack](#technology-stack)
- [Application Modules](#application-modules)
- [Satellite Data and Flood Detection](#satellite-data-and-flood-detection)
- [AI and Machine Learning](#ai-and-machine-learning)
- [Data Architecture](#data-architecture)
- [Data Integrity and Provenance](#data-integrity-and-provenance)
- [Security and Access Control](#security-and-access-control)
- [API Architecture](#api-architecture)
- [Processing Workflows](#processing-workflows)
- [Repository Structure](#repository-structure)
- [Configuration](#configuration)
- [Local Development](#local-development)
- [Deployment Architecture](#deployment-architecture)
- [Monitoring and Reliability](#monitoring-and-reliability)
- [Testing and Quality Assurance](#testing-and-quality-assurance)
- [Limitations and Responsible Use](#limitations-and-responsible-use)
- [Future Enhancements](#future-enhancements)
- [Contributing](#contributing)
- [License](#license)

---

## Overview

Tamil Nadu experiences multiple forms of hydrological and weather-related hazards, including riverine flooding, urban waterlogging, intense rainfall, coastal flooding, and reservoir-related risks. Understanding these events requires information from multiple sources and the ability to interpret that information spatially.

FloodSense-TN provides a unified environment to:

1. Monitor conditions across Tamil Nadu.
2. Explore district-level geographic and environmental information.
3. Inspect available satellite scenes and derived flood-analysis products.
4. Run and review machine-learning-based flood detection workflows.
5. Monitor rainfall, river and reservoir observations where supported data is available.
6. Assess district-level exposure and risk using documented indicators.
7. Manage alerts, incidents, reports, and response activities.
8. Track data sources, processing jobs, model versions, and system health.

The platform is designed around a shared Tamil Nadu geospatial foundation so that district boundaries and geographic references remain consistent across application modules.

## Objectives

- Establish a unified statewide flood-monitoring interface.
- Make satellite-derived flood information easier to explore.
- Provide consistent geospatial coverage for all 38 districts.
- Bring rainfall, river, reservoir, and weather information into a common operational view.
- Support explainable district-level risk analysis.
- Improve traceability of datasets, model outputs, and analytical reports.
- Support role-based workflows for authorized operational users.
- Clearly distinguish observations, forecasts, historical records, demonstrations, and unavailable data.

## Key Capabilities

| Capability | Description |
|---|---|
| Statewide GIS | Interactive Tamil Nadu map with district-level navigation |
| District explorer | Search, select, and inspect all 38 districts |
| Satellite intelligence | Discover and inspect available satellite scenes |
| Flood detection | Run supported satellite-based model inference workflows |
| Flood extent analysis | Visualize derived flood extent and calculate affected area |
| Historical comparison | Compare available scenes and historical analysis products |
| Rainfall intelligence | Explore rainfall observations and supported forecast products |
| River monitoring | Inspect available river stations and water-level time series |
| Reservoir monitoring | Explore available reservoir observations and metadata |
| Risk assessment | Combine configured indicators into explainable risk outputs |
| Alert centre | Review, prioritize, and manage operational alerts |
| Emergency response | Track incidents, assignments, teams, and resources |
| AI intelligence | Present model outputs and contextual analytical assistance |
| Data management | Register, import, validate, and monitor datasets |
| Reporting | Generate structured analytical and operational reports |
| Administration | Manage users, roles, providers, models, and system configuration |

## Coverage

FloodSense-TN is designed for all 38 districts of Tamil Nadu:

Ariyalur, Chengalpattu, Chennai, Coimbatore, Cuddalore, Dharmapuri, Dindigul, Erode, Kallakurichi, Kancheepuram, Kanniyakumari, Karur, Krishnagiri, Madurai, Mayiladuthurai, Nagapattinam, Namakkal, Nilgiris, Perambalur, Pudukkottai, Ramanathapuram, Ranipet, Salem, Sivaganga, Tenkasi, Thanjavur, Theni, Thoothukudi, Tirunelveli, Tirupathur, Tiruppur, Tiruvallur, Tiruvannamalai, Tiruvarur, Vellore, Viluppuram, Virudhunagar, and Tiruchirappalli.

District boundaries are treated as authoritative geographic reference data. The application uses a common district identifier and geometry source across map, analytics, filtering, and reporting workflows.

---

## System Architecture

FloodSense-TN follows a modular full-stack architecture. The React client provides the user experience, the FastAPI service exposes application APIs, MongoDB stores application records and metadata, and geospatial processing components handle raster, vector, and model workloads.

### High-level architecture

```mermaid
flowchart TB
    U[Authorized Users]
    WEB[React + TypeScript + Vite Web Application]
    API[FastAPI Backend]
    AUTH[Authentication and RBAC]
    CORE[Application Services]
    GEO[Geospatial Processing Services]
    ML[ML Inference Service]
    JOBS[Background Job Workers]
    DB[(MongoDB Atlas)]
    FILES[(Raster and File Storage)]
    STAC[Microsoft Planetary Computer STAC]
    ENV[Environmental Data Providers]
    OUT[Maps, Analytics, Alerts and Reports]

    U --> WEB
    WEB --> API
    API --> AUTH
    API --> CORE
    CORE --> DB
    CORE --> GEO
    CORE --> ML
    CORE --> JOBS
    GEO --> FILES
    ML --> FILES
    JOBS --> GEO
    JOBS --> ML
    JOBS --> DB
    STAC --> GEO
    ENV --> CORE
    CORE --> OUT
    OUT --> WEB
```

### Architectural layers

| Layer | Responsibility |
|---|---|
| Presentation | Responsive web interface, maps, charts, forms, tables, and workflows |
| API | Request validation, routing, authentication, authorization, and response formatting |
| Domain services | Districts, events, alerts, reports, data providers, and user workflows |
| Geospatial | Raster and vector processing, clipping, reprojection, overlays, and area calculation |
| Machine learning | Model loading, preprocessing, inference, post-processing, and evaluation |
| Background processing | Long-running ingestion, raster analysis, and inference jobs |
| Persistence | Application records, metadata, job states, and audit information |
| External integrations | Satellite catalogues and supported environmental data providers |

### Request lifecycle

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant UI as React Client
    participant API as FastAPI
    participant Auth as Auth/RBAC
    participant Service as Domain Service
    participant DB as MongoDB

    User->>UI: Open a protected page or submit an action
    UI->>API: HTTP request with access token
    API->>Auth: Validate identity and permissions
    Auth-->>API: Authorized principal
    API->>Service: Execute domain operation
    Service->>DB: Read or write application records
    DB-->>Service: Result
    Service-->>API: Structured response
    API-->>UI: JSON response and status
    UI-->>User: Render data, state, or validation feedback
```

---

## Technology Stack

### Frontend
- **React** — component-based application interface.
- **TypeScript** — typed application logic and interfaces.
- **Vite** — frontend development and build tooling.
- **GIS mapping library** — interactive maps, geographic overlays, and map controls.
- **Charting library** — time-series, comparison, and analytical visualizations.

### Backend
- **Python** — application and data-processing language.
- **FastAPI** — REST API framework.
- **Pydantic** — request and response validation.
- **JWT-based authentication** — token-based authenticated sessions.

### Data and geospatial processing
- **MongoDB Atlas** — application records and metadata.
- **Rasterio** — raster reading, writing, and geospatial operations.
- **GeoPandas** — vector data handling and spatial analysis.
- **Shapely** — geometry operations.
- **NumPy** — numerical processing.
- **OpenCV** — image-processing operations where applicable.

### Machine learning
- **PyTorch** — model execution.
- **U-Net** — segmentation architecture.
- **ResNet34** — encoder backbone used by the flood-segmentation model.

### Satellite data
- **Microsoft Planetary Computer STAC** — satellite catalogue discovery.
- **Sentinel-1 RTC** — radar imagery collection used by supported workflows.

The actual installed package versions should be maintained in the repository's dependency lock or requirements files.

---

## Application Modules

1. **Public website:** platform introduction, coverage, features, documentation, data sources, contact, and legal pages.
2. **Authentication and onboarding:** registration, login, verification, password recovery, and session handling.
3. **State dashboard and operations centre:** statewide operational view, district summaries, environmental indicators, incidents, and alerts.
4. **District explorer:** searchable district directory and interactive district map.
5. **Satellite intelligence:** scene discovery, acquisition-date selection, metadata inspection, and imagery products.
6. **Flood detection and analysis:** area selection, imagery selection, inference, output review, and flood-extent analysis.
7. **Environmental monitoring:** rainfall, river, reservoir, and weather information.
8. **Disaster management:** risk assessment, vulnerability mapping, alert management, incident tracking, response coordination, and reports.
9. **AI intelligence:** model outputs, prediction analytics, model metadata, performance metrics, and contextual assistance.
10. **Data management:** dataset registration, imports, validation, upload history, processing jobs, and provider status.
11. **Notifications and communication:** notification inboxes, announcements, messages, and preferences.
12. **Administration:** user, role, permission, district, provider, API, model, alert-rule, audit-log, and system administration.

---

## Satellite Data and Flood Detection

### Satellite discovery

Satellite scenes are discovered through a STAC-compatible catalogue. The configured provider is Microsoft Planetary Computer, with Sentinel-1 RTC used by supported flood-analysis workflows.

The application retains scene metadata such as collection identifier, scene identifier, acquisition time, geographic footprint, available assets and bands, relevant product metadata, and provider reference.

Asset access may require provider-specific URL signing or authorization. The integration must follow the provider's current access mechanism rather than assuming that every asset is anonymously accessible.

### Satellite processing workflow

```mermaid
flowchart TD
    A[Select Tamil Nadu district or area of interest]
    B[Search STAC catalogue]
    C[Filter scenes by date and footprint]
    D[Inspect scene metadata and assets]
    E[Resolve authorized asset URLs]
    F[Read and validate raster data]
    G[Clip and reproject to analysis area]
    H[Apply verified model preprocessing]
    I[Run U-Net + ResNet34 inference]
    J[Post-process segmentation output]
    K[Calculate geospatial statistics]
    L[Store raster output and metadata]
    M[Display map, summary and provenance]

    A --> B --> C --> D --> E --> F --> G --> H --> I --> J --> K --> L --> M
```

### Flood extent analysis

The analysis workflow is responsible for:

1. Validating the selected area and source imagery.
2. Checking required bands, data types, dimensions, and valid pixels.
3. Applying the preprocessing expected by the trained model.
4. Running inference in a background processing task.
5. Converting segmentation output into a georeferenced raster or vector product.
6. Calculating affected area using suitable projected or equal-area measurement methods.
7. Recording model version, input scene, processing parameters, and timestamps.
8. Publishing the result to the map and analysis interface.

A water segmentation result does not automatically prove that every detected water pixel represents newly flooded land.

---

## AI and Machine Learning

### Flood segmentation model

The flood-detection pipeline uses a U-Net segmentation architecture with a ResNet34 encoder.

```mermaid
flowchart LR
    A[Sentinel-1 RTC Input]
    B[Input Validation]
    C[Model-specific Preprocessing]
    D[U-Net Segmentation Network]
    E[ResNet34 Encoder]
    F[Decoder and Skip Connections]
    G[Segmentation Probabilities]
    H[Threshold and Post-processing]
    I[Georeferenced Flood/Water Output]

    A --> B --> C --> D
    D --> E --> F --> G --> H --> I
```

### Inference responsibilities

- Load the configured model checkpoint.
- Validate input dimensions and expected band order.
- Apply the exact preprocessing used during model training.
- Run inference using the supported compute device.
- Apply configured output thresholds.
- Preserve geospatial transforms and coordinate reference information.
- Record model and input metadata with each result.

### Model evaluation

Model performance is assessed using appropriate segmentation metrics:

- Precision.
- Recall.
- F1-score.
- Intersection over Union (IoU).
- Confusion matrix.

Metrics must be calculated against suitable labelled reference data. Historical evaluation scores do not prove equivalent performance across all Tamil Nadu districts or event conditions.

### Contextual AI assistant

The AI assistant can provide contextual explanations and help users navigate platform information. It should ground answers in available application records and approved reference material, identify missing evidence, and avoid presenting generated text as an official warning or verified measurement.

---

## Data Architecture

MongoDB stores application data and metadata. Large raster and geospatial output files are stored in file or object storage, with their locations and metadata referenced from MongoDB.

### Logical data model

```mermaid
erDiagram
    USER ||--o{ USER_ACTIVITY : generates
    USER }o--o{ ROLE : assigned
    ROLE }o--o{ PERMISSION : grants
    DISTRICT ||--o{ ENVIRONMENTAL_OBSERVATION : has
    DISTRICT ||--o{ ALERT : associated_with
    DISTRICT ||--o{ INCIDENT : associated_with
    DISTRICT ||--o{ FLOOD_ANALYSIS : analyzed_for
    DATA_PROVIDER ||--o{ DATASET : publishes
    DATASET ||--o{ SATELLITE_SCENE : contains
    SATELLITE_SCENE ||--o{ FLOOD_ANALYSIS : input_to
    FLOOD_ANALYSIS ||--o{ ANALYSIS_OUTPUT : produces
    ML_MODEL ||--o{ FLOOD_ANALYSIS : executes
    ANALYSIS_JOB ||--o{ ANALYSIS_OUTPUT : creates
    INCIDENT ||--o{ RESPONSE_ASSIGNMENT : receives
    USER ||--o{ REPORT : creates
    USER ||--o{ NOTIFICATION : receives

    USER {
        string id
        string email
        string status
        datetime created_at
    }
    ROLE {
        string id
        string name
    }
    PERMISSION {
        string id
        string resource
        string action
    }
    DISTRICT {
        string id
        string name
        string geometry_reference
    }
    DATA_PROVIDER {
        string id
        string name
        string status
    }
    DATASET {
        string id
        string provider_id
        string type
        datetime retrieved_at
    }
    SATELLITE_SCENE {
        string id
        string collection
        datetime acquired_at
        string footprint_reference
    }
    FLOOD_ANALYSIS {
        string id
        string scene_id
        string model_version
        string status
    }
    ANALYSIS_OUTPUT {
        string id
        string file_reference
        string output_type
    }
    ML_MODEL {
        string id
        string name
        string version
    }
    ANALYSIS_JOB {
        string id
        string status
        datetime submitted_at
    }
    ENVIRONMENTAL_OBSERVATION {
        string id
        string observation_type
        float value
        datetime observed_at
    }
    ALERT {
        string id
        string severity
        string status
    }
    INCIDENT {
        string id
        string category
        string status
    }
    RESPONSE_ASSIGNMENT {
        string id
        string team_reference
        string status
    }
    REPORT {
        string id
        string title
        datetime created_at
    }
    NOTIFICATION {
        string id
        string type
        datetime created_at
    }
    USER_ACTIVITY {
        string id
        string action
        datetime occurred_at
    }
```

The diagram describes logical relationships. Actual collection names, indexes, validation rules, and field definitions are maintained in the backend implementation.

### Storage principles

- Store application records and metadata in MongoDB.
- Store large GeoTIFF, raster, vector, and generated report files in suitable file/object storage.
- Store file references, checksums where available, CRS, bounding boxes, timestamps, and processing metadata in MongoDB.
- Avoid embedding large raster payloads in MongoDB documents.
- Apply retention and backup policies to metadata and file storage.

---

## Data Integrity and Provenance

FloodSense-TN distinguishes the time an observation refers to from the time the platform retrieved it.

| Field | Meaning |
|---|---|
| `observed_at` | Time the measurement or event was observed |
| `retrieved_at` | Time the platform retrieved the record |
| `processed_at` | Time the platform completed processing |
| `source` | Provider or dataset origin |
| `status` | Availability or processing state |
| `quality` | Validation or quality information, where available |

### Data-status vocabulary

| Status | Meaning |
|---|---|
| Live | Data is being received within the provider's expected update window |
| Near-real-time | Data is recent but may have a provider or processing delay |
| Historical | Previously observed or archived data |
| Forecast | Model or provider forecast for a future period |
| Delayed | Data exists but is older than the expected update interval |
| Demonstration | Illustrative sample content, not an operational observation |
| Unavailable | Data could not be retrieved or is not provided |

Every map layer, chart, table, alert, and report should preserve source and time context. Missing information must be shown as unavailable rather than replaced with fabricated measurements.

---

## Security and Access Control

The application uses authenticated access and role-based authorization.

### Application roles

- Super Administrator.
- State Administrator.
- District Officer.
- Disaster Response Officer.
- GIS Analyst.
- Data Analyst.
- Researcher.
- General User.

Role names and permissions are configurable. Actual access must be enforced by backend authorization checks, not only by hiding frontend navigation items.

### Security controls

- Password hashing using a modern password-hashing algorithm.
- JWT validation and expiry handling.
- Backend-enforced role and permission checks.
- Input validation and safe error responses.
- Secrets loaded from environment variables or a secrets manager.
- Restricted CORS configuration.
- Rate limiting for sensitive endpoints where configured.
- Audit logging for privileged actions.
- Secure handling of provider credentials and signed asset URLs.
- No credentials, private keys, tokens, or database passwords committed to source control.

---

## API Architecture

The FastAPI backend exposes versioned REST endpoints. The following route groups describe the API organization.

| API group | Responsibility |
|---|---|
| `/api/v1/auth` | Authentication, registration, verification, and password operations |
| `/api/v1/users` | User profiles and account operations |
| `/api/v1/districts` | District records, search, and geographic metadata |
| `/api/v1/maps` | Map configuration and geospatial layer metadata |
| `/api/v1/satellite` | STAC discovery, scene metadata, and asset information |
| `/api/v1/detection` | Flood detection requests and inference configuration |
| `/api/v1/analysis` | Flood analysis results and spatial statistics |
| `/api/v1/rainfall` | Rainfall observations and supported forecast data |
| `/api/v1/rivers` | River station and water-level information |
| `/api/v1/reservoirs` | Reservoir observations and metadata |
| `/api/v1/risk` | Risk assessment outputs and indicator details |
| `/api/v1/alerts` | Alert records and status transitions |
| `/api/v1/incidents` | Incident and response workflows |
| `/api/v1/reports` | Report creation, retrieval, and export |
| `/api/v1/jobs` | Background job submission and status |
| `/api/v1/data` | Dataset registration, import, and quality status |
| `/api/v1/admin` | Administrative configuration and audit operations |
| `/api/v1/health` | Application and dependency health checks |

The route groups are a documented API convention; the deployed OpenAPI specification is the definitive reference for implemented paths, parameters, and response schemas.

---

## Processing Workflows

### Background analysis jobs

Raster processing and model inference can be computationally expensive. These operations are executed as background jobs rather than blocking normal API request handling.

```mermaid
stateDiagram-v2
    [*] --> Submitted
    Submitted --> Queued
    Queued --> Running
    Running --> Validating
    Validating --> Completed
    Running --> Failed
    Validating --> Failed
    Queued --> Cancelled
    Running --> Cancelled
    Completed --> [*]
    Failed --> [*]
    Cancelled --> [*]
```

A job record should contain its identifier, requesting user, job type, input references, configuration and model version, timestamps, status and progress, error details if any, and output references.

### Data ingestion

```mermaid
flowchart TD
    A[Provider or User Upload]
    B[Register Source and Dataset]
    C[Validate Format and Metadata]
    D{Validation Passed?}
    E[Reject with Validation Details]
    F[Normalize and Process]
    G[Store File or Raster Output]
    H[Persist Metadata and Provenance]
    I[Make Dataset Available to Modules]

    A --> B --> C --> D
    D -- No --> E
    D -- Yes --> F --> G --> H --> I
```

---

## Repository Structure

The following is a logical organization. The actual repository structure remains the source of truth.

```text
FloodSense-TN/
├── frontend/
│   ├── public/
│   └── src/
│       ├── assets/
│       ├── components/
│       ├── layouts/
│       ├── pages/
│       ├── routes/
│       ├── services/
│       ├── hooks/
│       ├── contexts/
│       ├── types/
│       └── utils/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── repositories/
│   │   ├── integrations/
│   │   ├── geospatial/
│   │   ├── ml/
│   │   ├── jobs/
│   │   └── main.py
│   ├── tests/
│   └── requirements.txt
│
├── models/
│   ├── checkpoints/
│   └── model_metadata/
├── data/
│   ├── boundaries/
│   ├── reference/
│   └── samples/
├── storage/
│   ├── raster/
│   ├── vector/
│   └── reports/
├── scripts/
├── docs/
├── tests/
├── .env.example
├── .gitignore
└── README.md
```

Large datasets, private model files, secrets, and generated outputs should not be committed unless their licensing, size, and intended distribution explicitly permit it.

---

## Configuration

Create a local `.env` file from `.env.example`. Never commit the real `.env` file.

```dotenv
# Application
APP_NAME=FloodSense-TN
APP_ENV=development
APP_DEBUG=false
API_V1_PREFIX=/api/v1

# Database
MONGO_URI=mongodb+srv://<username>:<password>@<cluster-host>/?retryWrites=true&w=majority
MONGO_DB_NAME=floodsense_tamil_nadu

# Authentication
JWT_SECRET=<generate-a-new-strong-random-secret>
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Satellite catalogue
SATELLITE_PROVIDER=planetary_computer
STAC_API_URL=https://planetarycomputer.microsoft.com/api/stac/v1
PC_SIGN_URL=https://planetarycomputer.microsoft.com/api/sas/v1/sign
SATELLITE_COLLECTION=sentinel-1-rtc

# Optional AI provider integrations
GEMINI_API_KEY=
GROQ_API_KEY=

# Storage
DATA_STORAGE_DIR=./storage
```

The MongoDB URI is a template. Replace placeholders with credentials and the host assigned to your database deployment.

- Keep optional AI provider keys empty when those integrations are not enabled.
- Configure satellite asset signing according to current provider documentation.
- Use separate credentials and database instances for development, testing, and production.
- Do not expose backend-only secrets through frontend environment variables.
- Use a newly generated strong secret for each environment.

---

## Local Development

### Prerequisites

- Git.
- Python version supported by backend dependencies.
- Node.js LTS and npm.
- MongoDB Atlas account or a configured MongoDB instance.
- Access to required satellite catalogue and enabled external data providers.

### 1. Clone the repository

```bash
git clone <repository-url>
cd FloodSense-TN
```

### 2. Configure environment variables

Windows:

```powershell
copy .env.example .env
```

macOS or Linux:

```bash
cp .env.example .env
```

Edit `.env` and provide the required local configuration.

### 3. Set up the backend

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r backend\requirements.txt
```

macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
```

Start the API using the actual FastAPI application import path configured in the repository. For example, if the entry point is `backend.app.main:app`:

```bash
uvicorn backend.app.main:app --reload
```

### 4. Set up the frontend

```bash
cd frontend
npm install
npm run dev
```

### 5. Open the application

Use the local frontend URL printed by Vite. For a typical FastAPI development setup, API documentation is available at:

```text
http://127.0.0.1:8000/docs
```

Exact commands and import paths should follow the scripts and entry points in the checked-out repository.

---

## Deployment Architecture

A production deployment separates the public web client, API service, background processing, database, and raster/file storage.

```mermaid
flowchart TB
    CLIENT[Browser and Mobile Web]
    CDN[HTTPS / CDN / Reverse Proxy]
    FRONT[Frontend Hosting]
    API[FastAPI Application]
    WORKER[Background Processing Worker]
    DB[(MongoDB Atlas)]
    OBJECT[(Object or File Storage)]
    SAT[Satellite Catalogue and Asset Provider]
    EXT[Environmental Data Providers]
    OBS[Logs and Monitoring]

    CLIENT --> CDN
    CDN --> FRONT
    CLIENT --> API
    API --> DB
    API --> WORKER
    API --> OBS
    WORKER --> DB
    WORKER --> OBJECT
    WORKER --> SAT
    API --> EXT
    WORKER --> OBS
```

### Deployment considerations

- Serve production traffic over HTTPS.
- Keep database and provider credentials in a managed secrets store.
- Restrict database network access.
- Run background workers independently from API processes.
- Persist raster and report outputs in durable storage.
- Configure backups and recovery procedures.
- Monitor API latency, job failures, provider availability, and storage capacity.
- Use health checks and graceful service degradation.

---

## Monitoring and Reliability

Monitor:

- API availability.
- Database connectivity.
- Satellite catalogue access.
- Satellite asset retrieval and signing.
- Environmental data-provider availability.
- Background job queue and worker health.
- Model loading and inference failures.
- File-storage availability.
- Recent ingestion and processing failures.

External provider failures should not make unrelated application modules unavailable. Use timeouts, bounded retries, clear error states, and caching where appropriate.

---

## Testing and Quality Assurance

### Frontend
- Component and page rendering tests.
- Form validation tests.
- Route protection and role-based navigation tests.
- Map interaction and layer-control tests.
- Loading, empty, error, and unavailable-state tests.

### Backend
- API endpoint tests.
- Authentication and authorization tests.
- Database repository tests.
- Input and schema validation tests.
- Provider integration tests.
- Job lifecycle and failure-handling tests.

### Geospatial and machine learning
- District geometry validity and uniqueness checks.
- Coordinate reference system validation.
- Raster alignment and nodata handling.
- Pixel-area and polygon-area calculation tests.
- Model input shape, band-order, and preprocessing tests.
- Inference output georeferencing tests.
- Evaluation against suitable labelled reference datasets.

### Acceptance criteria

- All 38 district records are present and uniquely identified.
- District geometries are valid and use documented CRS information.
- Map overlays align with source geographic data.
- Every displayed observation has source and time context where available.
- Missing data is not replaced with fabricated measurements.
- Protected API operations enforce authorization.
- Long-running processing is handled asynchronously.
- Failed jobs expose useful, non-sensitive diagnostic information.

---

## Limitations and Responsible Use

FloodSense-TN is a decision-support platform. It does not replace official disaster-management authorities, field verification, emergency services, or government-issued warnings.

1. Satellite observations may be affected by acquisition timing, coverage, resolution, terrain, vegetation, and other sensor conditions.
2. Radar-derived water detection may identify permanent water or other water-like features; a detected water region is not automatically confirmed floodwater.
3. Model performance may vary across geography, season, land cover, and event type.
4. Environmental data may be delayed, incomplete, unavailable, or supplied at different spatial and temporal resolutions.
5. Forecasts and risk scores contain uncertainty and must show their assumptions and source information.
6. Operational alerts must follow approved rules and authorization workflows.
7. District-level summaries should not imply precise property-level or household-level risk unless supported by appropriate validated data.

The application should label historical, forecast, demonstration, delayed, and unavailable information clearly.

---

## Future Enhancements

- Additional satellite collections and change-detection methods.
- More validated Tamil Nadu flood reference datasets.
- Improved district and local-scale hydrological modelling.
- Expanded rainfall and river-station integrations.
- Mobile-friendly field reporting and geotagged incident submissions.
- Offline-capable field workflows.
- Multilingual interfaces, including Tamil.
- Improved uncertainty visualization and model evaluation.
- Additional interoperability with authorized government GIS and disaster-management systems.

---

## Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Keep changes scoped and documented.
4. Add or update tests.
5. Validate formatting, types, and application behaviour.
6. Submit a pull request describing the change and its impact.

Do not include secrets, private user information, restricted datasets, or unlicensed geospatial assets in contributions.

---

## License

Choose and add an explicit open-source license before distributing this repository. Until a license is included, the repository should not be assumed to grant permission for reuse, modification, or redistribution.

---

## Acknowledgements and Data Attribution

FloodSense-TN is designed to work with geospatial and environmental information from authoritative providers where access is available and permitted.

- [Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/)
- [Copernicus Data Space Ecosystem](https://dataspace.copernicus.eu/)
- [European Space Agency](https://www.esa.int/)
- [India Meteorological Department](https://mausam.imd.gov.in/)
- [Central Water Commission](https://cwc.gov.in/)
- [ISRO](https://www.isro.gov.in/)
- [National Remote Sensing Centre](https://www.nrsc.gov.in/)
- [Tamil Nadu State Disaster Management Authority](https://tnsdma.tn.gov.in/)

Data availability, terms of use, attribution requirements, and update frequency depend on each provider and dataset. Cite the actual dataset and version used in each published analysis.

---

<p align="center">
  <strong>FloodSense-TN</strong><br>
  Tamil Nadu Flood Intelligence, Monitoring & Disaster Response Platform<br><br>
  <em>Mapping Floods. Predicting Risks. Protecting Tamil Nadu.</em>
</p>
