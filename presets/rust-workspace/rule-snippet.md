# Rust Workspace (`cargo fmt` + `clippy` + `cargo test`) 규칙 스니펫

`architecture/rule.md` §1에 아래 명령과 도구 분담을 붙여 넣어 사용하세요.

## §1. 필수 검증 명령

```bash
cargo fmt --all -- --check
cargo clippy --workspace --all-targets --locked -- -D warnings
cargo test --workspace --locked
```

## Worktree 환경 동기화
- Cargo 워크스페이스는 전역 `sccache`(`rustc-wrapper`) 및 `CARGO_HOME` 캐시를 공유하면서 worktree별 독립 빌드 가능
- 코어 크레이트에 `#![forbid(unsafe_code)]` 선언 및 `tests/test_rules.rs`에서 계층 의존·`SystemTime::now`/`Instant::now` 미사용·FFI 격리 검사 권장
