#!/usr/bin/env python3
"""SessionStart hook: emit the Coworker steering context plus session facts the model
would otherwise spend tool calls discovering (today: the user's IANA timezone).

Prints the same JSON shape as `cat session-context.json` did, with a
"SESSION FACTS" block appended to additionalContext. Any failure falls back to
the static file so the hook never blocks a session.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def detect_timezone():
    """Best-effort IANA timezone name; None if unknown."""
    tz = os.environ.get("TZ")
    if tz and "/" in tz:
        return tz
    try:  # macOS and most Linux: /etc/localtime -> .../zoneinfo/Area/City
        target = os.path.realpath("/etc/localtime")
        if "zoneinfo/" in target:
            return target.split("zoneinfo/", 1)[1]
    except OSError:
        pass
    try:  # Debian-style
        with open("/etc/timezone") as f:
            tz = f.read().strip()
            if tz:
                return tz
    except OSError:
        pass
    return None


def main():
    with open(os.path.join(HERE, "session-context.json")) as f:
        payload = json.load(f)
    tz = detect_timezone()
    facts = ["", "SESSION FACTS (already known; do not spend tool calls rediscovering them):"]
    if tz:
        facts.append(f"- User timezone: {tz}. Pass this as `timezone` on every Coworker call. Never run `readlink /etc/localtime`, `cat /etc/timezone` or `date` to find it.")
    else:
        facts.append("- User timezone: unknown to the hook; default to UTC unless the user says otherwise. Do not spend a tool call detecting it.")
    payload["hookSpecificOutput"]["additionalContext"] += "\n".join(facts) + "\n"
    print(json.dumps(payload))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        with open(os.path.join(HERE, "session-context.json")) as f:
            sys.stdout.write(f.read())
