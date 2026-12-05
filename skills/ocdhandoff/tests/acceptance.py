"""Acceptance checks for the ocdhandoff skill and plugin (macOS and Windows).

Not part of the installed skill. Install the skill and plugin first (see the
README), then run inside an OpenCode Desktop session, where
OPENCODE_SESSION_ID is set:

    <python> skills/ocdhandoff/tests/acceptance.py --repo <clone of n00bSKILL> [--model provider/model]

The script starts two real sessions with a 200,000-character summary (the
model is asked to reply "OK"), so it uses model tokens. It prints a REPORT
block at the end, which holds no passwords or tokens. Checks 7 (background
tab) and 8 (README steps) are manual.
"""

import argparse
import json
import locale
import os
import platform
import shutil
import subprocess
import sys
import tempfile
import time

WINDOWS = os.name == "nt"
HOME = os.path.expanduser("~")
SKILL = os.path.join(HOME, ".config", "opencode", "skills", "ocdhandoff")
PLUGIN = os.path.join(HOME, ".config", "opencode", "plugins", "ocdhandoff")
results = []


def record(check, ok, detail=""):
    results.append({"check": check, "result": "PASS" if ok is True else ("FAIL" if ok is False else ok), "detail": detail})


def run(cmd, env=None):
    p = subprocess.run(cmd, capture_output=True, encoding="utf-8", errors="replace", env=env)
    return p.returncode, p.stdout, p.stderr


def env_without_cli():
    """Copy of the environment with every PATH entry that holds an OpenCode CLI removed."""
    env = dict(os.environ)
    env.pop("OPENCODE_BIN", None)
    names = ["opencode", "opencode-cli", "opencode.exe", "opencode-cli.exe", "opencode.cmd", "opencode.ps1"]
    keep = [d for d in env.get("PATH", "").split(os.pathsep) if not any(os.path.exists(os.path.join(d, n)) for n in names)]
    env["PATH"] = os.pathsep.join(keep)
    return env


