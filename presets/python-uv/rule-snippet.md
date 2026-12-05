# Python (`uv` + `ruff` + `mypy` + `pytest`) 규칙 스니펫

`architecture/rule.md` §1에 아래 명령과 도구 분담을 붙여 넣어 사용하세요.

## §1. 필수 검증 명령

```bash
uv run ruff check .
uv run mypy
uv run pytest -n auto -q --no-header
```

## Worktree 환경 동기화
- `<worktree 환경 동기화>`: `uv sync --frozen` (워크스페이스/모노레포면 `uv sync --all-packages --frozen`, worktree별 독립 `.venv` 유지)
- `pyproject.toml` `[tool.ruff] extend-exclude`에 `".worktrees"` 추가 권장

## `tests/rule/` 아키텍처 규칙 테스트
- `test_rule_layers_sample.py`를 참고해 `if TYPE_CHECKING:` 제외 + 패키지(`__init__.py`) 상대 import를 고려한 계층 단방향 검사를 구성한다.
