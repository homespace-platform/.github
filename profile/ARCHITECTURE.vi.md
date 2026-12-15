# Kiến trúc HomeSpace

[Trang tổ chức](README.vi.md) · [English](ARCHITECTURE.md) · [Mã nguồn và thư viện](TECHNOLOGIES.md)

HomeSpace tách nghiệp vụ cho thuê khỏi việc tích hợp cổng thanh toán hội viên. Core quản lý hợp đồng, hóa đơn, đơn hội viên và quyền đăng tin. Payment xác minh giao dịch SePay và ETH. Notification lưu và gửi thông báo độc lập với việc cấp quyền.

Tài liệu mô tả mã nguồn ngày 15/12/2026. Các cổng là cổng nội bộ. Mũi tên cho biết bên khởi tạo yêu cầu hoặc bên phát sự kiện.

## 1. Luồng truy cập

Client đăng nhập với Keycloak rồi gửi yêu cầu nghiệp vụ đến Gateway. Khi cần xem thông báo theo thời gian thực, Web mở một kết nối Socket.IO riêng đến Notification. Admin và Mobile đi qua Gateway. Phần 3 liệt kê từng đường kết nối.

## 2. Sơ đồ tổng quan

Gateway định tuyến đến các dịch vụ qua Eureka. Core gọi Payment theo địa chỉ nội bộ đã cấu hình.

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

Bên trong Core, các module chạy cùng tiến trình. Eureka cung cấp địa chỉ để bên gọi kết nối tới service. Mục 5 mô tả riêng chiều phát và nhận của từng topic Kafka.

## 3. Dịch vụ và module

| Repo | Nhãn chính và công nghệ | Trách nhiệm và kết nối |
|---|---|---|
| `hs-web-app` | Web Client · Next.js 16, React 19, TypeScript | App Router, Redux Toolkit, Axios, Keycloak JS, Tailwind CSS, shadcn/ui, Recharts. Tìm nhà, bản đồ, hợp đồng, thanh toán, chat và dashboard. Socket.IO, Agora RTC, Firebase Web Push, MetaMask qua ví trình duyệt. |
| `hs-mobile-app` | Mobile App · Expo SDK 54, React Native 0.81, React 19 | NativeWind, AuthSession + PKCE, SecureStore, AsyncStorage, Axios, WebView, Socket.IO, Agora, MetaMask Connect. Android lấy token FCM qua Expo Notifications. |
| `hs-admin-portal` | Admin Portal · React 19, Vite 8, TypeScript | React Router, Redux Toolkit, Axios, Tailwind CSS, Radix/shadcn, Recharts, Tiptap, Keycloak JS, Firebase và Socket.IO. Quản trị tài khoản, KYC, tin, tranh chấp, tài liệu AI, Saga và blockchain. |
| `hs-gateway-server` | API Gateway · 8080 | Java 21, Spring Boot 4.1, Spring Cloud 2025.1, Gateway WebFlux, Spring Security OAuth2 Resource Server, JWT/JWKS, CORS, Redis rate limiter, Resilience4j circuit breaker và timeout theo tuyến. OpenFeign gọi Core lấy quyền. |
| `hs-discovery-server` | Service Discovery · 8761 | Spring Cloud Netflix Eureka Server, Actuator. Gateway, Core, Chat, News, Notification và AI đăng ký hoặc tra cứu tại đây. |
| `hs-core-api` | Core API · 8081 | Java 21, Spring Boot 4.1 MVC, Maven đa module. Xử lý nghiệp vụ thuê, điều phối hội viên và các trình phát outbox. Một tiến trình, một database ứng dụng. |
| `hs-payment-service` | Payment Service · 8086 | Java 21, Spring Boot 4.1 MVC, JPA, PostgreSQL, JDBC, Web3j. Xử lý kỹ thuật SePay và ETH hội viên. Chỉ Core gọi API nghiệp vụ này qua địa chỉ nội bộ cấu hình sẵn. |
| `hs-chat-service` | Chat Service · 8082 | Node.js 24, NestJS 12, MongoDB/Mongoose, Socket.IO, KafkaJS, S3. Tin nhắn, tệp, trạng thái đọc, tín hiệu cuộc gọi và cấp token Agora. |
| `hs-news-service` | News Service · 8083 | Node.js 24, NestJS 12, MongoDB/Mongoose, S3, KafkaJS. Soạn, xuất bản và phát sự kiện tin tức để Core xử lý thông báo. |
| `hs-notification-service` | Notification Service · 8085 | Node.js 24, NestJS 12, KafkaJS, MongoDB/Mongoose, Socket.IO, JOSE, Firebase Admin, Handlebars, Resend. Hộp thư, realtime, push, email, retry và ACK lưu thông báo hội viên. |
| `hs-ai-service` | AI Service · 8084 | Python 3.12, FastAPI, Uvicorn, HTTPX, SQLAlchemy async, asyncpg, Alembic, pgvector, PyMongo. RAG, công cụ nghiệp vụ, gợi ý giá, trợ lý xét hồ sơ và kiểm duyệt tin. |
| `hs-machine-learning` | ML Pipeline · offline | Python, pandas, NumPy, scikit-learn, joblib, Jupyter và Matplotlib. Chuẩn bị dữ liệu, huấn luyện, đánh giá và chuyển artifact giá thuê cho AI. |
| `hs-smart-contract-blockchain` | Smart Contracts · Sepolia | Solidity 0.8.30, Foundry, OpenZeppelin. Hai hợp đồng triển khai trên EVM. |
| `hs-infra` | Infrastructure & IAM | Docker Compose, mạng `hs-network`, PostgreSQL, pgvector, MongoDB, Redis, Kafka, Keycloak tùy biến, Gotenberg, công cụ và hướng dẫn Dokploy. |

