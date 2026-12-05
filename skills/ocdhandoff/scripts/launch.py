#!/usr/bin/env python3
"""Start a new OpenCode session seeded with a handoff summary.

Creates a top-level session on the running OpenCode server and sends the
summary file as its first prompt. The call returns as soon as the prompt is
queued; the new session keeps running on the server.

By default the new session inherits the agent, model and directory of the
session named by OPENCODE_SESSION_ID, so it works the same whichever provider
(Claude Agent, GitHub Copilot, ...) serves the current session.

Works on macOS and Windows. The summary is sent to the server over HTTP, never
on a command line, so its length and its characters are not limited by the
shell.
"""

import argparse
import json
import os
import sys

# Keep the installed skill folder free of __pycache__.
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import opencode_server  # noqa: E402  (shared helper next to this script)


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
    opencode_server.use_utf8_output()
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--title", required=True, help="Descriptive session title shown in the session list")
    parser.add_argument("--summary", required=True, help="Path to the handoff summary file (UTF-8)")
    parser.add_argument("--agent", help="Agent for the new session (default: same as the current session)")
    parser.add_argument("--model", help="provider/model#variant (default: same as the current session)")
    parser.add_argument("--directory", help="Working directory (default: same as the current session)")
    parser.add_argument("--dry-run", action="store_true", help="Print what would be sent without creating a session")
    args = parser.parse_args()

    # newline="" keeps the file's line endings, so the prompt matches the file
    # exactly; utf-8-sig drops a byte-order mark that some Windows editors add.
    with open(args.summary, encoding="utf-8-sig", newline="") as handle:
        summary = handle.read()
    if not summary.strip():
        sys.exit(f"Summary file is empty: {args.summary}")

    server = None
    current = {}
    current_id = os.environ.get("OPENCODE_SESSION_ID")
    if current_id:
        server = opencode_server.connect()
        current = server.get(f"/api/session/{opencode_server.quote(current_id)}")

    agent = args.agent or current.get("agent")
    model = parse_model(args.model) if args.model else current.get("model")
    if args.directory:
        directory = opencode_server.canonical_directory(args.directory)
    else:
        directory = (current.get("location") or {}).get("directory") or os.path.abspath(os.getcwd())

    session = {
        "title": args.title,
        "location": {"directory": directory},
        # Marks the session so the ocdhandoff plugin's desktop part opens it as a tab.
        "metadata": {"handoff": True},
    }
    if agent:
        session["agent"] = agent
    if model:
        session["model"] = model

    if args.dry_run:
        print(json.dumps({"session": session, "promptCharacters": len(summary)}, indent=2, ensure_ascii=False))
        return

    if server is None:
        server = opencode_server.connect()
    if args.directory:
        # Use the server's spelling of the folder, so the session joins the folder's existing project.
        session["location"]["directory"] = server.location(directory).get("directory") or directory

    created = server.post("/api/session", session)
    server.post(f"/api/session/{opencode_server.quote(created['id'])}/prompt", {"text": summary})

    used = created.get("model") or {}
    print(f"sessionID: {created['id']}")
    print(f"title: {created.get('title', args.title)}")
    print(f"agent: {created.get('agent', '')}")
    print(f"model: {used.get('providerID', '')}/{used.get('id', '')}")
    print(f"directory: {(created.get('location') or {}).get('directory', '')}")


if __name__ == "__main__":
    main()
