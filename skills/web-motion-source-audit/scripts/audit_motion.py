#!/usr/bin/env python3
"""Flag a few review-worthy web-motion patterns in CSS without executing code."""
import argparse
import json
import re
from pathlib import Path

ANIMATION = re.compile(r"\banimation(?:-[\w-]+)?\s*:", re.I)
TRANSITION = re.compile(r"\btransition(?:-[\w-]+)?\s*:", re.I)
REDUCED = re.compile(r"@media\s*\([^)]*prefers-reduced-motion\s*:\s*reduce\s*\)", re.I)
WILL_CHANGE_ALL = re.compile(r"\bwill-change\s*:\s*all\b", re.I)
KEYFRAMES = re.compile(r"@(?:-[\w]+-)?keyframes\b[^{}]*\{(.*?)\}", re.I | re.S)
LAYOUT_DECL = re.compile(r"\b(top|right|bottom|left|width|height|min-width|max-width|min-height|max-height|margin(?:-[\w]+)?|padding(?:-[\w]+)?)\s*:", re.I)


def audit_file(path: Path, display_path: str | None = None) -> list[dict]:
    text = path.read_text(encoding="utf-8", errors="replace")
    findings = []
    def add(rule: str, line: int, message: str) -> None:
        findings.append({"file": display_path or path.name, "line": line, "rule": rule, "message": message})
    for match in KEYFRAMES.finditer(text):
        body = match.group(1)
        for prop in LAYOUT_DECL.finditer(body):
            line = text.count("\n", 0, match.start(1) + prop.start()) + 1
            add("layout-property-in-animation", line, f"Keyframes assign layout-affecting property `{prop.group(1)}`; review whether a composited alternative is suitable.")
    for match in re.finditer(r"\btransition(?:-[\w-]+)?\s*:\s*all\b", text, re.I):
        add("broad-transition", text.count("\n", 0, match.start()) + 1, "Broad `transition: all` can animate unintended properties; consider naming the intended properties.")
    for match in WILL_CHANGE_ALL.finditer(text):
        add("will-change-all", text.count("\n", 0, match.start()) + 1, "`will-change: all` is broad; review whether a temporary, specific hint is needed.")
    if (ANIMATION.search(text) or TRANSITION.search(text)) and not REDUCED.search(text):
        add("missing-reduced-motion-rule", 1, "Motion declarations found but no reduced-motion media query in this CSS file; check the whole application and runtime behavior.")
    return findings


def audit(root: Path) -> dict:
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("path must be a directory")
    files = sorted(p for p in root.rglob("*.css") if p.is_file() and not p.is_symlink() and not any(part in {".git", "node_modules", "dist", "build", ".venv", "private"} for part in p.relative_to(root).parts))
    findings = []
    for path in files:
        findings.extend(audit_file(path, path.relative_to(root).as_posix()))
    return {"root_name": root.name, "css_files_scanned": len(files), "findings": findings, "execution_performed": False, "browser_checks_performed": False}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    args = parser.parse_args()
    try:
        result = audit(args.path)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    if args.format == "json":
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(f"# Web motion source audit: {result['root_name']}\n")
        print(f"CSS files scanned: {result['css_files_scanned']} · Browser checks performed: no\n")
        if not result["findings"]:
            print("No configured pattern was found. This is not a quality or accessibility certification.")
        for item in result["findings"]:
            print(f"- `{item['file']}:{item['line']}` **{item['rule']}** — {item['message']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
