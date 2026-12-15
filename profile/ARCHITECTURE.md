# HomeSpace architecture

[Organization profile](README.md) · [Tiếng Việt](ARCHITECTURE.vi.md) · [Source and dependency inventory](TECHNOLOGIES.md)

A landlord can collect rent from a tenant or buy listing credits from HomeSpace. These transactions follow different paths. Core records direct rental payments between the parties. For a membership purchase, Core owns the order and grants credits, Payment verifies the provider transaction, and Notification delivers the receipt.

This guide describes the source snapshot from 15 December 2026. Ports identify internal listeners. Arrows point from the caller to the target or from an event producer to a consumer.

## Request routing and service boundaries

```mermaid
flowchart TB
  subgraph UI["Client applications"]
    WEB["Web · Next.js"]
    MOB["Mobile · React Native / Expo"]
    ADM["Admin · React / Vite"]
  end
  subgraph EDGE["Access and discovery"]
    IN["Traefik · HTTPS / WSS"]
    GW["Spring Cloud Gateway · 8080"]
    KC["Keycloak · OIDC"]
    EU["Eureka · 8761"]
  end
  WEB & MOB & ADM -->|API| IN
  IN --> GW
  IN -->|Login| KC
  GW -.->|JWT keys| KC
  GW -.->|Service lookup| EU
  subgraph BACK["Backend services"]
    subgraph CORE["Core API · 8081 · one Spring Boot process"]
      API["API · User · Listing · Contract<br/>Storage · Common"]
      BILL["Billing module<br/>Rental billing and membership Saga"]
      API --> BILL
    end
    PAY["Payment Service · 8086<br/>SePay and ETH provider logic"]
    CHAT["Chat · 8082"]
    NEWS["News · 8083"]
    NOTI["Notification · 8085"]
    AI["AI Service · 8084"]
  end
  GW --> API
  GW --> CHAT & NEWS & NOTI & AI
  IN -->|Web notification socket| NOTI
  BILL -->|Internal HTTP| PAY
  NOTI -.->|Email data, PDFs, stored ACK| API
  AI -.->|User tools| GW
  AI -.->|Moderation worker| API
  subgraph BUS["Event bus"]
    K["Apache Kafka · KRaft"]
  end
  KC & NEWS & CHAT & API & BILL -.->|Publish| K
  K -.->|Consume| API & CHAT & NOTI
  subgraph DATA["Data and documents"]
    subgraph PG["PostgreSQL 16 · same instance"]
      DC[("homespace_core")]
      DP[("homespace_payment")]
      DK[("keycloak")]
    end
    VEC[("homespace_ai · pgvector")]
    M[("MongoDB 7")]
    R[("Redis 7")]
    S["AWS S3"]
    PDF["Gotenberg 8"]
  end
  API & BILL --> DC
  PAY --> DP
  KC --> DK
  AI --> VEC
  CHAT & NEWS & NOTI & AI --> M
  GW & API --> R
  API & CHAT & NEWS --> S
  API & BILL --> PDF
  subgraph EXT["Selected external dependencies"]
    ETH["Ethereum Sepolia<br/>ContractDocumentRegistry · EthPayment"]
    LLM["OpenAI · Jev"]
    PRICE["CoinGecko"]
  end
  PAY -->|Verify ETH| ETH
  API -->|Register document hash| ETH
  PAY --> PRICE
  AI --> LLM
  ML["Offline ML pipeline"] -.->|price_model.pkl| AI
  classDef highlight fill:#fff4dd,stroke:#d97706,stroke-width:2px,color:#713f12
  class BILL,PAY highlight
```

Web, mobile and admin clients sign in through Keycloak using OpenID Connect and PKCE. Spring Cloud Gateway validates JWTs with the issuer's public keys. It uses Eureka to find services, OpenFeign to retrieve permissions from Core, Redis for rate limiting and Resilience4j for circuit breakers.

| Connection | Path through the system |
|---|---|
| Business APIs | Gateway routes requests to Core, Chat, News, Notification or AI. Eureka supplies addresses. |
| Realtime chat | Web and mobile use Socket.IO through Gateway. Chat manages signaling and issues Agora tokens. Audio and video travel through Agora RTC. |
| Realtime notifications | Web opens a dedicated Socket.IO connection to Notification. Admin and mobile use the Gateway socket route. Notification verifies the JWT for the connection. |
| Membership payments | Core calls Payment over internal HTTP using Docker DNS. Payment has no public Gateway route or Eureka registration. |
| Email delivery | Notification discovers Core through Eureka and fetches the authorized recipient address and PDF attachments over internal HTTP. |
| Media | Core, Chat and News manage S3 objects. Clients can transfer files using time-limited signed URLs. |
| AI tools | User requests pass through Gateway. The moderation worker discovers Core through Eureka and uses a dedicated internal API. |

