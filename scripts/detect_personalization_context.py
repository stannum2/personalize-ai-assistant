#!/usr/bin/env python3
"""Detect local AI-assistant personalization surfaces.

The script reports candidate config/history/skill locations without reading
sensitive contents. It is intended as a first-pass map for a Codex agent.
"""

import argparse
import json
import os
from datetime import datetime, timezone
from pathlib import Path


def path_info(path: Path, kind: str, assistant: str, scope: str) -> dict:
    exists = path.exists()
    item = {
        "path": str(path),
        "kind": kind,
        "assistant": assistant,
        "scope": scope,
        "exists": exists,
        "writable": os.access(path if exists else path.parent, os.W_OK),
    }
    if exists:
        stat = path.stat()
        item.update(
            {
                "is_dir": path.is_dir(),
                "size_bytes": stat.st_size,
                "modified_at": datetime.fromtimestamp(stat.st_mtime, timezone.utc).isoformat(),
            }
        )
        if path.is_dir():
            try:
                item["child_count"] = sum(1 for _ in path.iterdir())
            except OSError as exc:
                item["child_count_error"] = str(exc)
    return item


def discover_project_targets(project: Path) -> list[dict]:
    names = ["AGENTS.md", "CLAUDE.md", "GEMINI.md", ".cursorrules"]
    targets = []
    for name in names:
        assistant = {
            "AGENTS.md": "codex",
            "CLAUDE.md": "claude-code",
            "GEMINI.md": "gemini",
            ".cursorrules": "cursor",
        }[name]
        targets.append(path_info(project / name, "instruction_file", assistant, "project"))
    targets.append(path_info(project / ".cursor" / "rules", "rules_dir", "cursor", "project"))
    return targets


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--home", default=str(Path.home()), help="home directory to inspect")
    parser.add_argument("--project", default=os.getcwd(), help="project directory to inspect")
    args = parser.parse_args()

    home = Path(args.home).expanduser().resolve()
    project = Path(args.project).expanduser().resolve()

    targets = [
        path_info(home / ".codex" / "AGENTS.md", "instruction_file", "codex", "user"),
        path_info(home / ".codex" / "config.toml", "runtime_config", "codex", "user"),
        path_info(home / ".codex" / "skills", "skills_dir", "codex", "user"),
        path_info(home / ".codex" / "session_index.jsonl", "history_index", "codex", "user"),
        path_info(home / ".claude" / "CLAUDE.md", "instruction_file", "claude-code", "user"),
        path_info(home / ".claude" / "settings.json", "runtime_config", "claude-code", "user"),
        path_info(home / ".claude" / "history.jsonl", "history_index", "claude-code", "user"),
        path_info(home / ".claude" / "skills", "skills_dir", "claude-code", "user"),
        path_info(home / ".cursor" / "rules", "rules_dir", "cursor", "user"),
        path_info(home / ".gemini" / "GEMINI.md", "instruction_file", "gemini", "user"),
    ]
    targets.extend(discover_project_targets(project))

    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "home": str(home),
        "project": str(project),
        "existing_targets": sum(1 for target in targets if target["exists"]),
        "targets": targets,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
