# AI Agent Framework V2 — 범용 표준 템플릿

**Human-as-Architect(아키텍트 승인 통제) + Executable Architecture(실행 가능한 규칙 테스트) + Worktree 병렬 격리**를 어떤 프로젝트에도 바로 도입할 수 있는 표준 템플릿 저장소입니다.

---

## 디렉터리 구조

```text
agent-framework-template/
├── AGENTS.md                        # 범용 V2 규약 + 프로젝트별 슬롯 매핑 템플릿 (Strict 기본)
├── .agents/                         # 프로젝트 중립 코어 엔진 (그대로 복사·업그레이드 가능)
│   ├── skills/                      # feature, refactor, debug, commit, bootstrap
│   └── references/                  # architecture_guide, plan_guide, test_guide, commit_guide
├── architecture/
│   ├── overview.md                  # 슬림 고수준 아키텍처 템플릿
│   └── rule.md                      # 검증·도구분담·Git/Worktree·불변규칙·부채지도 템플릿
├── plan/archive/                    # 완료 계획서 아카이브 디렉터리
├── presets/                         # 규모·스택별 스타터 프리셋
│   ├── lite-mvp/                    # 초기 MVP·단일 앱용 경량 AGENTS.md + rule.md
│   ├── python-uv/                   # ruff + mypy + AST 계층 규칙 테스트 샘플
│   ├── typescript/                  # eslint + tsc + 계층 규칙 스니펫
│   └── rust-workspace/              # cargo fmt/clippy + unsafe/계층 규칙 스니펫
├── LICENSE                          # MIT License
└── init.sh                          # 대상 저장소에 프레임워크 골격을 복사하는 초기화 스크립트
```

---

## 빠른 시작

### 방법 1: 새 프로젝트 시작 (GitHub Template)

1. 이 저장소 상단의 **`Use this template` → `Create a new repository`** 버튼을 눌러 새 저장소를 생성합니다.
2. 로컬에 클론한 뒤 AI 에이전트에게 **`bootstrap` 스킬**으로 프로젝트 언어·CI·브랜치에 맞게 `AGENTS.md`와 `architecture/`를 채워 달라고 요청합니다. *(초기 MVP라면 `presets/lite-mvp/`를 루트로 복사해 경량 모드로 시작할 수 있습니다.)*

### 방법 2: 기존 프로젝트에 스크립트로 적용

```bash
git clone https://github.com/Proloid/agent-framework-template.git /tmp/agent-framework-template

# Strict 모드 (모노레포 · 장기 운영 · 고신뢰 프로젝트 권장)
/tmp/agent-framework-template/init.sh --target /path/to/your-project --mode strict

# Lite 모드 (초기 MVP · 소형 프로젝트 권장)
/tmp/agent-framework-template/init.sh --target /path/to/your-project --mode lite
```

### 방법 3: 기존 프로젝트에서 에이전트 `bootstrap` 스킬로 자동 셋업

1. `.agents/` 폴더(및 필요 시 `AGENTS.md`)를 대상 프로젝트 루트에 복사합니다.
2. 코딩 에이전트에게 **"`bootstrap` 스킬 절차로 이 저장소에 프레임워크 V2를 셋업해줘"**라고 요청합니다.
3. 에이전트가 `pyproject.toml` / `package.json` / `Cargo.toml` / CI 설정을 스캔해 `AGENTS.md` 슬롯과 `architecture/{overview,rule}.md` 초안을 제안하고 승인 후 적용합니다.

---

## 운영 모드 선택 가이드

| 모드 | 추천 대상 | 핵심 차이 |
|---|---|---|
| **Lite** (`presets/lite-mvp/AGENTS.md`) | 초기 프로토타입, 소형 단일 서비스 | `AGENTS.md` + `plan/` 승인 게이트 + `commit` 중심 (`worktree`·`tests/rule/` 선택) |
| **Strict** (루트 `AGENTS.md`) | 핵심 백엔드·프로덕션 서비스, 모노레포, 다중 에이전트 병렬 개발 | `git worktree` 격리 의무 + `architecture/{overview,rule}.md` + `tests/rule/` 정적 검사 + CI 1:1 동기화 |

---

## 하위 프로젝트 프레임워크 업그레이드

`.agents/` 내부에는 프로젝트 고유 설정이 전혀 없으므로, 본 템플릿의 스킬·가이드가 개선되었을 때 기존 프로젝트의 **`.agents/` 디렉터리만 덮어써서** 무손실 업그레이드할 수 있습니다.
