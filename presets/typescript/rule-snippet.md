# TypeScript / Node (`pnpm` + `eslint` + `tsc` + `vitest`) 규칙 스니펫

`architecture/rule.md` §1에 아래 명령과 도구 분담을 붙여 넣어 사용하세요.

## §1. 필수 검증 명령

```bash
pnpm lint
pnpm exec tsc --noEmit
pnpm test
```

## Worktree 환경 동기화
- `<worktree 환경 동기화>`: `pnpm install --frozen-lockfile`
- `eslint.config.*` / `tsconfig.json` ignore 목록에 `.worktrees/` 추가 권장

## 아키텍처 규칙 테스트 포인트
- `eslint-plugin-boundaries` 또는 `dependency-cruiser`로 `domain` → `app`/`infra` 역참조 및 순환 의존 차단
- 도메인 코어 내 `Date.now()` / `new Date()` 직접 호출 금지 및 시계 인터페이스 주입 강제