### Inside Core

Core is one Spring Boot application assembled from seven Maven modules. Its notification outboxes belong to the business modules that produce the events.

| Module | Responsibilities |
|---|---|
| `hs-api-service` | HTTP controllers, access checks, internal APIs, startup and operations |
| `hs-user-service` | Accounts, permissions, profiles, VNPT eKYC and Keycloak synchronization |
| `hs-listing-service` | Listings, properties, discovery, viewings, rental requests and posting entitlements |
| `hs-contract-service` | Deposits, leases, amendments, digital signing, recurring billing, disputes and settlement |
| `hs-billing-service` | Payments and refunds, evidence, receipts, membership orders, ETH quotes and the membership Saga |
| `hs-storage-service` | S3 access and signed URLs |
| `hs-common-service` | Shared types, errors and utilities |

## Rental billing and membership purchases

**Rent and deposits.** Tenants and landlords pay one another by bank transfer or cash. Core supports VietQR, evidence uploads, confirmations, refunds and disputes. HomeSpace does not take custody of those funds.

**Membership via SePay.** Payment signs a checkout form with HMAC-SHA256 and the client submits it to SePay. SePay sends its IPN to Gateway and Core. Core checks the provider credential through Payment and validates the order and amount. A browser redirect alone cannot activate an order.

**Membership via ETH.** Payment verifies wallet ownership, reads the ETH/VND rate from CoinGecko and signs an EIP-712 quote. Core stores the quote. The customer signs a transaction in MetaMask and submits it to `EthPayment` on Sepolia. Payment verifies the transaction and receipt over Ethereum JSON-RPC using Web3j.

**Document proofs.** Core uses VNPT SmartCA for digital signatures and records a SHA-256 proof through `ContractDocumentRegistry` on Sepolia. The original document stays off-chain. Both contracts use Solidity, Foundry and OpenZeppelin.

### Membership Saga

```mermaid
sequenceDiagram
  autonumber
  participant C as Core Billing
  participant P as Payment Service
  participant A as Admin via Gateway
  participant K as Kafka
  participant N as Notification
  C->>C: T1 · Save VERIFIED by provider and transaction number
  C->>P: T2 · POST settlements · RESERVED
  P->>P: Bind provider transaction to one order
  P-->>C: Reservation recorded
  alt Order can be fulfilled
    C->>C: T3 · Grant credits, save receipt, outbox and ACTIVATED
    C->>P: T4 · APPLIED
    P-->>C: APPLIED
    C->>C: T5 · COMPLETED
  else Extra payment or order cannot be fulfilled
    C->>C: T3 · Record refund obligation, outbox and COMPENSATING
    C->>P: T4 · REFUND_REQUIRED
    P-->>C: REFUND_REQUIRED
    C->>C: T5 · REFUND_PENDING
    Note over A,C: Authorized staff completes refund outside HomeSpace
    A->>C: Confirm refund reference
    C->>C: REFUND_RECORDED
    C->>P: REFUNDED
    P-->>C: REFUNDED
    C->>C: COMPENSATED
  end
  Note over C,N: Independent branch eligible immediately after T3 commits
  C-->>K: Publish outbox event with stable eventId
  K-->>N: Deliver or redeliver
  N->>N: Store once per recipient and source event
  N->>C: HTTP ACK for stored notification
```

The outbox branch can start as soon as T3 commits, independently of T4 and T5. Granting credits does not wait for an email or notification acknowledgement.

| Failure or repeat | How the system handles it |
|---|---|
| A provider callback arrives twice | Core deduplicates on provider and transaction number. Payment checks the Saga ID, order, provider transaction and amount under a row lock. Identical transitions return the stored state. Conflicts return HTTP 409. |
| Payment acknowledged a step but the response was lost | Core resumes from the persisted Saga state. The scheduler scans due work every 15 seconds with backoff. After eight consecutive failures, an administrator can retry the pending step. |
| Funds arrived but the order cannot be fulfilled, or an extra payment arrived | Core records a refund obligation. Authorized staff issue the refund externally and submit the reference. The Saga then records the completed compensation. |
| Kafka is unavailable | The business transaction and outbox record have committed together. A publisher retries delivery using the same event ID. |

## Kafka and notification delivery

```mermaid
flowchart LR
  KC["Keycloak SPI"] -.->|User events| USER["Core · User"]
  USER -.->|Profile changed| CHAT["Chat"]
  NEWS["News"] -.->|Publication| BC["Core · Broadcast"]
  BC --> OB[("Core notification outboxes")]
  DOM["Core · Billing, Listing, Contract, User"] --> OB
  OB --> PUB["Polling publishers"]
  PUB -.->|Notification events| N["Notification consumer"]
  CHAT -.->|Notification events| N
  BC -.-> NDLT["News DLT"]
  N -.-> DLT["Notification DLT"]
  N --> M[("MongoDB · deduplication")]
  M --> WORK["Delivery and ACK workers"]
  WORK -->|Stored ACK| BILL["Core · Billing"]
  WORK -->|Recipient email and PDF lookup| CORE["Core internal APIs"]
  WORK --> MAIL["Resend · email"]
  WORK --> PUSH["Firebase Cloud Messaging"]
  N --> RT["In-app · Socket.IO"]
```