### Các đường kết nối

| Từ | Đến | Giao thức và mục đích |
|---|---|---|
| Web, Mobile, Admin | Keycloak | OIDC Authorization Code + PKCE. Client lấy token và gửi Bearer JWT tới Gateway. Realm có hỗ trợ đăng nhập Google nếu cấu hình. |
| Gateway | Keycloak và Core | Xác minh JWT theo issuer và JWKS. Khi cần quyền, OpenFeign gọi `GET /internal/users/{userId}/permissions`. Gateway chuyển danh tính tin cậy xuống service. |
| Gateway | Core, Chat, News, AI, Notification | HTTP qua `lb://` và WebSocket qua `lb:ws://`. Các route chuyên biệt xử lý trước `/api/v1/**` của Core. `/u/**` cũng về Core. |
| Web và Mobile | Gateway → Chat | Socket.IO ở `/api/v1/chat/socket.io`. Chat xử lý signaling và token. Media thoại/video chạy giữa client và Agora RTC. |
| Web | Notification | Socket.IO qua tên miền riêng, đường dẫn `/socket.io`, namespace `/notifications`. Notification kiểm tra JWT bằng JOSE và JWKS. |
| Admin và Mobile | Gateway → Notification | `/api/v1/notifications/socket.io`, namespace `/notifications`. API REST thông báo của các client đi qua Gateway. |
| Core | Payment | HTTP JSON nội bộ, cấu hình qua `PAYMENT_SERVICE_URL`. Payment dùng DNS Docker, chỉ nhận yêu cầu nghiệp vụ từ Core tại `/internal/v1/*`. |
| Notification | Core qua địa chỉ do Eureka cung cấp | Tra email ở `/internal/users/emails`, lấy PDF ở `/internal/documents/**`, gửi ACK lưu thông báo ở `/internal/membership-notifications/stored`. |
| AI | Gateway → Core | Công cụ tìm tin, lịch hẹn, hợp đồng và yêu cầu thuê gọi API nghiệp vụ theo ngữ cảnh người dùng. |
| AI worker | Core nội bộ | Tìm Core qua Eureka, lấy hàng chờ và trả kết quả kiểm duyệt. Có đường xử lý địa chỉ theo mạng Docker. |
| Client | S3, nhà cung cấp và ví | Có thể dùng URL ký sẵn để tải tệp, trang thanh toán SePay, ví MetaMask, bản đồ và Agora. |

### Bên trong Core API

