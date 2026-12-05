#!/usr/bin/env python3
"""Start a new OpenCode session seeded with a handoff summary.

Creates a top-level session on the running OpenCode server and sends the
summary file as its first prompt. The call returns as soon as the prompt is
queued; the new session keeps running on the server.

By default the new session inherits the agent, model and directory of the
session named by OPENCODE_SESSION_ID, so it works the same whichever provider
(Claude Agent, GitHub Copilot, ...) serves the current session.
"""

import argparse
import json
import os
import subprocess
import sys


def api(method, path, body=None):
    cmd = ["opencode", "api", method, path]
    if body is not None:
        cmd += ["--data", json.dumps(body)]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        sys.exit(f"opencode api {method} {path} failed: {proc.stderr.strip() or proc.stdout.strip()}")
    try:
        reply = json.loads(proc.stdout)
    except json.JSONDecodeError:
        sys.exit(f"opencode api {method} {path} returned non-JSON output: {proc.stdout[:300]}")
    if "data" not in reply:
        sys.exit(f"opencode api {method} {path} returned an error: {proc.stdout[:300]}")
    return reply["data"]


def parse_model(value):
    """Turn provider/model#variant into the API's model object."""
    ref, _, variant = value.partition("#")
    provider, sep, model_id = ref.partition("/")
    if not sep or not provider or not model_id:
        sys.exit(f"--model must look like provider/model or provider/model#variant, got: {value}")
    model = {"providerID": provider, "id": model_id}
    if variant:
        model["variant"] = variant
    return model


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--title", required=True, help="Descriptive session title shown in the session list")
    parser.add_argument("--summary", required=True, help="Path to the handoff summary file")
    parser.add_argument("--agent", help="Agent for the new session (default: same as the current session)")
    parser.add_argument("--model", help="provider/model#variant (default: same as the current session)")
    parser.add_argument("--directory", help="Working directory (default: same as the current session)")
    parser.add_argument("--dry-run", action="store_true", help="Print what would be sent without creating a session")
    args = parser.parse_args()

    with open(args.summary, encoding="utf-8") as handle:
        summary = handle.read()
    if not summary.strip():
        sys.exit(f"Summary file is empty: {args.summary}")

    current = {}
    current_id = os.environ.get("OPENCODE_SESSION_ID")
    if current_id:
        current = api("get", f"/api/session/{current_id}")

    agent = args.agent or current.get("agent")
    model = parse_model(args.model) if args.model else current.get("model")
    directory = args.directory or (current.get("location") or {}).get("directory") or os.getcwd()

    session = {
        "title": args.title,
        "location": {"directory": os.path.abspath(directory)},
        # Marks the session so the ocdhandoff plugin's desktop part opens it as a tab.
        "metadata": {"handoff": True},
    }
    if agent:
        session["agent"] = agent
    if model:
        session["model"] = model

    if args.dry_run:
        print(json.dumps({"session": session, "promptCharacters": len(summary)}, indent=2))
        return

    created = api("post", "/api/session", session)
    api("post", f"/api/session/{created['id']}/prompt", {"text": summary})

    used = created.get("model") or {}
    print(f"sessionID: {created['id']}")
    print(f"title: {created.get('title', args.title)}")
    print(f"agent: {created.get('agent', '')}")
    print(f"model: {used.get('providerID', '')}/{used.get('id', '')}")
    print(f"directory: {(created.get('location') or {}).get('directory', '')}")


if __name__ == "__main__":
    main()
