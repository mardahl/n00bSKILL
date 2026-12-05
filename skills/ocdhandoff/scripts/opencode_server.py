"""Shared helpers for the ocdhandoff scripts: find the OpenCode CLI and call
the running OpenCode server over HTTP.

The CLI is used only to locate the server (its URL and its state directory).
Requests go straight to the server with urllib, so request bodies never pass
through a command line. That avoids the Windows command-line length limit and
any quoting by cmd.exe. Standard library only.
"""

import base64
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request

WINDOWS = os.name == "nt"


def use_utf8_output():
    """Write stdout and stderr as UTF-8 so titles with any characters print on every code page."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="backslashreplace")


def _desktop_cli_paths():
    """Known locations of the CLI that ships inside OpenCode Desktop."""
    if WINDOWS:
        local = os.environ.get("LOCALAPPDATA")
        if not local:
            return []
        return [os.path.join(local, "Programs", "@opencode-aidesktop", "resources", "opencode-cli.exe")]
    if sys.platform == "darwin":
        bundle = os.path.join("OpenCode.app", "Contents", "Resources", "opencode-cli")
        return [os.path.join("/Applications", bundle), os.path.join(os.path.expanduser("~/Applications"), bundle)]
    return []


def _is_executable(path):
    if WINDOWS:
        # os.access cannot tell on Windows; only a real .exe avoids cmd.exe.
        return os.path.isfile(path) and path.lower().endswith(".exe")
    return os.path.isfile(path) and os.access(path, os.X_OK)


def _which(name):
    """Find name on PATH. On Windows, look for name.exe in the PATH folders only:
    shutil.which would also accept .cmd shims and, on older Python versions,
    search the current folder first."""
    if not WINDOWS:
        return shutil.which(name)
    for folder in os.environ.get("PATH", "").split(os.pathsep):
        folder = folder.strip('"')
        if not os.path.isabs(folder):
            continue  # skip empty and relative entries such as "."
        candidate = os.path.join(folder, name + ".exe")
        if _is_executable(candidate):
            return candidate
    return None


def find_cli():
    """Return the path of the OpenCode CLI executable.

    Order: OPENCODE_BIN, `opencode` on PATH, `opencode-cli` on PATH, then the
    OpenCode Desktop install location. On Windows only `.exe` files count, so
    the call never goes through a `.cmd` shim or cmd.exe.
    """
    tried = []

    override = os.environ.get("OPENCODE_BIN")
    if override:
        if _is_executable(override):
            return override
        need = "an existing .exe file" if WINDOWS else "an executable file"
        sys.exit(f"OPENCODE_BIN must point to {need}: {override}")

    for name in ("opencode", "opencode-cli"):
        found = _which(name)
        tried.append(f"{name}.exe on PATH" if WINDOWS else f"{name} on PATH")
        if found:
            return found

    for path in _desktop_cli_paths():
        tried.append(path)
        if _is_executable(path):
            return path

    sys.exit(
        "Could not find the OpenCode CLI. Tried: OPENCODE_BIN (not set), "
        + ", ".join(tried)
        + ". Set OPENCODE_BIN to the full path of opencode or opencode-cli."
    )


def _run_cli(cli, *args):
    proc = subprocess.run(
        [cli, *args],
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    )
    if proc.returncode != 0:
        sys.exit(f"{os.path.basename(cli)} {' '.join(args)} failed: {proc.stderr.strip() or proc.stdout.strip()}")
    return proc.stdout


def _state_dir(cli):
    out = _run_cli(cli, "debug", "paths", "state").strip()
    if out:
        return out
    base = os.environ.get("XDG_STATE_HOME") or os.path.join(os.path.expanduser("~"), ".local", "state")
    return os.path.join(base, "opencode")


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


LOOPBACK = ("127.0.0.1", "::1", "localhost")


def quote(value):
    """Encode one path segment, such as a session ID, for a URL."""
    return urllib.parse.quote(str(value), safe="")


class Server:
    """The running OpenCode server, reached directly over HTTP."""

    def __init__(self, url, password):
        self.url = url.rstrip("/")
        self.headers = {"accept": "application/json"}
        if password:
            token = base64.b64encode(f"opencode:{password}".encode("utf-8")).decode("ascii")
            self.headers["authorization"] = "Basic " + token
        # Talk to the local server directly: no system proxy, no redirects.
        self.opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), _NoRedirect())

    def request(self, method, path, body=None, query=None, wrapped=True):
        url = self.url + path
        if query:
            url += "?" + urllib.parse.urlencode(query)
        data = None
        headers = dict(self.headers)
        if body is not None:
            data = json.dumps(body).encode("utf-8")
            headers["content-type"] = "application/json; charset=utf-8"
        req = urllib.request.Request(url, data=data, headers=headers, method=method.upper())
        try:
            with self.opener.open(req, timeout=60) as resp:
                raw = resp.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as error:
            detail = error.read().decode("utf-8", errors="replace")[:300]
            sys.exit(f"OpenCode server {method.upper()} {path} failed: HTTP {error.code} {detail}")
        except urllib.error.URLError as error:
            sys.exit(f"Could not reach the OpenCode server at {self.url}: {error.reason}")
        try:
            reply = json.loads(raw)
        except json.JSONDecodeError:
            sys.exit(f"OpenCode server {method.upper()} {path} returned non-JSON output: {raw[:300]}")
        if not isinstance(reply, dict) or (wrapped and "data" not in reply):
            sys.exit(f"OpenCode server {method.upper()} {path} returned an error: {raw[:300]}")
        return reply["data"] if wrapped else reply

    def get(self, path, query=None):
        return self.request("get", path, query=query)

    def post(self, path, body):
        return self.request("post", path, body=body)

    def location(self, directory):
        """Return the server's view of a folder: {directory, project: {id, canonical, ...}}."""
        return self.request("get", "/api/location", query={"location[directory]": directory}, wrapped=False)