| Module Maven | Vai trò nổi bật |
|---|---|
| `hs-api-service` | Spring MVC controllers, bảo mật, điều phối, API nội bộ, bootstrap và tác vụ vận hành |
| `hs-user-service` | Hồ sơ, tài khoản, quyền, KYC/eKYC, Keycloak Admin Client, đồng bộ sự kiện người dùng |
| `hs-listing-service` | Tin đăng, công trình/phòng, tìm kiếm, vị trí, tiện ích, lịch xem, yêu cầu thuê, quyền đăng tin |
| `hs-contract-service` | Hợp đồng cọc và thuê, phụ lục, ký số, vòng đời thuê, quyết toán, tranh chấp, điều phối hóa đơn định kỳ, bằng chứng tài liệu |
| **`hs-billing-service`** | Khoản thu/hoàn giữa hai bên, chứng từ, phiếu thu, đơn hội viên, lưu báo giá ETH, Saga và outbox hội viên. Namespace Java còn là `com.hs.payment`. |
| `hs-storage-service` | AWS SDK v2, S3, tệp và URL ký sẵn |
| `hs-common-service` | Kiểu dữ liệu, ngoại lệ và thành phần dùng chung giữa module |

**Notification Outbox** là cơ chế lưu và phát sự kiện nằm trong các module của Core. Đặt biểu tượng outbox bên trong Core, không thêm module Maven thứ tám.

## 4. Billing, Payment và Saga hội viên

**Hai nghiệp vụ khác nhau**

| | Tiền thuê giữa hai bên | Gói hội viên và lượt đăng tin |
|---|---|---|
| Người trả và người nhận | Người thuê ↔ chủ nhà, tùy khoản phải thu hoặc hoàn | Chủ nhà → HomeSpace |
| Kênh | Tiền mặt hoặc chuyển khoản trực tiếp, có hỗ trợ VietQR | SePay hoặc ETH trên Sepolia |
| Core | Lập khoản, theo dõi hạn, bằng chứng, xác nhận, phiếu thu, tranh chấp và quyết toán | Giữ đơn, giá, quyền đăng tin, báo giá đã lưu, mã giao dịch, Saga, phiếu thu, outbox |
| Payment Service | Không tham gia | Ký form, xác thực IPN, xác thực ví, ký báo giá, xác minh giao dịch và trạng thái xử lý |
| Giới hạn | HomeSpace không giữ tiền thuê và không đối soát ngân hàng cho hai bên | Môi trường mẫu dùng SePay sandbox và Sepolia. |

Khoản thuê gồm giữ chỗ, cọc và tháng đầu, tiền thuê định kỳ, chi phí cuối kỳ, điều chỉnh cọc, hoàn khoản ban đầu, hoàn cọc và thu thêm khi quyết toán. Các loại nội bộ là `RESERVATION_DEPOSIT`, `INITIAL`, `MONTHLY_RENT`, `DEPOSIT_ADJUSTMENT`, `INITIAL_PAYMENT_REFUND`, `DEPOSIT_REFUND` và `OTHER_CHARGE`. Chứng từ tiền thuê và QR thuộc Core Billing.

### Cổng thanh toán hội viên

- **SePay.** Client tạo đơn qua Gateway và Core. Core gọi `POST /internal/v1/sepay/checkout` để Payment ký form HMAC-SHA256. Client gửi form tới SePay. IPN từ SePay đi vào Gateway → Core tại `POST /api/v1/membership/sepay/ipn`. Core nhờ Payment xác thực khóa qua `/internal/v1/sepay/authenticate` rồi kiểm tra nghiệp vụ. Trang quay về chỉ phục vụ giao diện.
- **ETH.** Core gọi Payment qua `/internal/v1/eth/challenge` và `/internal/v1/eth/quote`. Payment xác thực chữ ký ví, lấy tỷ giá ETH/VND từ CoinGecko và ký báo giá EIP-712. Core lưu báo giá. Người dùng ký giao dịch trong ví MetaMask, ví gửi giao dịch tới `EthPayment.pay` trên Sepolia. Client gửi hash về Core qua `POST /api/v1/membership/orders/{id}/eth/settle`. Payment dùng Web3j và JSON-RPC xác minh giao dịch, biên nhận và block qua `/internal/v1/eth/verify`. Có kiểm tra riêng `/internal/v1/eth/finalized-unpaid` cho nhánh chưa thanh toán đã đạt finality.
- **Hợp đồng thuê.** Core Contract gọi `ContractDocumentRegistry` trên Sepolia để đăng ký hoặc kiểm tra bằng chứng SHA-256, gồm liên kết phiên bản tài liệu. File lưu ngoài chuỗi. Việc ký số dùng VNPT SmartCA.

### Saga bắt đầu sau khi xác minh giao dịch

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

**Thông báo có thể bắt đầu ngay sau khi T3 commit.** Việc gửi sự kiện và nhận ACK độc lập với bước đồng bộ trạng thái tại Payment. Quyền đăng tin đã có hiệu lực trước khi người dùng nhận email.

