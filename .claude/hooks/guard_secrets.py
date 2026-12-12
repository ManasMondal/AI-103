"""PreToolUse (Write|Edit): block real secrets and writes to .env files.

Reads the hook JSON on stdin. To block, prints a PreToolUse deny decision as JSON.
Any internal error exits 0 (never blocks work because the guard itself failed).
"""

from __future__ import annotations

import json
import os
import re
import sys

SECRET_PATTERNS = [
    (re.compile(r"AccountKey=[A-Za-z0-9+/=]{20,}"), "Azure storage account key"),
    (re.compile(r"InstrumentationKey=[0-9a-fA-F-]{36}"), "App Insights instrumentation key"),
    (re.compile(r"\bsk-[A-Za-z0-9_-]{20,}"), "API key (sk-...)"),
    (re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}"), "GitHub token"),
    (re.compile(r"\bgithub_pat_[A-Za-z0-9_]{30,}"), "GitHub fine-grained token"),
    (re.compile(r"Bearer\s+[A-Za-z0-9._-]{40,}"), "bearer token"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "private key"),
]


def deny(reason: str) -> None:
    print(
        json.dumps(
            {
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "deny",
                    "permissionDecisionReason": reason,
                }
            }
        )
    )
    sys.exit(0)


def main() -> None:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return
    tool_input = payload.get("tool_input") or {}
    path = tool_input.get("file_path") or ""
    name = os.path.basename(path)

    if name == ".env" or (name.startswith(".env.") and name != ".env.example"):
        deny(f"Writing {name} is blocked. Edit it yourself; it must stay out of git.")

    text = tool_input.get("content") or tool_input.get("new_string") or ""
    for pattern, label in SECRET_PATTERNS:
        if pattern.search(text):
            deny(f"Content looks like it contains a {label}. Use keyless auth or an env var.")


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception:
        sys.exit(0)
