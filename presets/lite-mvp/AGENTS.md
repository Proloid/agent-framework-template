# AGENTS.md — AI 에이전트 프레임워크 V2 (Lite / MVP 모드)

이 문서는 초기 MVP·소형 단일 저장소를 위한 경량 규약이다.
코드 규모와 도메인 복잡도가 커지면 루트 `AGENTS.md`(Strict 모드)와 `tests/rule/`로 승격한다.

---

## 1. 핵심 규약 (Human-as-Architect)

1. **독단적 구조 변경 금지**: 단순 버그·오타 수정 및 경량 `chore`를 제외한 기능 추가·리팩터링은 `<계획서 디렉터리>`에 계획서를 작성해 **사용자 승인**을 받은 뒤 구현한다.
2. **땜질 금지**: 임시 우회·예외 무시·린트/타입 억제 주석 남발을 금지하고 원인 계층에서 해결한다.
3. **기존 자산 우선 탐색**: 새 유틸·모델 작성 전 기존 코드에서 재사용 가능 여부를 먼저 확인한다.
4. **작업 완료 전 검증 필수**: 보고 전 아래 `<필수 검증 명령>`이 모두 통과하는지 직접 확인한다.

---

## 2. 슬롯 매핑

| 추상 슬롯 | 실제 값 | 비고 |
|---|---|---|
| `<전역 아키텍처>` | `architecture/overview.md`, `architecture/rule.md` | 경량 유지 (선택 시 단일 `overview.md`만 운용 가능) |
| `<대상 모듈 아키텍처>` | `<전역 아키텍처>`와 동일 | — |
| `<계획서 디렉터리>` | `plan/` | 완료 시 `plan/archive/YYYY-MM/` 이동 |
| `<대상 테스트>` | `tests/` (또는 `tests/behavior/`) | 핵심 비즈니스 동작 테스트 우선 |
| `<기본 브랜치>` | `main` | `master` 사용 시 변경 |
| `<worktree 환경 동기화>` | 선택 (`git worktree` 사용 시에만 명시) | 단일 작업 위주일 때는 일반 브랜치 허용 |
| `<필수 검증 명령>` | `<!-- 예: uv run ruff check . && uv run pytest -->` | CI와 일치 권장 |

---

## 3. 작업 유형별 스킬 (`.agents/`)
- `.agents/skills/{feature,refactor,debug,commit,bootstrap}/SKILL.md` 및 `.agents/references/` 규약을 따르되, `Lite` 모드에서는 `git worktree` 생성과 `tests/rule/` 작성을 선택 사항으로 운용할 수 있다.
