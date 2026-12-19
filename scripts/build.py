#!/usr/bin/env python3
"""Build sing-box JSON and Clash YAML domain rulesets from rules/direct.txt."""

import json
from pathlib import Path


ROOT: Path = Path(__file__).resolve().parent.parent
SOURCE_FILE: Path = ROOT / "rules" / "direct.txt"
SINGBOX_OUT: Path = ROOT / "sing-box" / "direct.json"
CLASH_OUT: Path = ROOT / "clash" / "direct.yaml"


def load_domains(path: Path) -> list[str]:
    """Read non-empty, non-comment domain suffixes while preserving order."""
    raw_lines: list[str] = path.read_text(encoding="utf-8").splitlines()
    seen: set[str] = set()
    domains: list[str] = []
    for raw_line in raw_lines:
        line: str = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line not in seen:
            seen.add(line)
            domains.append(line)
    return domains


def build_singbox(domains: list[str], out_path: Path) -> None:
    """Write sing-box rule-set source JSON (version 2)."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    payload: dict[str, object] = {
        "version": 2,
        "rules": [
            {
                "domain_suffix": domains,
            }
        ],
    }
    content: str = json.dumps(payload, indent=2, ensure_ascii=False) + "\n"
    out_path.write_text(content, encoding="utf-8")


def build_clash(domains: list[str], out_path: Path) -> None:
    """Write Clash/Mihomo domain behavior YAML rule-provider."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    lines: list[str] = [
        "# Auto-generated from rules/direct.txt by scripts/build.py",
        "payload:",
    ]
    for domain in domains:
        lines.append(f"  - '+.{domain}'")
    content: str = "\n".join(lines) + "\n"
    out_path.write_text(content, encoding="utf-8")


def main() -> None:
    domains: list[str] = load_domains(SOURCE_FILE)
    build_singbox(domains, SINGBOX_OUT)
    build_clash(domains, CLASH_OUT)
    print(f"Generated {len(domains)} domain rules -> {SINGBOX_OUT.relative_to(ROOT)}, {CLASH_OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
