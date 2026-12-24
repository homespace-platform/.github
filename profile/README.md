<div align="center">

# HomeSpace Platform

<img src="https://raw.githubusercontent.com/homespace-platform/.github/master/profile/assets/brand/logo-vertical.jpg" width="160" alt="HomeSpace">

**An intelligent rental platform: search, rent, sign and pay online, with AI assistance and blockchain-verified contracts.**

[Tiếng Việt](README.vi.md) · **English**

![Status](https://img.shields.io/badge/status-staging-f59e0b?style=for-the-badge)
![Architecture](https://img.shields.io/badge/architecture-microservices-2563eb?style=for-the-badge)
![Repos](https://img.shields.io/badge/repositories-14-16a34a?style=for-the-badge)

![Java](https://img.shields.io/badge/Java_21-ED8B00?logo=openjdk&logoColor=white&style=flat-square)
![Spring](https://img.shields.io/badge/Spring_Boot-6DB33F?logo=springboot&logoColor=white&style=flat-square)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?logo=typescript&logoColor=white&style=flat-square)
![Next.js](https://img.shields.io/badge/Next.js-000000?logo=nextdotjs&logoColor=white&style=flat-square)
![React Native](https://img.shields.io/badge/React_Native-61DAFB?logo=react&logoColor=black&style=flat-square)
![NestJS](https://img.shields.io/badge/NestJS-E0234E?logo=nestjs&logoColor=white&style=flat-square)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white&style=flat-square)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white&style=flat-square)
![Solidity](https://img.shields.io/badge/Solidity-363636?logo=solidity&logoColor=white&style=flat-square)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white&style=flat-square)
![MongoDB](https://img.shields.io/badge/MongoDB-47A248?logo=mongodb&logoColor=white&style=flat-square)
![Kafka](https://img.shields.io/badge/Kafka-231F20?logo=apachekafka&logoColor=white&style=flat-square)
![Keycloak](https://img.shields.io/badge/Keycloak-4D4D4D?logo=keycloak&logoColor=white&style=flat-square)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white&style=flat-square)

</div>

---

## About

HomeSpace connects tenants and landlords across Web and Mobile. It covers the whole rental journey: discovering listings on a map, booking viewings, requesting and depositing, drafting and digitally signing contracts, monthly billing and payments, real-time chat and notifications. An AI assistant answers questions and recommends rooms, and every signed contract has a tamper-evident proof on the blockchain.

### Research paper

<p align="center">
  <a href="https://github.com/homespace-platform/.github/blob/master/profile/assets/research/ssrc-2026.pdf">
    <img src="https://raw.githubusercontent.com/homespace-platform/.github/master/profile/assets/research/ssrc-2026-preview.png" width="360" alt="First page of the HomeSpace paper. Open the full PDF.">
  </a>
</p>

<p align="center">
  <strong>HomeSpace: A Rental Platform with an AI Assistant and Electronic Contract Signing</strong><br>
  <em>Student Scientific Research Communication</em>, Volume II, 2026<br>
  <a href="https://github.com/homespace-platform/.github/blob/master/profile/assets/research/ssrc-2026.pdf">Read PDF</a> · <a href="https://ssrc.fit.iuh.edu.vn/conf/article/view/556">View on SSRC</a>
</p>

### System architecture

The diagram shows how the web client, mobile app and admin portal connect to backend services, databases and external integrations.

[![HomeSpace system architecture. Open the full-size diagram.](https://raw.githubusercontent.com/homespace-platform/.github/master/profile/assets/diagrams/architecture.png)](https://raw.githubusercontent.com/homespace-platform/.github/master/profile/assets/diagrams/architecture.png)

### Deployment and CI/CD

GitHub Actions tests and packages backend services for deployment to AWS EC2 through Dokploy. Vercel deploys the web client and admin portal. The team builds and signs the Android APK locally and publishes it through GitHub Releases.

[![HomeSpace deployment pipeline. Open the full-size diagram.](https://raw.githubusercontent.com/homespace-platform/.github/master/profile/assets/diagrams/deployment.png)](https://raw.githubusercontent.com/homespace-platform/.github/master/profile/assets/diagrams/deployment.png)

## Status

The platform is **running on staging** and is being stabilised before the production launch.

## Highlights

- **Microservices** built with Java, TypeScript, Python and Solidity.
- **Search and discover** with Vietnamese province/ward filters, map and nearby places.
- **End-to-end rental flow** from viewing to deposit, lease, amendments and monthly billing.
- **E-contracts** with VNPT SmartCA digital signatures and on-chain SHA-256 proofs.
- **AI assistant** (RAG, tool calling), price suggestion and automatic listing moderation.
- **Real-time** chat, voice/video calls, push, email and in-app notifications.
- **Operations ready**: admin portal, KYC (VNPT eKYC), Dokploy deployment, CI image pipelines.

## Architecture

Clients talk only to the API Gateway. The gateway verifies Keycloak JWTs and forwards a trusted identity to services discovered through Eureka. Core calls Payment over internal HTTP for membership payments and publishes notification events through Kafka.

```mermaid
flowchart TB
    subgraph Clients
        web["Web<br/>Next.js on Vercel"]
        mobile["Mobile<br/>Expo / React Native"]
        admin["Admin Portal<br/>React + Vite on Vercel"]
    end
    kc["Keycloak<br/>custom image"]
    web & mobile & admin -- "OIDC login" --> kc
    web & mobile & admin -- "HTTPS + JWT" --> gw["API Gateway :8080<br/>JWT - routing - rate limit - circuit breaker"]
    kc -. "JWKS" .-> gw
    gw -- "lb://" --> core["Core API :8081<br/>users - listings - rentals - contracts - billing"]
    core -- "internal HTTP" --> payment["Payment :8086<br/>Membership payments via SePay and ETH"]
    gw -- "lb://" --> ai["AI Service :8084<br/>RAG - tools - price - moderation"]
    gw -- "lb://" --> chat["Chat :8082"]
    gw -- "lb://" --> news["News :8083"]
    gw -- "lb://" --> notif["Notification :8085"]
    eureka["Discovery :8761"]
    gw & core & ai & chat & news & notif -. "register" .-> eureka
    ai -- "tools via gateway" --> gw
    subgraph Data
        pg[("PostgreSQL<br/>keycloak<br/>homespace_core<br/>homespace_payment")]
        pgv[("PostgreSQL + pgvector<br/>AI")]
        mongo[("MongoDB<br/>chat - news - notification - AI chat")]
        redis[("Redis")]
        kafka{{"Kafka"}}
    end
    core --> pg & redis
    kc & payment --> pg
    ai --> pgv & mongo
    chat & news & notif --> mongo
    gw --> redis
    core & chat & news & kc --> kafka --> notif
    s3[("AWS S3")]
    core & chat & news --> s3
    chain["Smart contracts<br/>Ethereum Sepolia"]
    core -- "document proofs" --> chain
    payment -- "ETH verification" --> chain
    ml["Machine learning lab"] -. "price_model.pkl" .-> ai
    classDef client fill:#dbeafe,stroke:#2563eb
    classDef edge fill:#fef3c7,stroke:#d97706
    class web,mobile,admin client
    class gw,kc,eureka edge
```

### Core journey

```mermaid
sequenceDiagram
    autonumber
    actor T as Tenant
    actor L as Landlord
    participant GW as Gateway
    participant C as Core API
    participant N as Notification
    participant BC as Smart contract
    T->>GW: Request viewing / rental
    GW->>C: Verified identity (X-User-*)
    C-->>N: Kafka event (outbox)
    N-->>L: In-app, push, email
    L->>GW: Approve, deposit
    C->>C: Draft contract (PDF via Gotenberg)
    T->>C: Sign (VNPT SmartCA)
    L->>C: Sign (VNPT SmartCA)
    C->>BC: Register SHA-256 of signed PDF
    BC-->>C: Transaction hash
    C-->>T: Verified, monthly billing starts
```

### Architecture guides

Rent and deposits move directly between tenants and landlords. When a landlord buys listing credits, Core coordinates the purchase, Payment verifies the SePay or ETH transaction, and Notification delivers the receipt.

[Explore the service map, payment Saga, Kafka and AI diagrams](https://github.com/homespace-platform/.github/blob/master/profile/ARCHITECTURE.md) · [Browse the technology inventory](https://github.com/homespace-platform/.github/blob/master/profile/TECHNOLOGIES.md)

## Repositories

| Repository | Role | Stack | Activity |
|---|---|---|---|
| [`hs-web-app`](https://github.com/homespace-platform/hs-web-app) | Customer web app | Next.js 16 · React 19 | ![commits](https://img.shields.io/github/commit-activity/t/homespace-platform/hs-web-app?style=flat-square&label=commits) ![last](https://img.shields.io/github/last-commit/homespace-platform/hs-web-app?style=flat-square&label=) |
| [`hs-mobile-app`](https://github.com/homespace-platform/hs-mobile-app) | Android / iOS app | Expo 54 · React Native | ![commits](https://img.shields.io/github/commit-activity/t/homespace-platform/hs-mobile-app?style=flat-square&label=commits) ![last](https://img.shields.io/github/last-commit/homespace-platform/hs-mobile-app?style=flat-square&label=) |
| [`hs-admin-portal`](https://github.com/homespace-platform/hs-admin-portal) | Back-office portal | React 19 · Vite 8 | ![commits](https://img.shields.io/github/commit-activity/t/homespace-platform/hs-admin-portal?style=flat-square&label=commits) ![last](https://img.shields.io/github/last-commit/homespace-platform/hs-admin-portal?style=flat-square&label=) |
| [`hs-gateway-server`](https://github.com/homespace-platform/hs-gateway-server) | API Gateway: JWT, routing, rate limit | Spring Cloud Gateway | ![commits](https://img.shields.io/github/commit-activity/t/homespace-platform/hs-gateway-server?style=flat-square&label=commits) ![last](https://img.shields.io/github/last-commit/homespace-platform/hs-gateway-server?style=flat-square&label=) |
| [`hs-discovery-server`](https://github.com/homespace-platform/hs-discovery-server) | Service registry | Eureka | ![commits](https://img.shields.io/github/commit-activity/t/homespace-platform/hs-discovery-server?style=flat-square&label=commits) ![last](https://img.shields.io/github/last-commit/homespace-platform/hs-discovery-server?style=flat-square&label=) |
| [`hs-core-api`](https://github.com/homespace-platform/hs-core-api) | Users, listings, rentals, contracts, payments | Spring Boot 4.1 · Java 21 | ![commits](https://img.shields.io/github/commit-activity/t/homespace-platform/hs-core-api?style=flat-square&label=commits) ![last](https://img.shields.io/github/last-commit/homespace-platform/hs-core-api?style=flat-square&label=) |
| [`hs-payment-service`](https://github.com/homespace-platform/hs-payment-service) | Membership payments via SePay and ETH (Sepolia) | Spring Boot 4.1 · Java 21 | ![commits](https://img.shields.io/github/commit-activity/t/homespace-platform/hs-payment-service?style=flat-square&label=commits) ![last](https://img.shields.io/github/last-commit/homespace-platform/hs-payment-service?style=flat-square&label=) |
| [`hs-ai-service`](https://github.com/homespace-platform/hs-ai-service) | RAG assistant, price suggestion, moderation | FastAPI · pgvector | ![commits](https://img.shields.io/github/commit-activity/t/homespace-platform/hs-ai-service?style=flat-square&label=commits) ![last](https://img.shields.io/github/last-commit/homespace-platform/hs-ai-service?style=flat-square&label=) |
| [`hs-chat-service`](https://github.com/homespace-platform/hs-chat-service) | Real-time chat and calls | NestJS 12 · Socket.IO | ![commits](https://img.shields.io/github/commit-activity/t/homespace-platform/hs-chat-service?style=flat-square&label=commits) ![last](https://img.shields.io/github/last-commit/homespace-platform/hs-chat-service?style=flat-square&label=) |
| [`hs-news-service`](https://github.com/homespace-platform/hs-news-service) | News and announcements | NestJS 12 · S3 | ![commits](https://img.shields.io/github/commit-activity/t/homespace-platform/hs-news-service?style=flat-square&label=commits) ![last](https://img.shields.io/github/last-commit/homespace-platform/hs-news-service?style=flat-square&label=) |
| [`hs-notification-service`](https://github.com/homespace-platform/hs-notification-service) | In-app, push and email notifications | NestJS 12 · Kafka · FCM | ![commits](https://img.shields.io/github/commit-activity/t/homespace-platform/hs-notification-service?style=flat-square&label=commits) ![last](https://img.shields.io/github/last-commit/homespace-platform/hs-notification-service?style=flat-square&label=) |
| [`hs-smart-contract-blockchain`](https://github.com/homespace-platform/hs-smart-contract-blockchain) | On-chain contract proofs, ETH payment | Solidity · Foundry | ![commits](https://img.shields.io/github/commit-activity/t/homespace-platform/hs-smart-contract-blockchain?style=flat-square&label=commits) ![last](https://img.shields.io/github/last-commit/homespace-platform/hs-smart-contract-blockchain?style=flat-square&label=) |
| [`hs-infra`](https://github.com/homespace-platform/hs-infra) | Docker Compose, Keycloak, deployment guide | Compose · Keycloak 26 | ![commits](https://img.shields.io/github/commit-activity/t/homespace-platform/hs-infra?style=flat-square&label=commits) ![last](https://img.shields.io/github/last-commit/homespace-platform/hs-infra?style=flat-square&label=) |
| [`hs-machine-learning`](https://github.com/homespace-platform/hs-machine-learning) | Price model lab and seed data | scikit-learn · uv | ![commits](https://img.shields.io/github/commit-activity/t/homespace-platform/hs-machine-learning?style=flat-square&label=commits) ![last](https://img.shields.io/github/last-commit/homespace-platform/hs-machine-learning?style=flat-square&label=) |

## Live statistics

<!--STATS:START-->
| Repositories | Commits | Stars | Languages |
|:-:|:-:|:-:|:-:|
| **14** | **1,775** | **13** | **14** |

| Repository | Main language | Commits | Last push |
|---|---|--:|---|
| [`hs-web-app`](https://github.com/homespace-platform/hs-web-app) | TypeScript | 477 | 2026-12-21 |
| [`hs-core-api`](https://github.com/homespace-platform/hs-core-api) | Java | 388 | 2026-12-17 |
| [`hs-infra`](https://github.com/homespace-platform/hs-infra) | Java | 209 | 2026-12-21 |
| [`hs-mobile-app`](https://github.com/homespace-platform/hs-mobile-app) | TypeScript | 173 | 2026-12-21 |
| [`hs-admin-portal`](https://github.com/homespace-platform/hs-admin-portal) | TypeScript | 158 | 2026-12-21 |
| [`hs-ai-service`](https://github.com/homespace-platform/hs-ai-service) | Python | 129 | 2026-12-18 |
| [`hs-gateway-server`](https://github.com/homespace-platform/hs-gateway-server) | Java | 69 | 2026-12-06 |
| [`hs-notification-service`](https://github.com/homespace-platform/hs-notification-service) | TypeScript | 56 | 2026-12-17 |
| [`hs-chat-service`](https://github.com/homespace-platform/hs-chat-service) | TypeScript | 42 | 2026-12-06 |
| [`hs-news-service`](https://github.com/homespace-platform/hs-news-service) | TypeScript | 23 | 2026-12-21 |
| [`hs-smart-contract-blockchain`](https://github.com/homespace-platform/hs-smart-contract-blockchain) | Solidity | 20 | 2026-12-06 |
| [`hs-discovery-server`](https://github.com/homespace-platform/hs-discovery-server) | Dockerfile | 14 | 2026-12-06 |
| [`hs-machine-learning`](https://github.com/homespace-platform/hs-machine-learning) | Jupyter Notebook | 14 | 2026-12-16 |
| [`hs-payment-service`](https://github.com/homespace-platform/hs-payment-service) | Java | 3 | 2026-12-15 |

```mermaid
pie showData title Commits by repository
    "hs-web-app" : 477
    "hs-core-api" : 388
    "hs-infra" : 209
    "hs-mobile-app" : 173
    "hs-admin-portal" : 158
    "hs-ai-service" : 129
    "hs-gateway-server" : 69
    "hs-notification-service" : 56
    "hs-chat-service" : 42
    "hs-news-service" : 23
    "hs-smart-contract-blockchain" : 20
    "hs-discovery-server" : 14
    "hs-machine-learning" : 14
    "hs-payment-service" : 3
```

```mermaid
pie title Code by language
    "TypeScript" : 42.0
    "Java" : 34.2
    "JavaScript" : 10.9
    "Python" : 8.4
    "Jupyter Notebook" : 4.1
    "HTML" : 0.2
    "Solidity" : 0.1
    "CSS" : 0.1
    "Other" : 0.1
```

<sub>Updated automatically · 2026-12-24 13:34 UTC</sub>
<!--STATS:END-->

## Getting started

1. Start the shared infrastructure with [`hs-infra`](https://github.com/homespace-platform/hs-infra) (`docker compose up -d --wait`).
2. Run `hs-discovery-server`, then `hs-gateway-server`, then `hs-payment-service` and `hs-core-api`.
3. Run the optional services (`hs-ai-service`, chat, news, notification).
4. Run a client: `hs-web-app`, `hs-admin-portal` or `hs-mobile-app`.

Each repository README lists prerequisites, environment variables and commands. Production deployment is documented in [`hs-infra/deploy/dokploy.md`](https://github.com/homespace-platform/hs-infra/blob/master/deploy/dokploy.md).

## Roles

System roles (`CUSTOMER`, `ADMIN`, …) control platform capabilities. Business roles (`LANDLORD`, `TENANT`, `LESSOR`, `LESSEE`) are contextual: one account can be a landlord on one listing and a tenant on another.

## Conventions

- Work happens on `master`; commits follow Conventional Commits.
- Configuration comes from environment variables; secrets are never committed.
- Every repository ships bilingual README (English default, Vietnamese in `README.vi.md`).

---

<div align="center">

Released under the [MIT License](../LICENSE).

</div>