| Topic | Producer → consumer or destination |
|---|---|
| `keycloak-user-events` | Keycloak event listener → Core User |
| `homespace.user.chat-profile.v1` | Core User → Chat |
| `homespace.news.events.v1` | News → Core broadcast processing |
| `homespace.news.events.dlt.v1` | Core → dead-letter topic for news |
| `homespace.notification.events.v1` | Core and Chat → Notification |
| `homespace.notification.events.dlt.v1` | Notification → dead-letter topic for notifications |

The reference deployment uses a single KRaft broker and controller with replication factor one. Notification deduplicates by recipient and source event ID in MongoDB. It can deliver in-app updates over Socket.IO, push notifications through Firebase Cloud Messaging and email through Resend using Handlebars templates.

The HTTP acknowledgement to Core means Notification stored the membership event. Broker delivery, storage, email delivery and a user reading a notification are separate milestones.

## AI, retrieval and price estimates

```mermaid
flowchart TB
  V[("PostgreSQL + pgvector")]
  G["Gateway"] -->|AI requests| A["FastAPI · Uvicorn"]
  A -->|Chat history| M[("MongoDB")]
  A --> T["Business tools"]
  T -->|Authorized HTTP| G
  G -->|Business APIs| C["Core API"]
  subgraph RUN["AI Service · one process in production Compose"]
    A --> Q["Hybrid retrieval"]
    B["Markdown seed and admin knowledge"] --> W["Ingestion worker"]
    W --> E["Local E5 · 384 dimensions"]
    Q --> E
    W --> V
    Q -->|Cosine and full-text| V
    A --> P["Price estimator"]
    R["Listing review worker"]
  end
  A -->|Responses API| O["OpenAI"]
  A -->|Rental request scoring| J["Jev · OpenCode System One"]
  R -->|Moderation| J
  R -->|Internal queue and verdict| C
  R --> P
  L["Offline lab · Random Forest"] -.->|Publish price_model.pkl| P
```

FastAPI serves requests while background tasks ingest knowledge, maintain Eureka registration and review listings when enabled. The API and ingestion worker share one local embedding model. Alembic runs before the application starts.

- **Knowledge retrieval.** Sentence Transformers and PyTorch encode text with multilingual E5. PostgreSQL combines 384-dimensional pgvector cosine search with full-text search. OpenAI generates answers and plans tool calls. Jev through OpenCode System One supports structured reviews.
- **Business data.** The assistant uses authorized APIs for listings, viewings, leases and rental requests. The review worker reads a dedicated queue and submits verdicts to Core. AI has no direct connection to the Core database.
- **Pricing.** The offline Python pipeline uses pandas, NumPy and scikit-learn to train and evaluate a random forest. A publication step copies the approved joblib artifact into the AI repository. Online inference loads `price_model.pkl` locally.

## Data and operations

| Resource | Ownership and use |
|---|---|
| PostgreSQL 16 | One instance hosts `keycloak`, `homespace_core` and `homespace_payment`. Core owns orders, quotes, entitlements, receipts, Sagas and outboxes. Payment owns wallet challenges and provider settlements. IDs link transactions across the two databases. |
| PostgreSQL with pgvector | A separate instance hosts `homespace_ai` for knowledge, document versions, chunks, embeddings and ingestion jobs. |
| MongoDB | Chat messages, news, notifications and AI conversations use service-specific data stores. |
| Redis | Gateway rate limiting, listing views and nearby search budgets |
| S3 and Gotenberg | S3 stores files. Gotenberg uses LibreOffice for DOCX conversion and Chromium for HTML receipts. Core uses poi-tl, Thymeleaf, PDFBox and Bouncy Castle. |
| Maps and locations | Vietmap, TomTom POIs and Google Maps support location and directions. The offline pipeline also uses OpenStreetMap Nominatim. |

The deployment guide places Web and Admin on Vercel and the backend on AWS EC2 with Dokploy, Traefik and Docker Compose. GitHub Actions and Buildx publish service images to Docker Hub. The Android workflow supports local APK builds. Spring Boot Actuator, Micrometer, NestJS Terminus and Dokploy expose health and resource signals. The optional `tools` profile adds pgAdmin, RedisInsight and Kafka UI.

See the [source and dependency inventory](TECHNOLOGIES.md) for the reviewed revisions, build tools and CI workflows.