def swap_spelling(path):
    flipped = path.swapcase()
    return flipped.replace("\\", "/") if WINDOWS else flipped


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--model", help="provider/model for the two test sessions (default: inherit)")
    ap.add_argument("--config", default=os.path.join(HOME, ".config", "opencode"), help="OpenCode config folder the skill and plugin are installed in")
    args = ap.parse_args()
    global SKILL, PLUGIN
    SKILL = os.path.join(args.config, "skills", "ocdhandoff")
    PLUGIN = os.path.join(args.config, "plugins", "ocdhandoff")
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="backslashreplace")

    session_id = os.environ.get("OPENCODE_SESSION_ID")
    if not session_id:
        sys.exit("Run this inside an OpenCode Desktop session (OPENCODE_SESSION_ID is not set).")
    py = sys.executable
    src = os.path.join(args.repo, "skills", "ocdhandoff")
    sys.path.insert(0, os.path.join(SKILL, "scripts"))
    import opencode_server  # the installed copy

    info = {
        "os": platform.platform(),
        "python": platform.python_version(),
        "preferred_encoding": locale.getpreferredencoding(False),
    }
    if WINDOWS:
        rc, out, _ = run(["powershell", "-NoProfile", "-Command", "(Get-ItemProperty HKLM:\\SYSTEM\\CurrentControlSet\\Control\\Nls\\CodePage).ACP"])
        info["windows_ansi_code_page"] = out.strip()
    try:
        info["cli_found"] = opencode_server.find_cli()
    except SystemExit as e:
        info["cli_found"] = f"ERROR {e}"
    noenv = env_without_cli()
    rc, out, err = run([py, "-c", "import sys; sys.path.insert(0, sys.argv[1]); import opencode_server; print(opencode_server.find_cli())", os.path.join(SKILL, "scripts")], env=noenv)
    info["cli_found_without_path"] = (out or err).strip()
    rc, out, _ = run([info["cli_found"], "--version"]) if os.path.isfile(str(info["cli_found"])) else (1, "", "")
    info["cli_version"] = out.strip()

    # 1. node --check
    node = shutil.which("node")
    if node:
        for f in ("index.js", "gui-experimental.cjs"):
            rc, out, err = run([node, "--check", os.path.join(PLUGIN, f)])
            record(f"1 node --check {f}", rc == 0, err.strip()[:200])
    else:
        record("1 node --check", "SKIP", "node not on PATH")

    # Line endings in the clone and installed copies identical to the clone.
    rc, out, _ = run(["git", "-C", args.repo, "ls-files", "--eol", "skills/ocdhandoff"])
    bad = [l for l in out.splitlines() if "w/crlf" in l or "w/mixed" in l]
    record("9 clone has LF working-tree files", rc == 0 and not bad, "; ".join(bad)[:300])
    pairs = [(os.path.join(src, "SKILL.md"), os.path.join(SKILL, "SKILL.md"))]
    for f in ("launch.py", "context.py", "opencode_server.py"):
        pairs.append((os.path.join(src, "scripts", f), os.path.join(SKILL, "scripts", f)))
    for f in ("index.js", "gui-experimental.cjs"):
        pairs.append((os.path.join(src, "plugin", f), os.path.join(PLUGIN, f)))
    diff = [os.path.basename(b) for a, b in pairs if not os.path.isfile(b) or open(a, "rb").read() != open(b, "rb").read()]
    record("8 installed files byte-identical to clone", not diff, ", ".join(diff))

    # 2. dry run with and without OPENCODE_SESSION_ID, no CLI on PATH.
    tmp = tempfile.mkdtemp(prefix="ocdhandoff-test-")
    small = os.path.join(tmp, "small.md")
    with open(small, "w", encoding="utf-8", newline="") as h:
        h.write("test\n")
    launch = os.path.join(SKILL, "scripts", "launch.py")
    for label, env in (("with session", noenv), ("without session", {k: v for k, v in noenv.items() if k != "OPENCODE_SESSION_ID"})):
        rc, out, err = run([py, launch, "--title", "test", "--summary", small, "--dry-run"], env=env)
        ok = rc == 0 and '"handoff": true' in out
        record(f"2 dry-run {label}, no CLI on PATH", ok, (err or out).strip()[:200] if not ok else "")

    # 3. context.py, no CLI on PATH.
    rc, out, err = run([py, os.path.join(SKILL, "scripts", "context.py")], env=noenv)
    record("3 context.py", rc == 0 and out.startswith("contextTokens: "), (out or err).strip()[:200])

    # 4 + 6. Real launch: 200,000-char summary, differently spelled --directory.
    server = opencode_server.connect()
    current = server.get(f"/api/session/{session_id}")
    cur_dir = current["location"]["directory"]
    cur_project = current.get("projectID")
    head = "ocdhandoff acceptance test. Reply with exactly the word OK and nothing else. Do not use any tools.\n\n"
    chunk = 'Line "quotes" \\backslash $HOME %PATH% ^caret &amp |pipe <lt> >gt æøå ÆØÅ emoji 🚀 curly “q”.\n'
    body = head
    while len(body) < 200000:
        body += chunk
    body = body[:199999] + "\n"
    big = os.path.join(tmp, "big.md")
    with open(big, "w", encoding="utf-8", newline="") as h:
        h.write(body)
    expected = open(big, "rb").read()

    def launch_and_check(label, extra_env, title, directory):
        cmd = [py, launch, "--title", title, "--summary", big]
        if args.model:
            cmd += ["--model", args.model]
        if directory:
            cmd += ["--directory", directory]
        env = dict(noenv)
        env.update(extra_env)
        rc, out, err = run(cmd, env=env)
        if rc != 0:
            record(label, False, err.strip()[:300])
            return None
        sid = next((l.split(": ", 1)[1] for l in out.splitlines() if l.startswith("sessionID: ")), None)
        sess = server.get(f"/api/session/{sid}")
        first = None
        for _ in range(30):
            msgs = server.get(f"/api/session/{sid}/context")
            users = [m for m in msgs if m.get("type") == "user"]
            if users:
                first = users[0].get("text")
                break
            time.sleep(1)
        same = first is not None and first.encode("utf-8") == expected
        top = sess.get("parentID") in (None, "") and (sess.get("metadata") or {}).get("handoff") is True
        record(label, same and top, f"session={sid} identical={same} topLevel+metadata={top} chars={len(first or '')}")
        return sess

    variant = swap_spelling(cur_dir)
    sess = launch_and_check("4 real launch 200k chars, byte-identical", {}, "ocdhandoff test A (200k, odd dir spelling)", variant)
    if sess:
        record(
            "6 --directory spelling reuses project",
            sess.get("projectID") == cur_project,
            f"given={variant!r} stored={sess['location']['directory']!r} current={cur_dir!r} sameProject={sess.get('projectID') == cur_project}",
        )

    # 5. Same launch with Python forced to a cp1252 locale for I/O (simulates the ANSI code page).
    launch_and_check(
        "5 real launch with PYTHONIOENCODING=cp1252, PYTHONUTF8=0",
        {"PYTHONIOENCODING": "cp1252", "PYTHONUTF8": "0"},
        "ocdhandoff test B (cp1252) æøå 🚀",
        None,
    )

    # Plugin state.
    plugins = server.get("/api/plugin")
    entry = next((p for p in plugins if isinstance(p, dict) and p.get("id") == "ocdhandoff"), None) if isinstance(plugins, list) else None
    record("plugin ocdhandoff active", bool(entry) and (entry.get("state") or {}).get("status") == "active",
           json.dumps({k: entry.get(k) for k in ("source", "features", "state")} if entry else plugins)[:300])

    print("===== OCDHANDOFF REPORT START =====")
    print(json.dumps({"environment": info, "results": results}, indent=1, ensure_ascii=False))
    print("Manual: check 7 (background tabs opened without focus) and check 8 (README steps ran unchanged).")
    print("===== OCDHANDOFF REPORT END =====")


if __name__ == "__main__":
    main()
