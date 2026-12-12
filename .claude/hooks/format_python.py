"""PostToolUse (Write|Edit): run ruff format + safe fixes on edited Python files.

Always exits 0 so a formatting problem never blocks editing.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys


def ruff_cmd(root: str) -> list[str]:
    venv_python = os.path.join(root, ".venv", "Scripts", "python.exe")
    if os.path.exists(venv_python):
        return [venv_python, "-m", "ruff"]
    return [sys.executable, "-m", "ruff"]


def main() -> None:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return
    tool_input = payload.get("tool_input") or {}
    response = payload.get("tool_response") or {}
    path = response.get("filePath") or tool_input.get("file_path") or ""
    if not path.endswith(".py") or not os.path.isfile(path):
        return
    root = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
    base = ruff_cmd(root)
    for args in (["format", path], ["check", "--fix", "--quiet", path]):
        subprocess.run(base + args, cwd=root, capture_output=True, timeout=20, check=False)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
