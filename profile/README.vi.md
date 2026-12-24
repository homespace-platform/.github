<div align="center">

# HomeSpace Platform

<img src="https://raw.githubusercontent.com/homespace-platform/.github/master/profile/assets/brand/logo-vertical.jpg" width="160" alt="HomeSpace">

**Nền tảng thuê nhà thông minh: tìm, thuê, ký và thanh toán trực tuyến, có trợ lý AI và hợp đồng xác thực bằng blockchain.**

[English](README.md) · **Tiếng Việt**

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

## Giới thiệu

HomeSpace kết nối người thuê và chủ nhà trên Web và Mobile, bao phủ toàn bộ hành trình thuê: tìm tin trên bản đồ, đặt lịch xem, yêu cầu thuê và đặt cọc, soạn và ký số hợp đồng, hóa đơn và thanh toán hằng tháng, chat và thông báo thời gian thực. Trợ lý AI giải đáp và gợi ý phòng, mỗi hợp đồng đã ký đều có bằng chứng chống sửa đổi trên blockchain.

### Nghiên cứu khoa học

<p align="center">
  <a href="https://github.com/homespace-platform/.github/blob/master/profile/assets/research/ssrc-2026.pdf">
    <img src="https://raw.githubusercontent.com/homespace-platform/.github/master/profile/assets/research/ssrc-2026-preview.png" width="360" alt="Trang đầu bài báo HomeSpace. Nhấn để đọc toàn văn PDF.">
  </a>
</p>

<p align="center">
  <strong>HomeSpace: Nền tảng thuê nhà tích hợp trợ lý AI và ký hợp đồng điện tử</strong><br>
  <em>Student Scientific Research Communication</em>, Tập II, 2026<br>
  <a href="https://github.com/homespace-platform/.github/blob/master/profile/assets/research/ssrc-2026.pdf">Đọc PDF</a> · <a href="https://ssrc.fit.iuh.edu.vn/conf/article/view/556">Xem trên SSRC</a>
</p>

### Kiến trúc hệ thống

Sơ đồ mô tả cách web, ứng dụng di động và trang quản trị kết nối với các dịch vụ, cơ sở dữ liệu và hệ thống bên ngoài.