| Cơ chế | Hành vi có thể trình bày trước hội đồng |
|---|---|
| Orchestration Saga | `MembershipSagaOrchestrator` trong Core gọi `POST /internal/v1/settlements`. Mỗi bên commit vào database của mình. Kafka mang thông báo, các lệnh Saga chính đi qua HTTP. |
| Transactional Outbox | Khi cấp quyền thành công, Core lưu thay đổi đơn, quyền, phiếu thu, trạng thái Saga và sự kiện trong cùng transaction. Publisher đọc `membership_notification_outbox` sau commit. Nếu Kafka lỗi, bản ghi còn để thử lại. |
| Idempotency | Core có khóa duy nhất `provider + transaction_no`. Payment dùng `INSERT ... ON CONFLICT DO NOTHING`, khóa hàng `FOR UPDATE` và so khớp mã Saga, đơn, nhà cung cấp, số tiền, mã giao dịch. Lệnh trùng cùng trạng thái được chấp nhận, xung đột trả HTTP 409. |
| Bù trừ | `RESERVED` chỉ giữ liên kết mã giao dịch. Khoản dư hoặc không thể cấp quyền đi vào nghĩa vụ hoàn. Admin thực hiện hoàn bên ngoài và nhập mã xác nhận. `REFUNDED` là trạng thái đã ghi nhận. |
| Lỗi tạm thời | Nếu mất phản hồi sau khi đã cấp lượt, Core thử lại bước đồng bộ còn thiếu. Scheduler quét mỗi 15 giây, tối đa 20 Saga đến hạn, backoff từ 30 giây đến 15 phút. Sau 8 lỗi liên tiếp ở một bước, Admin có thể thử lại thủ công. Không thu lại tiền chỉ vì timeout. |
| Phạm vi ACK | `sent_at` ghi nhận gửi Kafka. `notification_stored_at` là Core nhận ACK lưu thông báo. `readAt` là người nhận đã đọc. Email và push có kết quả giao riêng. |

## 5. Kafka, Outbox và Notification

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

Đường nét đứt biểu diễn các kênh Kafka. Mỗi hàng dưới đây tương ứng một topic.

| Topic | Producer → consumer | Mục đích |
|---|---|---|
| `keycloak-user-events` | Keycloak Event Listener SPI → Core User | Đồng bộ sự kiện tài khoản |
| `homespace.user.chat-profile.v1` | Core User → Chat | Sau commit, phát ID người dùng để Chat báo thay đổi hồ sơ qua socket |
| `homespace.news.events.v1` | News → Core | Core tiếp nhận tin đã xuất bản để xử lý thông báo diện rộng |
| `homespace.news.events.dlt.v1` | Core → DLT tin tức | Lưu sự kiện lỗi theo cơ chế của consumer tin tức |
| `homespace.notification.events.v1` | Core và Chat → Notification | Sự kiện phục vụ in-app, email, push. Chat có publisher riêng |
| `homespace.notification.events.dlt.v1` | Notification → DLT thông báo | Sự kiện không xử lý được sau chính sách thử lại |

Broker dùng Apache Kafka 4.3.1 ở chế độ KRaft, một node kiêm broker và controller, listener nội bộ `kafka:19092`. Job `kafka-topics` khởi tạo các topic. Đây là cấu hình một node với replication factor 1.

- Notification chống trùng theo `recipientId + sourceEventId` trong MongoDB. Luồng hội viên lưu việc cần ACK và thử lại khi Core tạm thời không phản hồi.
- Email dùng template Handlebars và Resend. Notification hỏi Core để lấy địa chỉ email và PDF theo người nhận. Tệp hợp đồng, phiếu thu do Core cung cấp. Notification lấy tệp qua HTTP khi cần gửi email.

## 6. AI, tri thức và dữ liệu giá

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

