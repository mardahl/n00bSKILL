#!/usr/bin/env python3
"""Print the approximate context size, in tokens, of an OpenCode session.

Reads the active context (all messages after the last compaction) and reports
the tokens the model processed on its latest step: input, cached input and
output. That is the size the next model call starts from.

Uses the session named by OPENCODE_SESSION_ID unless a session ID is given.
Works on macOS and Windows.
"""

import os
import sys

# Keep the installed skill folder free of __pycache__.
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import opencode_server  # noqa: E402  (shared helper next to this script)


def main():
    opencode_server.use_utf8_output()
    if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return
    session_id = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OPENCODE_SESSION_ID")
    if not session_id:
        sys.exit("No session ID: pass one as the first argument or set OPENCODE_SESSION_ID")

    server = opencode_server.connect()
    messages = server.get(f"/api/session/{opencode_server.quote(session_id)}/context")
    if not isinstance(messages, list):
        sys.exit(f"Unexpected reply from the OpenCode server: {str(messages)[:300]}")

    steps = [m["tokens"] for m in messages if m.get("type") == "assistant" and m.get("tokens")]
    if not steps:
        sys.exit("No completed model step in the active context yet")

    last = steps[-1]
    cache = last.get("cache") or {}
    total = last.get("input", 0) + cache.get("read", 0) + cache.get("write", 0) + last.get("output", 0)
    print(f"contextTokens: {total}")


if __name__ == "__main__":
    main()
