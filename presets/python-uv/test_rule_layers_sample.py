"""Python 계층 단방향 import 정적 AST 검사 스타터 템플릿.

`if TYPE_CHECKING:` 블록 전용 타입 힌트 import는 런타임 의존성에서 제외하고,
패키지(`__init__.py`) 기준 상대 import와 내부 순환 참조를 검사한다.
"""

from __future__ import annotations

import ast
from pathlib import Path

# TODO: 프로젝트 패키지명과 계층 접두사를 실제 구조에 맞게 수정하세요.
PACKAGE_NAME = "my_app"
LAYER_PREFIXES: tuple[tuple[int, tuple[str, ...]], ...] = (
    (0, (f"{PACKAGE_NAME}.domain", f"{PACKAGE_NAME}.ports")),
    (1, (f"{PACKAGE_NAME}.adapters",)),
    (2, (f"{PACKAGE_NAME}.usecases",)),
    (3, (f"{PACKAGE_NAME}.api", f"{PACKAGE_NAME}.main")),
)


def _is_type_checking_if(node: ast.If) -> bool:
    test = node.test
    if isinstance(test, ast.Name) and test.id == "TYPE_CHECKING":
        return True
    return (
        isinstance(test, ast.Attribute)
        and isinstance(test.value, ast.Name)
        and test.value.id == "typing"
        and test.attr == "TYPE_CHECKING"
    )


def _iter_import_nodes(
    tree: ast.AST, *, include_type_checking: bool = False
) -> list[ast.Import | ast.ImportFrom]:
    collected: list[ast.Import | ast.ImportFrom] = []

    def _visit(node: ast.AST) -> None:
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            collected.append(node)
            return
        if isinstance(node, ast.If) and not include_type_checking and _is_type_checking_if(node):
            for else_stmt in node.orelse:
                _visit(else_stmt)
            return
        for child in ast.iter_child_nodes(node):
            _visit(child)

    _visit(tree)
    return collected


def _layer_of(module_name: str) -> int | None:
    for layer, prefixes in LAYER_PREFIXES:
        if any(module_name == p or module_name.startswith(f"{p}.") for p in prefixes):
            return layer
    return None


def _resolve_targets(
    module_name: str,
    tree: ast.Module,
    known_modules: set[str],
    *,
    is_pkg: bool,
) -> set[str]:
    targets: set[str] = set()
    parts = module_name.split(".")
    pkg_parts = parts if is_pkg else parts[:-1]
    for node in _iter_import_nodes(tree, include_type_checking=False):
        if isinstance(node, ast.ImportFrom):
            if node.level > 0:
                up = node.level - 1
                base = pkg_parts[: len(pkg_parts) - up] if up > 0 else pkg_parts
                target_base = ".".join([*base, *(node.module.split(".") if node.module else [])])
            else:
                target_base = node.module or ""
            if target_base in known_modules:
                targets.add(target_base)
            for alias in node.names:
                if alias.name == "*":
                    continue
                cand = f"{target_base}.{alias.name}" if target_base else alias.name
                if cand in known_modules:
                    targets.add(cand)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                cand = alias.name
                while cand:
                    if cand in known_modules:
                        targets.add(cand)
                        break
                    if "." not in cand:
                        break
                    cand = cand.rsplit(".", 1)[0]
    return targets


def check_unidirectional_layers(src_root: Path) -> list[tuple[str, str]]:
    """소스 루트 하위의 역방향 계층 import `(source, target)` 목록을 반환한다."""
    trees: dict[str, ast.Module] = {}
    pkg_modules: set[str] = set()
    for path in sorted(src_root.rglob("*.py")):
        rel = path.relative_to(src_root.parent).with_suffix("")
        parts = list(rel.parts)
        is_pkg = parts[-1] == "__init__"
        if is_pkg:
            parts = parts[:-1]
        if not parts:
            continue
        mod = ".".join(parts)
        trees[mod] = ast.parse(path.read_text(encoding="utf-8"))
        if is_pkg:
            pkg_modules.add(mod)

    known = set(trees)
    violations: list[tuple[str, str]] = []
    for mod, tree in trees.items():
        src_layer = _layer_of(mod)
        if src_layer is None:
            continue
        for target in _resolve_targets(mod, tree, known, is_pkg=mod in pkg_modules):
            dst_layer = _layer_of(target)
            if dst_layer is not None and dst_layer > src_layer:
                violations.append((mod, target))
    return violations


def test_rule_unidirectional_layers() -> None:
    """하위 계층이 상위 계층을 런타임 import하지 않는지 검증한다."""
    src_root = Path(__file__).resolve().parents[2] / "src" / PACKAGE_NAME
    assert src_root.is_dir(), f"PACKAGE_NAME 설정을 확인하세요: {src_root}"
    violations = check_unidirectional_layers(src_root)
    assert violations == [], f"상위 계층 역방향 import 발견: {violations}"
