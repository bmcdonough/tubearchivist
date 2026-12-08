#!/usr/bin/env python3
"""Sync bgutil-ytdlp-pot-provider client version with bgutil-provider server."""

from importlib.metadata import PackageNotFoundError, version
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request


PACKAGE_NAME = "bgutil-ytdlp-pot-provider"
MAX_RETRIES = 5
RETRY_DELAY_SECONDS = 2
REQUEST_TIMEOUT_SECONDS = 5


def get_server_version(base_url: str) -> str | None:
    """Poll <base_url>/ping and return the server version, or None on failure."""
    ping_url = f"{base_url.rstrip('/')}/ping"
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            with urllib.request.urlopen(ping_url, timeout=REQUEST_TIMEOUT_SECONDS) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                server_version = data.get("version")
                if server_version:
                    return str(server_version).strip()
                print(f"bgutil-sync: /ping response missing 'version': {data}")
                return None
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, OSError) as err:
            print(
                f"bgutil-sync: attempt {attempt}/{MAX_RETRIES} failed for {ping_url}: {err}"
            )
            if attempt < MAX_RETRIES:
                time.sleep(RETRY_DELAY_SECONDS)
    return None


def get_installed_version() -> str | None:
    """Return the currently installed bgutil-ytdlp-pot-provider version."""
    try:
        return version(PACKAGE_NAME)
    except PackageNotFoundError:
        return None


def main() -> int:
    """Check BGUTIL_BASE_URL and install matching client version if needed."""
    base_url = os.environ.get("BGUTIL_BASE_URL", "").strip()
    if not base_url:
        return 0

    print(f"bgutil-sync: checking server version at {base_url}")
    server_version = get_server_version(base_url)
    if not server_version:
        print("bgutil-sync: could not determine server version, skipping")
        return 0

    installed_version = get_installed_version()
    if installed_version == server_version:
        print(f"bgutil-sync: {PACKAGE_NAME}=={installed_version} already matches server")
        return 0

    print(
        f"bgutil-sync: version mismatch (installed={installed_version}, "
        f"server={server_version}), installing {PACKAGE_NAME}=={server_version}"
    )
    cmd = [
        sys.executable,
        "-m",
        "pip",
        "install",
        "--user",
        "--no-cache-dir",
        f"{PACKAGE_NAME}=={server_version}",
    ]
    result = subprocess.run(cmd, check=False)
    if result.returncode != 0:
        print(f"bgutil-sync: pip install failed with exit code {result.returncode}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
