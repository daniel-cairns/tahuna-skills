#!/usr/bin/env python3
"""
List saved-login sites and usernames from browser stores and CSV exports, never passwords.
"""
import argparse
import csv
import json
import os
import shutil
import sqlite3
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlsplit

CHROMIUM_ROOTS = {
    "chrome": "Google/Chrome",
    "brave": "BraveSoftware/Brave-Browser",
    "edge": "Microsoft Edge",
    "arc": "Arc/User Data",
}
URL_COLUMNS = ("url", "website", "login_uri", "origin")
USERNAME_COLUMNS = ("username", "login_username", "email", "login")
STALE_AFTER = timedelta(days=365)


def app_support() -> Path:
    """
    macOS Application Support folder for the current user.
    """
    return Path.home() / "Library" / "Application Support"


def site_of(url: str) -> str:
    """
    Reduce a saved-login URL to a host, or an app package for Android entries.
    """
    if url.startswith("android://"):
        return "app:" + url.rsplit("@", 1)[-1].strip("/")
    host = urlsplit(url if "://" in url else "https://" + url).hostname or url
    return host.removeprefix("www.")


def chromium_time(value: int) -> str | None:
    """
    Convert Chromium's microseconds-since-1601 timestamp to an ISO date.
    """
    if not value:
        return None
    moment = datetime(1601, 1, 1, tzinfo=timezone.utc) + timedelta(microseconds=value)
    return moment.date().isoformat()


def read_chromium(browser: str) -> list[dict]:
    """
    Read site, username and usage columns from every profile of a Chromium browser.
    """
    rows = []
    root = app_support() / CHROMIUM_ROOTS[browser]
    for database in root.glob("*/Login Data"):
        with tempfile.TemporaryDirectory() as scratch:
            copy = Path(scratch) / "logins.sqlite"
            shutil.copy2(database, copy)
            connection = sqlite3.connect(f"file:{copy}?mode=ro", uri=True)
            try:
                query = "SELECT origin_url, username_value, times_used, date_last_used FROM logins"
                for url, username, times_used, last_used in connection.execute(query):
                    rows.append({
                        "site": site_of(url),
                        "username": username or None,
                        "source": f"{browser}:{database.parent.name}",
                        "times_used": times_used,
                        "last_used": chromium_time(last_used),
                    })
            finally:
                connection.close()
    return rows


def read_firefox() -> list[dict]:
    """
    Read hosts and usage from Firefox profiles; usernames there are encrypted and left unread.
    """
    rows = []
    for store in (app_support() / "Firefox" / "Profiles").glob("*/logins.json"):
        for login in json.loads(store.read_text()).get("logins", []):
            used = login.get("timeLastUsed")
            rows.append({
                "site": site_of(login.get("hostname", "")),
                "username": None,
                "source": f"firefox:{store.parent.name}",
                "times_used": login.get("timesUsed"),
                "last_used": datetime.fromtimestamp(used / 1000, timezone.utc).date().isoformat() if used else None,
            })
    return rows


def read_csv(path: Path) -> list[dict]:
    """
    Read only the URL, title and username columns of a password-manager CSV export.
    """
    rows = []
    with path.open(newline="", encoding="utf-8-sig") as handle:
        for record in csv.DictReader(handle):
            fields = {key.strip().lower(): value for key, value in record.items() if key}
            url = next((fields[name] for name in URL_COLUMNS if fields.get(name)), None)
            target = url or fields.get("title") or fields.get("name")
            if not target:
                continue
            rows.append({
                "site": site_of(target) if url else target,
                "username": next((fields[name] for name in USERNAME_COLUMNS if fields.get(name)), None),
                "source": f"csv:{path.name}",
                "times_used": None,
                "last_used": None,
            })
    return rows


def merge(rows: list[dict]) -> list[dict]:
    """
    Collapse rows into one entry per site with its usernames, sources and latest use.
    """
    cutoff = (datetime.now(timezone.utc) - STALE_AFTER).date().isoformat()
    sites: dict[str, dict] = {}
    for row in rows:
        entry = sites.setdefault(row["site"], {
            "site": row["site"], "usernames": [], "sources": [], "times_used": None, "last_used": None,
        })
        if row["username"] and row["username"] not in entry["usernames"]:
            entry["usernames"].append(row["username"])
        if row["source"] not in entry["sources"]:
            entry["sources"].append(row["source"])
        if row["times_used"] is not None:
            entry["times_used"] = (entry["times_used"] or 0) + row["times_used"]
        if row["last_used"] and (entry["last_used"] or "") < row["last_used"]:
            entry["last_used"] = row["last_used"]
    for entry in sites.values():
        if entry["last_used"] is None:
            entry["activity"] = "unknown"
        else:
            entry["activity"] = "stale" if entry["last_used"] < cutoff else "recent"
    return sorted(sites.values(), key=lambda entry: (entry["last_used"] or "", entry["site"]))


def main() -> None:
    """
    Collect the chosen sources and write the merged inventory as owner-only JSON.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--browser", action="append", default=[], choices=[*CHROMIUM_ROOTS, "firefox"])
    parser.add_argument("--csv", action="append", default=[], type=Path)
    parser.add_argument("--out", required=True, type=Path)
    arguments = parser.parse_args()

    rows = []
    for browser in arguments.browser:
        rows += read_firefox() if browser == "firefox" else read_chromium(browser)
    for path in arguments.csv:
        rows += read_csv(path)

    inventory = merge(rows)
    arguments.out.parent.mkdir(parents=True, exist_ok=True)
    descriptor = os.open(arguments.out, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(descriptor, "w") as handle:
        json.dump(inventory, handle, indent=2)
    stale = sum(entry["activity"] == "stale" for entry in inventory)
    unknown = sum(entry["activity"] == "unknown" for entry in inventory)
    print(f"{len(inventory)} sites written to {arguments.out} ({stale} stale, {unknown} activity unknown)")


if __name__ == "__main__":
    main()
