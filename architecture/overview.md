# {프로젝트명} — 전체 아키텍처 개요 (overview.md)

## 1. 개요
- **언어 / 런타임**: `<!-- 예: Python 3.13 / TypeScript 5.x / Rust -->`
- **핵심 의존성**: `<!-- 예: FastAPI, SQLAlchemy, PostgreSQL -->`
- **테스트 · 검증 도구**: `<!-- 예: ruff, mypy, pytest -->`

---

## 2. 목적 및 비목표

### 목적
- `<!-- 이 시스템이 해결하려는 핵심 문제 1~3줄 -->`

### 비목표
- `<!-- 의도적으로 하지 않는 것, 경계 위반 금지 영역 -->`

---

## 3. 계층 및 컴포넌트 구조

```mermaid
flowchart TD
    UI[Presentation / API] --> APP[UseCases / Application]
    APP --> DOMAIN[Domain / Core]
    INFRA[Adapters / Infrastructure] --> DOMAIN
```

---

## 4. 핵심 동작 흐름
1. `<!-- 입력/요청 수집 → 도메인 검증 → 영속화/응답 3~5단계 요약 -->`

---

## 5. 외부 경계 및 도메인 규약
- `<!-- 외부 API, DB, 파일 시스템, 시크릿 등 깨지지 않아야 할 불변 경계 -->`