def connect():
    """Find the running OpenCode server through the CLI and return a Server.

    `opencode service status` prints the server URL. The password is in the
    service file that the CLI keeps in its state directory.
    """
    cli = find_cli()
    status = _run_cli(cli, "service", "status")
    match = re.search(r"https?://[^\s)\]>,\"']+", status)
    if not match:
        sys.exit(f"The OpenCode background server is not running. Start OpenCode Desktop. Status: {status.strip()[:300]}")
    url = match.group(0).rstrip("./")
    if urllib.parse.urlsplit(url).hostname not in LOOPBACK:
        # The password and the summary only ever go to a server on this machine.
        sys.exit(f"The OpenCode server address is not on this machine, refusing to send credentials: {url}")

    state = _state_dir(cli)
    entries = []
    for name in sorted(glob.glob(os.path.join(state, "service*.json"))):
        try:
            with open(name, encoding="utf-8") as handle:
                info = json.load(handle)
        except (OSError, ValueError):
            continue
        if isinstance(info, dict) and info.get("url"):
            entries.append(info)
    for info in entries:
        if str(info["url"]).rstrip("/") == url:
            return Server(url, info.get("password"))
    if len(entries) == 1:
        # Same server written differently, for example localhost versus 127.0.0.1.
        return Server(url, entries[0].get("password"))
    sys.exit(f"Found the OpenCode server at {url}, but no service file in {state} describes it")


def canonical_directory(path):
    """Return the on-disk spelling of an existing directory.

    Makes the path absolute, removes `.` and `..`, and corrects the letter case
    of each component and of the drive letter, so one folder is always sent to
    the server with the same spelling. Different spellings would otherwise
    create separate projects on case-insensitive file systems (Windows, default
    macOS). Links, junctions and mapped drives are kept as written.
    """
    resolved = os.path.abspath(os.path.expanduser(path))
    if not os.path.isdir(resolved):
        sys.exit(f"--directory is not an existing folder: {path}")

    drive, rest = os.path.splitdrive(resolved)
    if len(drive) == 2 and drive[1] == ":":
        drive = drive.upper()
    current = drive + os.sep if drive else os.sep
    for part in [p for p in re.split(r"[\\/]+", rest) if p]:
        exact = os.path.join(current, part)
        try:
            names = os.listdir(current)
        except OSError:
            names = []
        if part not in names:
            matches = [n for n in names if n.lower() == part.lower()]
            if len(matches) == 1:
                exact = os.path.join(current, matches[0])
        current = exact
    return current