[![Kiến trúc HomeSpace. Nhấn để xem ảnh gốc.](https://raw.githubusercontent.com/homespace-platform/.github/master/profile/assets/diagrams/architecture.png)](https://raw.githubusercontent.com/homespace-platform/.github/master/profile/assets/diagrams/architecture.png)

### Triển khai và CI/CD

GitHub Actions kiểm thử và đóng gói các dịch vụ backend. Dokploy triển khai chúng trên AWS EC2. Vercel triển khai web và trang quản trị. Nhóm phát triển build và ký APK Android trên máy cục bộ rồi phát hành qua GitHub Releases.

[![Quy trình triển khai HomeSpace. Nhấn để xem ảnh gốc.](https://raw.githubusercontent.com/homespace-platform/.github/master/profile/assets/diagrams/deployment.png)](https://raw.githubusercontent.com/homespace-platform/.github/master/profile/assets/diagrams/deployment.png)

## Trạng thái

Hệ thống đang **chạy trên staging** và được ổn định hóa trước khi ra mắt production.

## Điểm nổi bật

- **Kiến trúc microservice** sử dụng Java, TypeScript, Python và Solidity.
- **Tìm kiếm** theo tỉnh/phường Việt Nam, bản đồ và tiện ích xung quanh.
- **Quy trình thuê trọn vẹn** từ xem nhà, đặt cọc, hợp đồng thuê, phụ lục đến hóa đơn hằng tháng.
- **Hợp đồng điện tử** ký số VNPT SmartCA và proof SHA-256 trên blockchain.
- **Trợ lý AI** (RAG, tool calling), gợi ý giá và kiểm duyệt tin đăng tự động.
- **Thời gian thực**: chat, gọi thoại/video, push, email và thông báo trong ứng dụng.
- **Sẵn sàng vận hành**: cổng admin, KYC (VNPT eKYC), triển khai Dokploy, pipeline build image CI.

## Kiến trúc

Client chỉ gọi API Gateway. Gateway xác thực JWT Keycloak và chuyển danh tính tin cậy cho các service được tìm qua Eureka. Core gọi trực tiếp Payment qua HTTP nội bộ để xử lý thanh toán hội viên. Core gửi sự kiện thông báo qua Kafka.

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

### Hành trình chính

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

### Tìm hiểu kiến trúc

Người thuê và chủ nhà thanh toán tiền thuê, tiền cọc trực tiếp với nhau. Khi chủ nhà mua lượt đăng tin, Core điều phối đơn hàng, Payment xác minh giao dịch SePay hoặc ETH và Notification gửi phiếu thu.

[Xem sơ đồ dịch vụ, Saga hội viên, Kafka và AI](https://github.com/homespace-platform/.github/blob/master/profile/ARCHITECTURE.vi.md) · [Tra cứu công nghệ và mã nguồn](https://github.com/homespace-platform/.github/blob/master/profile/TECHNOLOGIES.md)

## Danh sách repository

| Repo | Vai trò | Công nghệ | Hoạt động |
|---|---|---|---|
| [`hs-web-app`](https://github.com/homespace-platform/hs-web-app) | Web khách hàng | Next.js 16 · React 19 | ![commits](https://img.shields.io/github/commit-activity/t/homespace-platform/hs-web-app?style=flat-square&label=commits) ![last](https://img.shields.io/github/last-commit/homespace-platform/hs-web-app?style=flat-square&label=) |
| [`hs-mobile-app`](https://github.com/homespace-platform/hs-mobile-app) | Ứng dụng Android / iOS | Expo 54 · React Native | ![commits](https://img.shields.io/github/commit-activity/t/homespace-platform/hs-mobile-app?style=flat-square&label=commits) ![last](https://img.shields.io/github/last-commit/homespace-platform/hs-mobile-app?style=flat-square&label=) |
| [`hs-admin-portal`](https://github.com/homespace-platform/hs-admin-portal) | Cổng quản trị | React 19 · Vite 8 | ![commits](https://img.shields.io/github/commit-activity/t/homespace-platform/hs-admin-portal?style=flat-square&label=commits) ![last](https://img.shields.io/github/last-commit/homespace-platform/hs-admin-portal?style=flat-square&label=) |
| [`hs-gateway-server`](https://github.com/homespace-platform/hs-gateway-server) | API Gateway: JWT, định tuyến, giới hạn tốc độ | Spring Cloud Gateway | ![commits](https://img.shields.io/github/commit-activity/t/homespace-platform/hs-gateway-server?style=flat-square&label=commits) ![last](https://img.shields.io/github/last-commit/homespace-platform/hs-gateway-server?style=flat-square&label=) |
| [`hs-discovery-server`](https://github.com/homespace-platform/hs-discovery-server) | Service registry | Eureka | ![commits](https://img.shields.io/github/commit-activity/t/homespace-platform/hs-discovery-server?style=flat-square&label=commits) ![last](https://img.shields.io/github/last-commit/homespace-platform/hs-discovery-server?style=flat-square&label=) |
| [`hs-core-api`](https://github.com/homespace-platform/hs-core-api) | Người dùng, tin đăng, thuê, hợp đồng, thanh toán | Spring Boot 4.1 · Java 21 | ![commits](https://img.shields.io/github/commit-activity/t/homespace-platform/hs-core-api?style=flat-square&label=commits) ![last](https://img.shields.io/github/last-commit/homespace-platform/hs-core-api?style=flat-square&label=) |
| [`hs-payment-service`](https://github.com/homespace-platform/hs-payment-service) | Thanh toán hội viên qua SePay và ETH (Sepolia) | Spring Boot 4.1 · Java 21 | ![commits](https://img.shields.io/github/commit-activity/t/homespace-platform/hs-payment-service?style=flat-square&label=commits) ![last](https://img.shields.io/github/last-commit/homespace-platform/hs-payment-service?style=flat-square&label=) |
| [`hs-ai-service`](https://github.com/homespace-platform/hs-ai-service) | Trợ lý RAG, gợi ý giá, kiểm duyệt | FastAPI · pgvector | ![commits](https://img.shields.io/github/commit-activity/t/homespace-platform/hs-ai-service?style=flat-square&label=commits) ![last](https://img.shields.io/github/last-commit/homespace-platform/hs-ai-service?style=flat-square&label=) |
| [`hs-chat-service`](https://github.com/homespace-platform/hs-chat-service) | Chat realtime và gọi | NestJS 12 · Socket.IO | ![commits](https://img.shields.io/github/commit-activity/t/homespace-platform/hs-chat-service?style=flat-square&label=commits) ![last](https://img.shields.io/github/last-commit/homespace-platform/hs-chat-service?style=flat-square&label=) |
| [`hs-news-service`](https://github.com/homespace-platform/hs-news-service) | Tin tức và thông báo chung | NestJS 12 · S3 | ![commits](https://img.shields.io/github/commit-activity/t/homespace-platform/hs-news-service?style=flat-square&label=commits) ![last](https://img.shields.io/github/last-commit/homespace-platform/hs-news-service?style=flat-square&label=) |
| [`hs-notification-service`](https://github.com/homespace-platform/hs-notification-service) | Thông báo trong app, push, email | NestJS 12 · Kafka · FCM | ![commits](https://img.shields.io/github/commit-activity/t/homespace-platform/hs-notification-service?style=flat-square&label=commits) ![last](https://img.shields.io/github/last-commit/homespace-platform/hs-notification-service?style=flat-square&label=) |
| [`hs-smart-contract-blockchain`](https://github.com/homespace-platform/hs-smart-contract-blockchain) | Proof hợp đồng on-chain, thanh toán ETH | Solidity · Foundry | ![commits](https://img.shields.io/github/commit-activity/t/homespace-platform/hs-smart-contract-blockchain?style=flat-square&label=commits) ![last](https://img.shields.io/github/last-commit/homespace-platform/hs-smart-contract-blockchain?style=flat-square&label=) |
| [`hs-infra`](https://github.com/homespace-platform/hs-infra) | Docker Compose, Keycloak, hướng dẫn triển khai | Compose · Keycloak 26 | ![commits](https://img.shields.io/github/commit-activity/t/homespace-platform/hs-infra?style=flat-square&label=commits) ![last](https://img.shields.io/github/last-commit/homespace-platform/hs-infra?style=flat-square&label=) |
| [`hs-machine-learning`](https://github.com/homespace-platform/hs-machine-learning) | Lab mô hình giá và dữ liệu seed | scikit-learn · uv | ![commits](https://img.shields.io/github/commit-activity/t/homespace-platform/hs-machine-learning?style=flat-square&label=commits) ![last](https://img.shields.io/github/last-commit/homespace-platform/hs-machine-learning?style=flat-square&label=) |

## Thống kê trực tiếp

<!--STATS:START-->
| Repo | Commit | Sao | Ngôn ngữ |
|:-:|:-:|:-:|:-:|
| **14** | **1,775** | **13** | **14** |

| Repo | Ngôn ngữ chính | Commit | Push gần nhất |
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
pie showData title Commit theo repo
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
pie title Mã nguồn theo ngôn ngữ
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

<sub>Cập nhật tự động · 2026-12-24 13:34 UTC</sub>
<!--STATS:END-->

## Bắt đầu

1. Chạy hạ tầng dùng chung bằng [`hs-infra`](https://github.com/homespace-platform/hs-infra) (`docker compose up -d --wait`).
2. Chạy `hs-discovery-server`, sau đó `hs-gateway-server`, rồi `hs-payment-service` và `hs-core-api`.
3. Chạy các service tùy chọn (`hs-ai-service`, chat, news, notification).
4. Chạy một client: `hs-web-app`, `hs-admin-portal` hoặc `hs-mobile-app`.

README mỗi repo liệt kê yêu cầu, biến môi trường và lệnh chạy. Triển khai production xem [`hs-infra/deploy/dokploy.md`](https://github.com/homespace-platform/hs-infra/blob/master/deploy/dokploy.md).

## Vai trò

Role hệ thống (`CUSTOMER`, `ADMIN`, …) quyết định quyền trên nền tảng. Vai trò nghiệp vụ (`LANDLORD`, `TENANT`, `LESSOR`, `LESSEE`) theo ngữ cảnh: một tài khoản có thể là chủ nhà ở tin này và người thuê ở tin khác.

## Quy ước

- Làm việc trên `master`; commit theo Conventional Commits.
- Cấu hình bằng biến môi trường; không commit bí mật.
- Mỗi repo có README song ngữ (tiếng Anh mặc định, tiếng Việt ở `README.vi.md`).

---

<div align="center">

Phát hành theo [MIT License](../LICENSE).

</div>