- **Nguồn tri thức.** Tài liệu seed Markdown và nội dung quản trị được xử lý theo phiên bản, tách đoạn và nhúng bằng Sentence Transformers + PyTorch CPU với `intfloat/multilingual-e5-small`. PostgreSQL lưu vector 384 chiều. Truy xuất kết hợp cosine và full-text search với GIN. OpenAI xử lý sinh câu trả lời và lập kế hoạch gọi công cụ. Embedding chạy cục bộ.
- **Mô hình sinh và đánh giá.** OpenAI Responses API tạo câu trả lời và lập kế hoạch gọi công cụ. Jev qua giao thức OpenCode System One hỗ trợ đánh giá hồ sơ thuê và kiểm duyệt tin theo cấu hình.
- **Hai đường dữ liệu.** Tool gọi các tuyến như `/api/v1/public/listings/ai`, `/api/v1/contracts/ai`, `/api/v1/appointments/ai` qua Gateway. Worker kiểm duyệt gọi Core trực tiếp qua `/internal/listings/ai-review-queue` và `/internal/listings/{id}/ai-review`. Không cho AI truy vấn trực tiếp DB của Core.
- **Tiến trình.** `hs-ai-migrate` chạy Alembic một lần trước khi API khởi động. FastAPI lifespan nạp model, đăng ký Eureka, chạy heartbeat, seed, ingestion và tác vụ kiểm duyệt theo cấu hình. API và ingestion dùng chung model.
- **ML ngoại tuyến.** Pipeline chuẩn bị dữ liệu, có bước tạo dữ liệu và hỗ trợ seed SQL, tra cứu địa lý bằng OpenStreetMap/Nominatim. `RandomForestRegressor` với 200 cây, đánh giá MAE và R², đóng gói bằng joblib. `publish_model.py` kiểm tra rồi sao chép `price_model.pkl` sang repo AI. AI nạp artifact khi chạy.

## 7. Tầng dữ liệu, tài liệu và tích hợp

### Quyền sở hữu dữ liệu

| Khối hạ tầng | Bên dùng | Dữ liệu hoặc nhiệm vụ |
|---|---|---|
| `postgres:16-alpine` · 5432 | Keycloak, Core, Payment | Một PostgreSQL instance, ba database ứng dụng tách biệt. Keycloak → `keycloak`. Core → `homespace_core`. Payment → `homespace_payment`. |
| `homespace_core` | Core | Dữ liệu thuê và hợp đồng, `membership_orders`, `membership_eth_quotes`, `membership_payment_sagas`, `membership_notification_outbox`, quyền đăng, phiếu thu và các bảng outbox khác |
| `homespace_payment` | Payment | `membership_eth_wallet_challenges` và `provider_membership_settlements`. Đối chiếu Saga bằng ID và dữ liệu nghiệp vụ, không JOIN hoặc FK qua hai database |
| `pgvector/pgvector:pg16` | AI | Container `postgres-ai` riêng, database `homespace_ai`, tri thức, phiên bản, đoạn văn, vector, công việc ingestion và trạng thái worker |
| `mongo:7` | Chat, News, Notification, AI | Hội thoại người dùng, tin bài, thông báo và lịch sử hội thoại AI theo collection/database của từng service. Phân biệt chat giữa người dùng với chat AI |
| `redis:7-alpine` | Gateway và Core Listing | Giới hạn tần suất bằng Redis reactive ở Gateway. Core dùng Redis cho lượt xem tin và ngân sách truy vấn nearby |
| AWS S3 | Core Storage, Chat, News | Ảnh, tệp đính kèm, bằng chứng, tài liệu, hợp đồng. Dùng URL ký sẵn tùy luồng. Client chỉ truy cập đối tượng được cấp quyền |
| `gotenberg/gotenberg:8` | Core Contract và Billing | LibreOffice chuyển DOCX thành PDF. Chromium chuyển HTML thành PDF phiếu thu. Gotenberg là dịch vụ chuyển đổi tài liệu |

**Khởi tạo dữ liệu.** PostgreSQL chạy `01-create-databases.sql` khi khởi tạo volume trống. Với hệ thống cũ, cần chuyển dữ liệu Payment trước khi đổi kết nối. Hibernate chỉ cập nhật cấu trúc bảng trong database đích.

### Tích hợp và thư viện

