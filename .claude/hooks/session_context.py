"""SessionStart: inject a short status line (Azure sign-in, .env, git branch).

Prints no secrets: only booleans and names.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys


def run(cmd: list[str], cwd: str) -> str:
    try:
        out = subprocess.run(
            cmd, cwd=cwd, capture_output=True, text=True, timeout=8, check=False, shell=False
        )
        return out.stdout.strip() if out.returncode == 0 else ""
    except Exception:
        return ""


def main() -> None:
    root = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
    az_cmd = "az.cmd" if os.name == "nt" else "az"
    sub = run([az_cmd, "account", "show", "--query", "name", "-o", "tsv"], root)
    branch = run(["git", "rev-parse", "--abbrev-ref", "HEAD"], root)
    lines = [
        f"Azure CLI: {'signed in to ' + sub if sub else 'not signed in (run az login)'}",
        f".env present: {os.path.exists(os.path.join(root, '.env'))}",
        f"git: {branch if branch else 'not a git repository yet'}",
        f"GitHub PAT env set: {bool(os.environ.get('GITHUB_PERSONAL_ACCESS_TOKEN'))}",
        f"ADO_ORG set: {bool(os.environ.get('ADO_ORG'))}",
    ]
    print(
        json.dumps(
            {
                "hookSpecificOutput": {
                    "hookEventName": "SessionStart",
                    "additionalContext": "\n".join(lines),
                }
            }
        )
    )


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
