# HomeSpace · Technology inventory / Danh mục công nghệ

[Architecture](ARCHITECTURE.md) · [Kiến trúc](ARCHITECTURE.vi.md)

This snapshot covers 14 public repositories on 15 December 2026. Each link points to the revision reviewed. Versions come from the manifests, including development and test tools. Lockfiles, parent POMs and BOMs can further constrain versions.

Bản tổng hợp ngày 15/12/2026 liên kết đến đúng phiên bản mã nguồn của 14 repo. Danh mục gồm thư viện khai báo trực tiếp, công cụ build và kiểm thử. Cấu hình triển khai quyết định thành phần nào chạy trên máy chủ.

## Source revisions / Mốc mã nguồn

| Repository | Commit | Source files / Mã nguồn |
|---|---|---|
| `hs-admin-portal` | `b55eb80` | [PersonalNotificationProvider.tsx](https://github.com/homespace-platform/hs-admin-portal/blob/b55eb80a86aa625d9dfd4e3536df389026a59d6e/src/features/notifications/PersonalNotificationProvider.tsx) · [auth-init.ts](https://github.com/homespace-platform/hs-admin-portal/blob/b55eb80a86aa625d9dfd4e3536df389026a59d6e/src/lib/auth-init.ts) · [vercel.json](https://github.com/homespace-platform/hs-admin-portal/blob/b55eb80a86aa625d9dfd4e3536df389026a59d6e/vercel.json) |
| `hs-ai-service` | `1aa56b8` | [main.py](https://github.com/homespace-platform/hs-ai-service/blob/1aa56b8d7ded9dfc862bb3539e40c0c43d2c827b/src/homespace_ai/main.py) · [chunk_repo.py](https://github.com/homespace-platform/hs-ai-service/blob/1aa56b8d7ded9dfc862bb3539e40c0c43d2c827b/src/homespace_ai/repositories/chunk_repo.py) · [listing_moderation_worker.py](https://github.com/homespace-platform/hs-ai-service/blob/1aa56b8d7ded9dfc862bb3539e40c0c43d2c827b/src/homespace_ai/application/listing_moderation_worker.py) · [generative.py](https://github.com/homespace-platform/hs-ai-service/blob/1aa56b8d7ded9dfc862bb3539e40c0c43d2c827b/src/homespace_ai/clients/generative.py) · [jev.py](https://github.com/homespace-platform/hs-ai-service/blob/1aa56b8d7ded9dfc862bb3539e40c0c43d2c827b/src/homespace_ai/clients/jev.py) · [compose.production.yml](https://github.com/homespace-platform/hs-ai-service/blob/1aa56b8d7ded9dfc862bb3539e40c0c43d2c827b/compose.production.yml) |
| `hs-chat-service` | `70cfaba` | [chat.gateway.ts](https://github.com/homespace-platform/hs-chat-service/blob/70cfaba679366aed8668d030c3573bb04cdc897f/src/modules/chat/presentation/chat.gateway.ts) · [chat-profile-consumer.ts](https://github.com/homespace-platform/hs-chat-service/blob/70cfaba679366aed8668d030c3573bb04cdc897f/src/modules/chat/application/chat-profile-consumer.ts) · [chat-notification-publisher.ts](https://github.com/homespace-platform/hs-chat-service/blob/70cfaba679366aed8668d030c3573bb04cdc897f/src/modules/chat/application/chat-notification-publisher.ts) · [chat-media.service.ts](https://github.com/homespace-platform/hs-chat-service/blob/70cfaba679366aed8668d030c3573bb04cdc897f/src/modules/chat/application/chat-media.service.ts) |
| `hs-core-api` | `6e0941e` | [pom.xml](https://github.com/homespace-platform/hs-core-api/blob/6e0941e6a76f67fc9ff8f59549c5b300a304b6fa/pom.xml) · [PaymentProviderClient.java](https://github.com/homespace-platform/hs-core-api/blob/6e0941e6a76f67fc9ff8f59549c5b300a304b6fa/hs-billing-service/src/main/java/com/hs/payment/service/PaymentProviderClient.java) · [MembershipSagaOrchestrator.java](https://github.com/homespace-platform/hs-core-api/blob/6e0941e6a76f67fc9ff8f59549c5b300a304b6fa/hs-billing-service/src/main/java/com/hs/payment/membership/MembershipSagaOrchestrator.java) · [MembershipSagaRepository.java](https://github.com/homespace-platform/hs-core-api/blob/6e0941e6a76f67fc9ff8f59549c5b300a304b6fa/hs-billing-service/src/main/java/com/hs/payment/membership/MembershipSagaRepository.java) · [MembershipPaymentApplier.java](https://github.com/homespace-platform/hs-core-api/blob/6e0941e6a76f67fc9ff8f59549c5b300a304b6fa/hs-billing-service/src/main/java/com/hs/payment/membership/MembershipPaymentApplier.java) · [MembershipNotificationPublisher.java](https://github.com/homespace-platform/hs-core-api/blob/6e0941e6a76f67fc9ff8f59549c5b300a304b6fa/hs-billing-service/src/main/java/com/hs/payment/membership/notification/MembershipNotificationPublisher.java) |
| `hs-discovery-server` | `c8f272b` | [pom.xml](https://github.com/homespace-platform/hs-discovery-server/blob/c8f272b835d0260c7b31dfae7e3029bbfe8f81f5/pom.xml) · [application.properties](https://github.com/homespace-platform/hs-discovery-server/blob/c8f272b835d0260c7b31dfae7e3029bbfe8f81f5/src/main/resources/application.properties) |
| `hs-gateway-server` | `4491499` | [HsGatewayServerApplication.java](https://github.com/homespace-platform/hs-gateway-server/blob/449149949475468b4364c1c931d5330180fc6d78/src/main/java/com/hs/gateway/HsGatewayServerApplication.java) · [UserInternalClient.java](https://github.com/homespace-platform/hs-gateway-server/blob/449149949475468b4364c1c931d5330180fc6d78/src/main/java/com/hs/gateway/client/UserInternalClient.java) · [RateLimiterConfig.java](https://github.com/homespace-platform/hs-gateway-server/blob/449149949475468b4364c1c931d5330180fc6d78/src/main/java/com/hs/gateway/config/RateLimiterConfig.java) |
| `hs-infra` | `86b796c` | [compose.production.yml](https://github.com/homespace-platform/hs-infra/blob/86b796c4798c6ca06b53291d39161ca4e0a1cbd2/compose.production.yml) · [01-create-databases.sql](https://github.com/homespace-platform/hs-infra/blob/86b796c4798c6ca06b53291d39161ca4e0a1cbd2/postgres/init/01-create-databases.sql) · [Dockerfile.keycloak](https://github.com/homespace-platform/hs-infra/blob/86b796c4798c6ca06b53291d39161ca4e0a1cbd2/Dockerfile.keycloak) · [dokploy.md](https://github.com/homespace-platform/hs-infra/blob/86b796c4798c6ca06b53291d39161ca4e0a1cbd2/deploy/dokploy.md) |
| `hs-machine-learning` | `f6be5c5` | [train.py](https://github.com/homespace-platform/hs-machine-learning/blob/f6be5c53f8d3d47fb96b845efc6d85f9f01f4532/price/2_model/train.py) · [publish_model.py](https://github.com/homespace-platform/hs-machine-learning/blob/f6be5c53f8d3d47fb96b845efc6d85f9f01f4532/price/2_model/publish_model.py) · [evaluate.ipynb](https://github.com/homespace-platform/hs-machine-learning/blob/f6be5c53f8d3d47fb96b845efc6d85f9f01f4532/price/3_evaluation/evaluate.ipynb) |
| `hs-mobile-app` | `53c1841` | [AuthProvider.tsx](https://github.com/homespace-platform/hs-mobile-app/blob/53c1841f9ce846558770fbe274fe75a1108a38c9/src/features/auth/AuthProvider.tsx) · [connections.ts](https://github.com/homespace-platform/hs-mobile-app/blob/53c1841f9ce846558770fbe274fe75a1108a38c9/src/lib/realtime/connections.ts) · [metamask-wallet.native.ts](https://github.com/homespace-platform/hs-mobile-app/blob/53c1841f9ce846558770fbe274fe75a1108a38c9/src/lib/metamask-wallet.native.ts) · [huong-dan-build-mobile.md](https://github.com/homespace-platform/hs-mobile-app/blob/53c1841f9ce846558770fbe274fe75a1108a38c9/docs/huong-dan-build-mobile.md) |
| `hs-news-service` | `eb23cb8` | [news-publication.publisher.ts](https://github.com/homespace-platform/hs-news-service/blob/eb23cb86fefbbb0ba3abcfc615aab6e76afa2bd2/src/modules/news/news-publication.publisher.ts) · [media.service.ts](https://github.com/homespace-platform/hs-news-service/blob/eb23cb86fefbbb0ba3abcfc615aab6e76afa2bd2/src/modules/media/media.service.ts) |
| `hs-notification-service` | `a80487c` | [notification-events.consumer.ts](https://github.com/homespace-platform/hs-notification-service/blob/a80487c0c0eb75d6af8e5bf55f43bfc8e204936a/src/modules/notification-events/notification-events.consumer.ts) · [membership-receipt.worker.ts](https://github.com/homespace-platform/hs-notification-service/blob/a80487c0c0eb75d6af8e5bf55f43bfc8e204936a/src/modules/notification-delivery/membership-receipt.worker.ts) · [core-document.client.ts](https://github.com/homespace-platform/hs-notification-service/blob/a80487c0c0eb75d6af8e5bf55f43bfc8e204936a/src/modules/notification-delivery/core-document.client.ts) · [firebase-push.provider.ts](https://github.com/homespace-platform/hs-notification-service/blob/a80487c0c0eb75d6af8e5bf55f43bfc8e204936a/src/modules/notification-delivery/firebase-push.provider.ts) |
| `hs-payment-service` | `5ff230f` | [SettlementController.java](https://github.com/homespace-platform/hs-payment-service/blob/5ff230fecb93647789fff2029e2d389445ca5d00/src/main/java/com/hs/payment/settlement/SettlementController.java) · [SepayProvider.java](https://github.com/homespace-platform/hs-payment-service/blob/5ff230fecb93647789fff2029e2d389445ca5d00/src/main/java/com/hs/payment/membership/SepayProvider.java) · [EthPaymentChainClient.java](https://github.com/homespace-platform/hs-payment-service/blob/5ff230fecb93647789fff2029e2d389445ca5d00/src/main/java/com/hs/payment/service/EthPaymentChainClient.java) · [EthVndPriceService.java](https://github.com/homespace-platform/hs-payment-service/blob/5ff230fecb93647789fff2029e2d389445ca5d00/src/main/java/com/hs/payment/service/EthVndPriceService.java) · [compose.production.yml](https://github.com/homespace-platform/hs-payment-service/blob/5ff230fecb93647789fff2029e2d389445ca5d00/compose.production.yml) |
| `hs-smart-contract-blockchain` | `05fd308` | [foundry.toml](https://github.com/homespace-platform/hs-smart-contract-blockchain/blob/05fd308af16ac6a0ff32cca702d73721adb85750/foundry.toml) · [ContractDocumentRegistry.sol](https://github.com/homespace-platform/hs-smart-contract-blockchain/blob/05fd308af16ac6a0ff32cca702d73721adb85750/src/ContractDocumentRegistry.sol) · [EthPayment.sol](https://github.com/homespace-platform/hs-smart-contract-blockchain/blob/05fd308af16ac6a0ff32cca702d73721adb85750/src/EthPayment.sol) |
| `hs-web-app` | `265d870` | [NotificationTransport.tsx](https://github.com/homespace-platform/hs-web-app/blob/265d8709502054737fecd9b6c796b29eee8bb4e5/components/notification/NotificationTransport.tsx) · [ChatDemoProvider.tsx](https://github.com/homespace-platform/hs-web-app/blob/265d8709502054737fecd9b6c796b29eee8bb4e5/components/chat/ChatDemoProvider.tsx) · [CallRoom.tsx](https://github.com/homespace-platform/hs-web-app/blob/265d8709502054737fecd9b6c796b29eee8bb4e5/components/chat/CallRoom.tsx) · [sync-address-data.mjs](https://github.com/homespace-platform/hs-web-app/blob/265d8709502054737fecd9b6c796b29eee8bb4e5/scripts/sync-address-data.mjs) |

Core API · [UserSyncConsumer.java](https://github.com/homespace-platform/hs-core-api/blob/6e0941e6a76f67fc9ff8f59549c5b300a304b6fa/hs-user-service/src/main/java/com/hs/user/event/consumer/UserSyncConsumer.java) · [NewsBroadcastConsumer.java](https://github.com/homespace-platform/hs-core-api/blob/6e0941e6a76f67fc9ff8f59549c5b300a304b6fa/hs-user-service/src/main/java/com/hs/user/notification/NewsBroadcastConsumer.java) · [DocumentConversionService.java](https://github.com/homespace-platform/hs-core-api/blob/6e0941e6a76f67fc9ff8f59549c5b300a304b6fa/hs-contract-service/src/main/java/com/hs/contract/service/converter/DocumentConversionService.java) · [PaymentReceiptPdfRenderer.java](https://github.com/homespace-platform/hs-core-api/blob/6e0941e6a76f67fc9ff8f59549c5b300a304b6fa/hs-billing-service/src/main/java/com/hs/payment/receipt/PaymentReceiptPdfRenderer.java) · [BlockchainProofScheduler.java](https://github.com/homespace-platform/hs-core-api/blob/6e0941e6a76f67fc9ff8f59549c5b300a304b6fa/hs-contract-service/src/main/java/com/hs/contract/blockchain/worker/BlockchainProofScheduler.java) · [SmartCaClient.java](https://github.com/homespace-platform/hs-core-api/blob/6e0941e6a76f67fc9ff8f59549c5b300a304b6fa/hs-contract-service/src/main/java/com/hs/contract/client/SmartCaClient.java).

## Direct dependencies / Thư viện khai báo trực tiếp

#### [hs-admin-portal/package.json](https://github.com/homespace-platform/hs-admin-portal/blob/b55eb80a86aa625d9dfd4e3536df389026a59d6e/package.json)

- **dependencies** — `@fontsource-variable/geist@^5.2.9`, `@reduxjs/toolkit@^2.12.0`, `@tailwindcss/vite@^4.3.2`, `@tiptap/extension-table@^3.31.4`, `@tiptap/markdown@^3.31.4`, `@tiptap/pm@^3.31.4`, `@tiptap/react@^3.31.4`, `@tiptap/starter-kit@^3.31.4`, `axios@^1.19.0`, `class-variance-authority@^0.7.1`
- **dependencies (cont.)** — `clsx@^2.1.1`, `date-fns@^4.4.0`, `firebase@^13.4.0`, `keycloak-js@^26.2.4`, `lucide-react@^1.23.0`, `radix-ui@^1.6.1`, `react@^19.2.7`, `react-dom@^19.2.7`, `react-easy-crop@^6.2.3`, `react-redux@^9.3.0`
- **dependencies (cont.)** — `react-router-dom@^7.18.1`, `recharts@^3.11.2`, `shadcn@^4.12.0`, `socket.io-client@^4.8.4`, `sonner@^2.0.8`, `tailwind-merge@^3.6.0`, `tailwindcss@^4.3.2`, `tw-animate-css@^1.4.0`
- **devDependencies** — `@eslint/js@^10.0.1`, `@types/node@^24.13.2`, `@types/react@^19.2.17`, `@types/react-dom@^19.2.3`, `@vitejs/plugin-react@^6.0.3`, `eslint@^10.6.0`, `eslint-plugin-react-hooks@^7.1.1`, `eslint-plugin-react-refresh@^0.5.3`, `globals@^17.7.0`, `jsdom@^29.1.1`
- **devDependencies (cont.)** — `typescript@~6.0.2`, `typescript-eslint@^8.62.0`, `vite@^8.1.1`

#### [hs-ai-service/pyproject.toml](https://github.com/homespace-platform/hs-ai-service/blob/1aa56b8d7ded9dfc862bb3539e40c0c43d2c827b/pyproject.toml)

- **Python >=3.12,<3.13** — `alembic>=1.14.1`, `asyncpg>=0.30.0`, `fastapi[standard-no-fastapi-cloud-cli]>=0.141.1`, `httpx>=0.28.1`, `pgvector>=0.3.6`, `pydantic-settings>=2.15.0`, `pymongo>=4.11,<5`, `python-multipart>=0.0.20`, `pyyaml>=6.0.2`, `scikit-learn==1.9.1`, `sentence-transformers>=3.4.1`, `sqlalchemy[asyncio]>=2.0.38`, `structlog>=26.1.0`, `tenacity>=9.1.4`, `torch>=2.6.0`
- **dev** — `pytest>=9.1.1`, `pytest-asyncio>=1.4.0`
- **Build** — `setuptools>=75`

#### [hs-chat-service/package.json](https://github.com/homespace-platform/hs-chat-service/blob/70cfaba679366aed8668d030c3573bb04cdc897f/package.json)

- **dependencies** — `@aws-sdk/client-s3@^3.1169.0`, `@aws-sdk/s3-request-presigner@^3.1169.0`, `@nestjs/common@^12.0.1`, `@nestjs/config@^12.0.0`, `@nestjs/core@^12.0.1`, `@nestjs/mongoose@^12.0.0`, `@nestjs/platform-express@^12.0.1`, `@nestjs/platform-socket.io@^12.0.1`, `@nestjs/terminus@12.2.0`, `@nestjs/websockets@^12.0.1`
- **dependencies (cont.)** — `agora-token@^2.0.6`, `class-transformer@^0.5.1`, `class-validator@^0.15.1`, `helmet@^8.3.0`, `kafkajs@^2.2.4`, `mongoose@^9.9.4`, `reflect-metadata@^0.2.2`, `rxjs@^7.8.1`
- **devDependencies** — `@nestjs/cli@^12.0.0`, `@nestjs/mau@^0.2.6`, `@nestjs/schematics@^12.0.0`, `@nestjs/testing@^12.0.1`, `@types/express@^5.0.0`, `@types/jest@^30.0.0`, `@types/node@^24.0.0`, `@types/supertest@^7.0.0`, `jest@^30.0.0`, `oxlint@^1.58.0`
- **devDependencies (cont.)** — `prettier@^3.4.2`, `source-map-support@^0.5.21`, `supertest@^7.0.0`, `ts-jest@^29.2.5`, `ts-loader@^9.5.2`, `ts-node@^10.9.2`, `tsconfig-paths@^4.2.0`, `typescript@^6.0.2`

#### [hs-core-api/hs-api-service/pom.xml](https://github.com/homespace-platform/hs-core-api/blob/6e0941e6a76f67fc9ff8f59549c5b300a304b6fa/hs-api-service/pom.xml)

- **Parent / BOM** — `hs-core-api:0.0.1-SNAPSHOT`
- **Dependency** — `com.hs:hs-common-service:${project.version}`, `com.hs:hs-user-service:${project.version}`, `com.hs:hs-storage-service:${project.version}`, `com.hs:hs-listing-service:${project.version}`, `com.hs:hs-billing-service:${project.version}`, `com.hs:hs-contract-service:${project.version}`, `com.deepoove:poi-tl:1.12.2`, `org.springframework.boot:spring-boot-starter-webmvc`, `org.springframework.boot:spring-boot-starter-security`, `org.springframework.boot:spring-boot-starter-oauth2-resource-server`, `org.springframework.boot:spring-boot-starter-actuator`, `org.springframework.boot:spring-boot-devtools`, `org.springframework.cloud:spring-cloud-starter-netflix-eureka-client`, `org.projectlombok:lombok`
- **Test** — `org.springframework.boot:spring-boot-starter-test`, `org.springframework.boot:spring-boot-starter-data-jpa-test`
- **Build / annotation processors** — `maven-compiler-plugin`, `spring-boot-maven-plugin`, `lombok:${lombok.version}`

#### [hs-core-api/hs-billing-service/pom.xml](https://github.com/homespace-platform/hs-core-api/blob/6e0941e6a76f67fc9ff8f59549c5b300a304b6fa/hs-billing-service/pom.xml)

- **Parent / BOM** — `hs-core-api:0.0.1-SNAPSHOT`
- **Dependency** — `com.hs:hs-common-service:${project.version}`, `com.hs:hs-user-service:${project.version}`, `com.hs:hs-storage-service:${project.version}`, `com.hs:hs-listing-service:${project.version}`, `org.springframework.boot:spring-boot-starter-data-jpa`, `org.springframework.boot:spring-boot-starter-validation`, `com.fasterxml.jackson.core:jackson-databind`, `tools.jackson.core:jackson-databind`, `org.springframework.boot:spring-boot-starter-thymeleaf`, `org.projectlombok:lombok`
- **Test** — `org.springframework.boot:spring-boot-starter-test`, `org.springframework.boot:spring-boot-starter-data-jpa-test`
- **Build / annotation processors** — `maven-compiler-plugin`, `lombok:${lombok.version}`

#### [hs-core-api/hs-common-service/pom.xml](https://github.com/homespace-platform/hs-core-api/blob/6e0941e6a76f67fc9ff8f59549c5b300a304b6fa/hs-common-service/pom.xml)

- **Parent / BOM** — `hs-core-api:0.0.1-SNAPSHOT`
- **Dependency** — `com.fasterxml.jackson.core:jackson-databind`, `org.springframework.boot:spring-boot-starter-data-jpa`, `org.springframework:spring-web`, `org.springframework.security:spring-security-core`, `com.fasterxml.jackson.core:jackson-annotations`, `org.projectlombok:lombok`
- **Test** — `org.springframework.boot:spring-boot-starter-test`
- **Build / annotation processors** — `maven-compiler-plugin`, `lombok:${lombok.version}`

#### [hs-core-api/hs-contract-service/pom.xml](https://github.com/homespace-platform/hs-core-api/blob/6e0941e6a76f67fc9ff8f59549c5b300a304b6fa/hs-contract-service/pom.xml)

- **Parent / BOM** — `hs-core-api:0.0.1-SNAPSHOT`
- **Dependency** — `com.hs:hs-common-service:${project.version}`, `com.hs:hs-user-service:${project.version}`, `com.hs:hs-storage-service:${project.version}`, `com.hs:hs-listing-service:${project.version}`, `com.hs:hs-billing-service:${project.version}`, `org.springframework.boot:spring-boot-starter-data-jpa`, `org.springframework.boot:spring-boot-starter-validation`, `com.deepoove:poi-tl:1.12.2`, `tools.jackson.core:jackson-databind`, `org.projectlombok:lombok`, `org.web3j:core:4.14.0`, `org.apache.pdfbox:pdfbox:3.0.3`, `org.bouncycastle:bcpkix-jdk18on:1.80`, `org.bouncycastle:bcprov-jdk18on:1.80`
- **Test** — `org.springframework.boot:spring-boot-starter-data-jpa-test`, `org.springframework.boot:spring-boot-starter-test`
- **Build / annotation processors** — `maven-compiler-plugin`, `lombok:${lombok.version}`

#### [hs-core-api/hs-listing-service/pom.xml](https://github.com/homespace-platform/hs-core-api/blob/6e0941e6a76f67fc9ff8f59549c5b300a304b6fa/hs-listing-service/pom.xml)

- **Parent / BOM** — `hs-core-api:0.0.1-SNAPSHOT`
- **Dependency** — `io.micrometer:micrometer-core`, `com.hs:hs-common-service:${project.version}`, `com.hs:hs-user-service:${project.version}`, `com.hs:hs-storage-service:${project.version}`, `org.springframework.boot:spring-boot-starter-data-jpa`, `org.springframework.boot:spring-boot-starter-validation`, `org.springframework.security:spring-security-core`, `org.springframework.boot:spring-boot-starter-data-redis`, `tools.jackson.core:jackson-databind`, `org.projectlombok:lombok`
- **Test** — `org.springframework.boot:spring-boot-starter-test`, `org.postgresql:postgresql`, `org.springframework.boot:spring-boot-starter-data-jpa-test`
- **Build / annotation processors** — `maven-compiler-plugin`, `lombok:${lombok.version}`

#### [hs-core-api/hs-storage-service/pom.xml](https://github.com/homespace-platform/hs-core-api/blob/6e0941e6a76f67fc9ff8f59549c5b300a304b6fa/hs-storage-service/pom.xml)

- **Parent / BOM** — `hs-core-api:0.0.1-SNAPSHOT`
- **Dependency** — `com.hs:hs-common-service:${project.version}`, `org.springframework.boot:spring-boot-starter-data-jpa`, `org.springframework.boot:spring-boot-starter-validation`, `org.springframework.security:spring-security-core`, `software.amazon.awssdk:s3:2.53.3`, `software.amazon.awssdk:auth:2.53.3`, `software.amazon.awssdk:regions:2.53.3`, `org.postgresql:postgresql`, `org.projectlombok:lombok`
- **Test** — `org.springframework.boot:spring-boot-starter-test`
- **Build / annotation processors** — `maven-compiler-plugin`, `lombok:${lombok.version}`

#### [hs-core-api/hs-user-service/pom.xml](https://github.com/homespace-platform/hs-core-api/blob/6e0941e6a76f67fc9ff8f59549c5b300a304b6fa/hs-user-service/pom.xml)

- **Parent / BOM** — `hs-core-api:0.0.1-SNAPSHOT`
- **Dependency** — `com.hs:hs-common-service:${project.version}`, `org.springframework.boot:spring-boot-starter-data-jpa`, `org.springframework.boot:spring-boot-starter-validation`, `org.springframework.boot:spring-boot-starter-kafka`, `org.springframework.security:spring-security-core`, `org.keycloak:keycloak-admin-client:26.0.10`, `org.postgresql:postgresql`, `org.mapstruct:mapstruct:1.6.3`, `org.springframework.boot:spring-boot-starter-json`, `org.projectlombok:lombok`
- **Test** — `org.springframework.boot:spring-boot-starter-test`, `org.springframework.boot:spring-boot-starter-data-jpa-test`
- **Build / annotation processors** — `maven-compiler-plugin`, `lombok:${lombok.version}`, `lombok-mapstruct-binding:0.2.0`, `mapstruct-processor:1.6.3`

#### [hs-core-api/pom.xml](https://github.com/homespace-platform/hs-core-api/blob/6e0941e6a76f67fc9ff8f59549c5b300a304b6fa/pom.xml)

- **Parent / BOM** — `spring-boot-starter-parent:4.1.0`, `spring-cloud-dependencies:2025.1.2`
- **Build / annotation processors** — `spring-boot-maven-plugin`

#### [hs-core-api/scripts/workflow-e2e/package.json](https://github.com/homespace-platform/hs-core-api/blob/6e0941e6a76f67fc9ff8f59549c5b300a304b6fa/scripts/workflow-e2e/package.json)

- **devDependencies** — `@playwright/test@1.64.1`, `vite@8.3.5`

#### [hs-discovery-server/pom.xml](https://github.com/homespace-platform/hs-discovery-server/blob/c8f272b835d0260c7b31dfae7e3029bbfe8f81f5/pom.xml)

- **Parent / BOM** — `spring-boot-starter-parent:4.1.0`, `spring-cloud-dependencies:2025.1.2`
- **Dependency** — `org.springframework.boot:spring-boot-starter-actuator`, `org.springframework.cloud:spring-cloud-starter-netflix-eureka-server`, `org.springframework.boot:spring-boot-devtools`
- **Test** — `org.springframework.boot:spring-boot-starter-actuator-test`
- **Build / annotation processors** — `spring-boot-maven-plugin`

#### [hs-gateway-server/pom.xml](https://github.com/homespace-platform/hs-gateway-server/blob/449149949475468b4364c1c931d5330180fc6d78/pom.xml)

- **Parent / BOM** — `spring-boot-starter-parent:4.1.0`, `spring-cloud-dependencies:2025.1.2`
- **Dependency** — `org.springframework.boot:spring-boot-starter-actuator`, `org.springframework.boot:spring-boot-starter-security-oauth2-resource-server`, `org.springframework.cloud:spring-cloud-starter-netflix-eureka-client`, `org.springframework.cloud:spring-cloud-starter-gateway-server-webflux`, `org.springframework.cloud:spring-cloud-starter-circuitbreaker-reactor-resilience4j`, `org.springframework.cloud:spring-cloud-starter-openfeign`, `org.springframework.boot:spring-boot-starter-data-redis-reactive`, `org.springframework.boot:spring-boot-devtools`, `org.projectlombok:lombok`
- **Test** — `org.springframework.boot:spring-boot-starter-actuator-test`, `org.springframework.boot:spring-boot-starter-security-oauth2-resource-server-test`
- **Build / annotation processors** — `spring-boot-maven-plugin`

#### [hs-infra/keycloak/keycloak-event-publisher/pom.xml](https://github.com/homespace-platform/hs-infra/blob/86b796c4798c6ca06b53291d39161ca4e0a1cbd2/keycloak/keycloak-event-publisher/pom.xml)

- **Dependency** — `org.keycloak:keycloak-server-spi:26.5.2`, `org.keycloak:keycloak-server-spi-private:26.5.2`, `org.keycloak:keycloak-core:26.5.2`, `org.apache.kafka:kafka-clients:4.1.1`, `com.fasterxml.jackson.core:jackson-databind:2.20.1`
- **Build / annotation processors** — `maven-compiler-plugin:3.13.0`, `maven-shade-plugin:3.6.1`, `maven-antrun-plugin:3.2.0`

#### [hs-infra/keycloak/keycloak-phone-login/pom.xml](https://github.com/homespace-platform/hs-infra/blob/86b796c4798c6ca06b53291d39161ca4e0a1cbd2/keycloak/keycloak-phone-login/pom.xml)

- **Dependency** — `org.keycloak:keycloak-server-spi:26.5.2`, `org.keycloak:keycloak-server-spi-private:26.5.2`, `org.keycloak:keycloak-services:26.5.2`
- **Build / annotation processors** — `maven-compiler-plugin:3.13.0`, `maven-antrun-plugin:3.2.0`

#### [hs-machine-learning/pyproject.toml](https://github.com/homespace-platform/hs-machine-learning/blob/f6be5c53f8d3d47fb96b845efc6d85f9f01f4532/pyproject.toml)

- **Python >=3.12** — `joblib>=1.6.0`, `matplotlib>=3.11.2`, `pandas>=3.1.1`, `requests>=2.34.2`, `scikit-learn>=1.9.1`
- **dev** — `ipykernel>=7.4.0`, `jupyterlab>=4.6.6`, `pytest>=9.2.0`

#### [hs-mobile-app/package.json](https://github.com/homespace-platform/hs-mobile-app/blob/53c1841f9ce846558770fbe274fe75a1108a38c9/package.json)

- **dependencies** — `@expo/vector-icons@^15.1.1`, `@metamask/connect-evm@2.1.1`, `@office-open/doc@0.15.3`, `@office-open/docx@0.15.3`, `@react-native-async-storage/async-storage@2.2.0`, `@react-native-community/datetimepicker@8.4.4`, `axios@^1.19.0`, `babel-preset-expo@~54.0.10`, `buffer@6.0.3`, `date-fns@^4.4.0`
- **dependencies (cont.)** — `docx-preview@0.4.1`, `expo@~54.0.37`, `expo-application@~7.0.8`, `expo-asset@~12.0.13`, `expo-auth-session@~7.0.11`, `expo-camera@~17.0.10`, `expo-clipboard@~8.0.8`, `expo-constants@~18.0.14`, `expo-crypto@~15.0.9`, `expo-dev-client@~6.0.21`
- **dependencies (cont.)** — `expo-device@~8.0.10`, `expo-document-picker@~14.0.8`, `expo-file-system@~19.0.24`, `expo-font@~14.0.12`, `expo-image-picker@~17.0.11`, `expo-keep-awake@~15.0.8`, `expo-notifications@~0.32.17`, `expo-secure-store@~15.0.8`, `expo-sharing@~14.0.8`, `expo-splash-screen@~31.0.13`
- **dependencies (cont.)** — `expo-status-bar@~3.0.9`, `expo-system-ui@~6.0.9`, `expo-web-browser@~15.0.11`, `nativewind@latest`, `pdfjs-dist@6.3.289`, `react@19.1.0`, `react-native@0.81.5`, `react-native-agora@^4.6.4`, `react-native-pdf-renderer@2.3.0`, `react-native-reanimated@~4.1.1`
- **dependencies (cont.)** — `react-native-safe-area-context@~5.6.0`, `react-native-ui-datepicker@3.3.0`, `react-native-webview@^13.15.0`, `react-native-worklets@0.5.1`, `readable-stream@4.7.0`, `socket.io-client@^4.8.4`
- **devDependencies** — `@babel/core@^7.20.0`, `@expo/ngrok@^4.1.3`, `@types/react@~19.1.10`, `esbuild@0.28.1`, `eslint@^9.25.1`, `eslint-config-expo@~10.0.0`, `eslint-config-prettier@^10.1.2`, `prettier@^3.2.5`, `prettier-plugin-tailwindcss@^0.5.11`, `tailwindcss@^3.4.0`
- **devDependencies (cont.)** — `typescript@~5.9.2`

#### [hs-news-service/package.json](https://github.com/homespace-platform/hs-news-service/blob/eb23cb86fefbbb0ba3abcfc615aab6e76afa2bd2/package.json)

- **dependencies** — `@aws-sdk/client-s3@^3.1125.0`, `@aws-sdk/s3-request-presigner@^3.1125.0`, `@nestjs/common@^12.0.1`, `@nestjs/config@^12.0.0`, `@nestjs/core@^12.0.1`, `@nestjs/mongoose@^12.0.0`, `@nestjs/platform-express@^12.0.1`, `@nestjs/terminus@12.2.0`, `class-transformer@^0.5.1`, `class-validator@^0.15.1`
- **dependencies (cont.)** — `helmet@^8.3.0`, `kafkajs@^2.2.4`, `mongoose@^9.9.4`, `reflect-metadata@^0.2.2`, `rxjs@^7.8.1`
- **devDependencies** — `@nestjs/cli@^12.0.0`, `@nestjs/mau@^0.2.6`, `@nestjs/schematics@^12.0.0`, `@nestjs/testing@^12.0.1`, `@types/express@^5.0.0`, `@types/jest@^30.0.0`, `@types/node@^24.0.0`, `@types/supertest@^7.0.0`, `jest@^30.0.0`, `oxlint@^1.58.0`
- **devDependencies (cont.)** — `prettier@^3.4.2`, `source-map-support@^0.5.21`, `supertest@^7.0.0`, `ts-jest@^29.2.5`, `ts-loader@^9.5.2`, `ts-node@^10.9.2`, `tsconfig-paths@^4.2.0`, `typescript@^6.0.2`

#### [hs-notification-service/package.json](https://github.com/homespace-platform/hs-notification-service/blob/a80487c0c0eb75d6af8e5bf55f43bfc8e204936a/package.json)

- **dependencies** — `@nestjs/common@^12.0.1`, `@nestjs/config@^12.0.0`, `@nestjs/core@^12.0.1`, `@nestjs/mongoose@^12.0.0`, `@nestjs/platform-express@^12.0.1`, `@nestjs/platform-socket.io@^12.4.2`, `@nestjs/terminus@12.2.0`, `@nestjs/websockets@^12.4.2`, `class-transformer@^0.5.1`, `class-validator@^0.15.1`
- **dependencies (cont.)** — `firebase-admin@^14.5.1`, `handlebars@4.7.10`, `helmet@^8.3.0`, `jose@^6.2.17`, `kafkajs@^2.2.4`, `mongoose@^9.9.4`, `reflect-metadata@^0.2.2`, `rxjs@^7.8.1`, `socket.io@^4.8.4`
- **devDependencies** — `@nestjs/cli@^12.0.0`, `@nestjs/mau@^0.2.6`, `@nestjs/schematics@^12.0.0`, `@nestjs/testing@^12.0.1`, `@types/express@^5.0.0`, `@types/jest@^30.0.0`, `@types/node@^24.0.0`, `@types/supertest@^7.0.0`, `jest@^30.0.0`, `oxlint@^1.58.0`
- **devDependencies (cont.)** — `prettier@^3.4.2`, `source-map-support@^0.5.21`, `supertest@^7.0.0`, `ts-jest@^29.2.5`, `ts-loader@^9.5.2`, `ts-node@^10.9.2`, `tsconfig-paths@^4.2.0`, `typescript@^6.0.2`

#### [hs-payment-service/pom.xml](https://github.com/homespace-platform/hs-payment-service/blob/5ff230fecb93647789fff2029e2d389445ca5d00/pom.xml)

- **Parent / BOM** — `spring-boot-starter-parent:4.1.0`
- **Dependency** — `org.springframework.boot:spring-boot-starter-webmvc`, `org.springframework.boot:spring-boot-starter-validation`, `org.springframework.boot:spring-boot-starter-data-jpa`, `org.postgresql:postgresql`, `org.web3j:core:4.14.0`, `com.fasterxml.jackson.core:jackson-databind`, `org.projectlombok:lombok`
- **Test** — `org.springframework.boot:spring-boot-starter-test`
- **Build / annotation processors** — `spring-boot-maven-plugin`

#### [hs-smart-contract-blockchain/foundry.toml](https://github.com/homespace-platform/hs-smart-contract-blockchain/blob/05fd308af16ac6a0ff32cca702d73721adb85750/foundry.toml)

- **Compiler** — `solc 0.8.30`, `EVM cancun`, `optimizer runs 200`
- **Foundry lock** — `lib/forge-std v1.17.0`, `lib/openzeppelin-contracts v5.7.0`

#### [hs-web-app/package.json](https://github.com/homespace-platform/hs-web-app/blob/265d8709502054737fecd9b6c796b29eee8bb4e5/package.json)

- **dependencies** — `@base-ui/react@^1.7.0`, `@fontsource-variable/inter@^5.3.0`, `@fontsource-variable/montserrat@^5.3.0`, `@hookform/resolvers@^5.9.1`, `@office-open/doc@0.15.3`, `@office-open/docx@0.15.3`, `@radix-ui/react-dialog@^1.1.23`, `@radix-ui/react-separator@^1.1.15`, `@radix-ui/react-slider@^1.4.7`, `@radix-ui/react-switch@^1.3.7`
- **dependencies (cont.)** — `@reduxjs/toolkit@^2.12.0`, `@types/qrcode@^1.5.6`, `@vietmap/vietmap-gl-js@6.0.1`, `agora-rtc-sdk-ng@^4.24.8`, `axios@^1.19.0`, `class-variance-authority@^0.7.1`, `clsx@^2.1.1`, `date-fns@^4.4.0`, `docx-preview@^0.4.1`, `embla-carousel-autoplay@^8.6.0`
- **dependencies (cont.)** — `embla-carousel-react@^8.6.0`, `firebase@^13.3.0`, `keycloak-js@^26.2.4`, `lucide-react@^1.31.0`, `next@16.3.0`, `next-themes@^0.4.6`, `nextjs-toploader@^3.9.17`, `postcss@^8.5.26`, `qrcode@^1.5.4`, `react@19.2.8`
- **dependencies (cont.)** — `react-day-picker@^10.0.1`, `react-dom@19.2.8`, `react-easy-crop@^6.2.3`, `react-hook-form@^7.85.0`, `react-markdown@^10.1.0`, `react-pdf@^11.0.0`, `react-redux@^9.3.0`, `recharts@^3.11.2`, `remark-gfm@^4.0.1`, `shadcn@^4.16.2`
- **dependencies (cont.)** — `socket.io-client@^4.8.3`, `sonner@^2.0.8`, `tailwind-merge@^3.6.0`, `tw-animate-css@^1.4.0`, `zod@^4.4.3`
- **devDependencies** — `@tailwindcss/postcss@^4.3.3`, `@types/node@^20`, `@types/react@^19`, `@types/react-dom@^19`, `eslint@^9`, `eslint-config-next@16.3.0`, `tailwindcss@^4.3.3`, `typescript@^5`

## Container images and CI / Image và quy trình CI

| Repository | Base images | GitHub Actions |
|---|---|---|
| `hs-ai-service` | [Dockerfile](https://github.com/homespace-platform/hs-ai-service/blob/1aa56b8d7ded9dfc862bb3539e40c0c43d2c827b/Dockerfile) · `ghcr.io/astral-sh/uv:0.13.9`, `python:3.12-slim-bookworm` | [publish-image.yml](https://github.com/homespace-platform/hs-ai-service/blob/1aa56b8d7ded9dfc862bb3539e40c0c43d2c827b/.github/workflows/publish-image.yml) · `actions/checkout@v4`, `actions/setup-python@v5`, `astral-sh/setup-uv@v6`, `docker/build-push-action@v6`, `docker/login-action@v3`, `docker/setup-buildx-action@v3` |
| `hs-chat-service` | [Dockerfile](https://github.com/homespace-platform/hs-chat-service/blob/70cfaba679366aed8668d030c3573bb04cdc897f/Dockerfile) · `node:24-bookworm-slim` | [publish-image.yml](https://github.com/homespace-platform/hs-chat-service/blob/70cfaba679366aed8668d030c3573bb04cdc897f/.github/workflows/publish-image.yml) · `actions/checkout@v4`, `actions/setup-node@v4`, `docker/build-push-action@v6`, `docker/login-action@v3`, `docker/setup-buildx-action@v3` |
| `hs-core-api` | [Dockerfile](https://github.com/homespace-platform/hs-core-api/blob/6e0941e6a76f67fc9ff8f59549c5b300a304b6fa/Dockerfile) · `eclipse-temurin:21-jdk-jammy`, `eclipse-temurin:21-jre-jammy` | [publish-image.yml](https://github.com/homespace-platform/hs-core-api/blob/6e0941e6a76f67fc9ff8f59549c5b300a304b6fa/.github/workflows/publish-image.yml) · `actions/checkout@v4`, `docker/build-push-action@v6`, `docker/login-action@v3`, `docker/setup-buildx-action@v3` |
| `hs-discovery-server` | [Dockerfile](https://github.com/homespace-platform/hs-discovery-server/blob/c8f272b835d0260c7b31dfae7e3029bbfe8f81f5/Dockerfile) · `eclipse-temurin:21-jdk-jammy`, `eclipse-temurin:21-jre-jammy` | [publish-image.yml](https://github.com/homespace-platform/hs-discovery-server/blob/c8f272b835d0260c7b31dfae7e3029bbfe8f81f5/.github/workflows/publish-image.yml) · `actions/checkout@v4`, `docker/build-push-action@v6`, `docker/login-action@v3`, `docker/setup-buildx-action@v3` |
| `hs-gateway-server` | [Dockerfile](https://github.com/homespace-platform/hs-gateway-server/blob/449149949475468b4364c1c931d5330180fc6d78/Dockerfile) · `eclipse-temurin:21-jdk-jammy`, `eclipse-temurin:21-jre-jammy` | [publish-image.yml](https://github.com/homespace-platform/hs-gateway-server/blob/449149949475468b4364c1c931d5330180fc6d78/.github/workflows/publish-image.yml) · `actions/checkout@v4`, `docker/build-push-action@v6`, `docker/login-action@v3`, `docker/setup-buildx-action@v3` |
| `hs-infra` | [Dockerfile.keycloak](https://github.com/homespace-platform/hs-infra/blob/86b796c4798c6ca06b53291d39161ca4e0a1cbd2/Dockerfile.keycloak) · `quay.io/keycloak/keycloak:26.5.2` | [publish-keycloak.yml](https://github.com/homespace-platform/hs-infra/blob/86b796c4798c6ca06b53291d39161ca4e0a1cbd2/.github/workflows/publish-keycloak.yml) · `actions/checkout@v4`, `docker/build-push-action@v6`, `docker/login-action@v3`, `docker/setup-buildx-action@v3` |
| `hs-news-service` | [Dockerfile](https://github.com/homespace-platform/hs-news-service/blob/eb23cb86fefbbb0ba3abcfc615aab6e76afa2bd2/Dockerfile) · `node:24-bookworm-slim` | [publish-image.yml](https://github.com/homespace-platform/hs-news-service/blob/eb23cb86fefbbb0ba3abcfc615aab6e76afa2bd2/.github/workflows/publish-image.yml) · `actions/checkout@v4`, `actions/setup-node@v4`, `docker/build-push-action@v6`, `docker/login-action@v3`, `docker/setup-buildx-action@v3` |
| `hs-notification-service` | [Dockerfile](https://github.com/homespace-platform/hs-notification-service/blob/a80487c0c0eb75d6af8e5bf55f43bfc8e204936a/Dockerfile) · `node:24-bookworm-slim` | [publish-image.yml](https://github.com/homespace-platform/hs-notification-service/blob/a80487c0c0eb75d6af8e5bf55f43bfc8e204936a/.github/workflows/publish-image.yml) · `actions/checkout@v4`, `actions/setup-node@v4`, `docker/build-push-action@v6`, `docker/login-action@v3`, `docker/setup-buildx-action@v3` |
| `hs-payment-service` | [Dockerfile](https://github.com/homespace-platform/hs-payment-service/blob/5ff230fecb93647789fff2029e2d389445ca5d00/Dockerfile) · `eclipse-temurin:21-jdk-jammy`, `eclipse-temurin:21-jre-jammy` | [publish-image.yml](https://github.com/homespace-platform/hs-payment-service/blob/5ff230fecb93647789fff2029e2d389445ca5d00/.github/workflows/publish-image.yml) · `actions/checkout@v4`, `docker/build-push-action@v6`, `docker/login-action@v3`, `docker/setup-buildx-action@v3` |
| `hs-smart-contract-blockchain` | — | [test.yml](https://github.com/homespace-platform/hs-smart-contract-blockchain/blob/05fd308af16ac6a0ff32cca702d73721adb85750/.github/workflows/test.yml) · Disabled / Đã chú thích |
