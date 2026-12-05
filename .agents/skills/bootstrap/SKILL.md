---
name: bootstrap
description: 새 프로젝트나 기존 코드베이스에 AI 에이전트 프레임워크 V2(`AGENTS.md`, `architecture/`, `plan/`, `tests/rule/`)를 초기 도입하거나 재정비할 때 사용한다.
---

# 프레임워크 부트스트랩 프로토콜 (bootstrap)

## 참조 규약
작업 전 루트 `AGENTS.md`(존재 시)와 아래 레퍼런스를 확인해 프레임워크 V2 규약을 준수한다.
- `.agents/references/architecture_guide.md`
- `.agents/references/plan_guide.md`
- `.agents/references/test_guide.md`

## 원칙
- **기존 프로덕션 코드 무수정**: 부트스트랩 단계에서는 소스코드를 임의로 리팩터링하지 않고 문서·규약·초기 규칙 테스트 골격만 구성한다.
- **무중복 도구 분담**: 언어별 린터·타입체커가 이미 강제하는 항목은 `tests/rule/`로 중복 구현하지 않는다.

## 실행 단계

### Step 1: 저장소 현황 및 기술 스택 탐색 (파일 수정 0줄)
1. 저장소 구조(단일 저장소 vs 모노레포), 언어·런타임·패키지 매니저(`pyproject.toml`, `package.json`, `Cargo.toml`, `go.mod` 등), 기존 CI 워크플로(`.github/workflows/`), 기본 브랜치(`main` vs `master`)를 스캔한다.
2. 기존 테스트·린트·타입 검사 명령과 아키텍처·문서 디렉터리 현황을 파악한다.
3. 프로젝트 규모·신뢰도 요구에 맞는 운영 모드(`Lite` vs `Strict`)를 판단한다.
   - **`Lite`**: 초기 MVP·소형 단일 저장소 (`AGENTS.md` + `plan/` 승인 게이트 + `commit` 중심, `worktree`·`tests/rule/` 선택)
   - **`Strict`**: 모노레포·고신뢰·장기 운영 (`git worktree` 격리 의무 + 모듈별 `architecture/` + `tests/rule/` 정적 검사 + CI 1:1 동기화)

### Step 2: 도입 계획 및 슬롯 매핑 보고 (Review Gate)
1. 사용자에게 탐색 결과와 함께 아래 항목을 제시하고 승인을 기다린다.
   - 권장 운영 모드(`Lite` / `Strict`)
   - `AGENTS.md` 추상 슬롯 매핑안(`<전역 아키텍처>`, `<대상 모듈 아키텍처>`, `<계획서 디렉터리>`, `<대상 테스트>`, `<기본 브랜치>`, `<worktree 환경 동기화>`, `<필수 검증 명령>`)
   - 생성·갱신할 파일 목록(`AGENTS.md`, `architecture/{overview,rule}.md`, `plan/archive/`, 초기 `tests/rule/` 등)
2. 피드백이 있으면 매핑안을 조정해 재확인받는다.

### Step 3: 프레임워크 골격 및 SSOT 생성
1. 승인된 모드·매핑에 따라 루트 `AGENTS.md`를 확정한다(`Strict` 모노레포인 경우 모듈별 `architecture/` 인덱스 포함).
2. `architecture_guide.md` 형식에 맞춰 `architecture/overview.md`와 검증 가능한 `architecture/rule.md`(§1 검증 명령·도구 분담, §2 Git·브랜치·Worktree·커밋, §3 불변 금지사항)를 작성한다.
3. `plan/archive/` 디렉터리를 준비하고, `Strict` 모드에서 필요한 경우 계층·의존성·보안 등 최소 핵심 `tests/rule/` 검사를 추가한다.

### Step 4: 검증 및 초기 커밋 제안
1. 정의된 `<필수 검증 명령>`(린트·타입·테스트)이 오류 없이 실행·통과하는지 확인한다.
2. 생성·수정된 프레임워크 파일 목록과 검증 결과를 보고한 뒤, `commit` 프로토콜에 따라 초기 도입 커밋 생성 여부를 사용자에게 요청한다.