| Thành phần | Kết nối và công nghệ |
|---|---|
| Danh tính | Keycloak 26.5.2, OIDC/OAuth 2.0, SSO, JWT, PKCE, JWKS. Image tùy biến nạp realm, theme, SPI đăng nhập bằng số điện thoại và Event Listener SPI gửi Kafka. Core dùng Keycloak Admin Client. Google là IdP tùy cấu hình. |
| VNPT | eKYC hỗ trợ nhận dạng, xác minh danh tính, SDK trình duyệt và API qua Core. SmartCA phục vụ ký số từ xa. Mobile có luồng mở trình duyệt và quay về bằng deep link. |
| Tạo và ký tài liệu | Core dùng poi-tl/Apache POI cho DOCX, Thymeleaf cho mẫu phiếu thu, Gotenberg để chuyển PDF, PDFBox và Bouncy Castle cho xử lý chữ ký, Web3j cho bằng chứng. Mã nguồn còn dùng AES-GCM cho dữ liệu cần mã hóa. |
| Bản đồ | Vietmap GL JS hiển thị bản đồ trên Web. Core tích hợp Vietmap và TomTom POI. Có thể truy vấn dữ liệu đã lưu khi tắt đồng bộ nearby. Google Maps hỗ trợ nhúng bản đồ và mở chỉ đường. Script lấy địa giới từ `vietmap-company/vietnam_administrative_address`. |
| Thuê và hội viên | Core dùng VietQR Banks API và Quick Link tạo QR chuyển khoản. SePay là cổng mua gói. CoinGecko cung cấp tỷ giá, MetaMask ký giao dịch, Payment và Core kết nối RPC Sepolia theo cấu hình. Etherscan là trang tra cứu. |
| Smart Contracts | Solidity 0.8.30, EVM Cancun, Foundry Forge, forge-std 1.17.0, OpenZeppelin Contracts 5.7.0. `ContractDocumentRegistry` dùng Ownable2Step. `EthPayment` dùng Ownable2Step, EIP-712, ECDSA và ReentrancyGuard. |
| Realtime và thông báo | Socket.IO / Engine.IO, WebSocket, Agora RTC cho thoại/video, Firebase Cloud Messaging cho push, Resend cho email. Web và Admin dùng service worker. Mobile triển khai lấy token FCM gốc trên Android, không suy diễn hỗ trợ gửi APNs iOS. |
| Hiển thị và tiện ích | React-PDF/PDF.js, docx-preview, Office Open, trình xem PDF native và WebView. Một số thành phần dùng CDN unpkg, font, liên kết bản đồ, ảnh ngoài và kiểm tra kết nối qua gstatic/Cloudflare. Đây là tài nguyên phụ của ứng dụng. |

## 8. Triển khai và vận hành

- **Đóng gói.** Java dùng JDK/JRE Eclipse Temurin 21 và Maven Wrapper. Core bật virtual threads. Các backend NestJS dùng Node.js 24, Express, TypeScript và npm. AI dùng Python 3.12, uv, Docker multi-stage và cache model. Dữ liệu PostgreSQL Core/Payment, PostgreSQL AI, MongoDB, Kafka và Redis có volume.
- **Phát hành.** GitHub Actions và Docker Buildx đưa image các backend và Keycloak tùy biến lên Docker Hub. Dokploy lấy image theo cấu hình Compose. Việc tự động triển khai phụ thuộc webhook của môi trường.
- **Mạng.** Theo hướng dẫn triển khai, AWS EC2 chạy Dokploy, Traefik nhận HTTPS/WSS, quản lý domain và chuyển tiếp vào container. Docker Compose production khai báo `hs-network` kiểu overlay, attachable. Các ứng dụng dùng mạng chung. Không thêm cổng Payment public. Các client Web/Admin có hướng dẫn triển khai trên Vercel.
- **Mobile.** Expo Dev Client, Metro, Android SDK/ADB, Gradle và APK ký cục bộ. scrcpy hỗ trợ chiếu màn hình thiết bị trong lúc phát triển.
- **Quan sát.** Spring Boot Actuator, Micrometer, health endpoint của từng ứng dụng, NestJS Terminus, logging và theo dõi tài nguyên Dokploy. Core có tác vụ kiểm tra Gateway và đọc thông tin đăng ký Eureka.
- **Công cụ quản trị.** Trên production, `compose.production.yml` chạy pgAdmin 4 và tạm tắt RedisInsight cùng Kafka UI để tiết kiệm RAM. Trên máy phát triển, `docker-compose.yml` vẫn có cả ba công cụ. Job khởi tạo topic và migration AI chạy một lần khi triển khai.
- **Kiểm thử và công cụ.** Maven, JUnit/Mockito và kiểm thử PostgreSQL theo cấu hình, Playwright cho workflow E2E, Jest/Supertest cho NestJS, Node test runner, pytest/pytest-asyncio, Foundry, Postman, PowerShell, ESLint/Oxlint và Prettier. Đây là công cụ phát triển, không phải dịch vụ trên đường giao dịch.
