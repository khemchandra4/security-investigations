"""Replay the synthetic console sign-ins using only the Python standard library."""
from collections import defaultdict
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path


def replay(events):
    failures = defaultdict(list)
    successes = []
    for event in events:
        if event["eventName"] != "ConsoleLogin":
            continue
        timestamp = datetime.fromisoformat(event["eventTime"].replace("Z", "+00:00"))
        timestamp = timestamp.astimezone(timezone.utc)
        window = timestamp.replace(minute=timestamp.minute // 5 * 5, second=0, microsecond=0)
        user = event["userIdentity"]["userName"]
        source = event["sourceIPAddress"]
        result = event["responseElements"]["ConsoleLogin"]
        if result == "Failure":
            failures[window].append((user, source))
        elif result == "Success":
            successes.append((timestamp, user, source))

    for window, attempts in sorted(failures.items()):
        if len(attempts) < 3:
            continue
        end = window + timedelta(minutes=5)
        users = sorted({user for user, _ in attempts})
        print(f"{window:%H:%M} UTC | {len(attempts)} failures | {', '.join(users)}")
        for timestamp, user, source in sorted(successes):
            if end <= timestamp < end + timedelta(minutes=5) and user in users:
                same = (user, source) in attempts
                print(f"  {timestamp:%H:%M:%S} UTC | {user} success | same source: {same}")


if __name__ == "__main__":
    with Path(__file__).with_name("console-login.jsonl").open(encoding="utf-8") as stream:
        replay(json.loads(line) for line in stream if line.strip())
