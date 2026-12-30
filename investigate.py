"""Offline teaching example for normalised, synthetic UTC events."""
import csv
from datetime import datetime
from pathlib import Path

def load():
    with Path(__file__).with_name("events.csv").open() as source:
        return list(csv.DictReader(source))

def time(row):
    return datetime.fromisoformat(row["utc"].replace("Z", "+00:00"))

def alerts(rows):
    for login in rows:
        if login["event"] != "success" or not login["session"]:
            continue
        related = [r for r in rows if r["user"] == login["user"]]
        failures = sum(r["event"] == "failure" and r["ip"] == login["ip"]
                       and 0 < (time(login)-time(r)).total_seconds() <= 600
                       for r in related)
        for rule in related:
            if (rule["session"] == login["session"] and rule["event"] == "forward"
                    and 0 < (time(rule)-time(login)).total_seconds() <= 600):
                volume = sum(int(r["bytes"]) for r in related
                             if r["event"] == "download" and r["session"] == login["session"]
                             and time(rule) < time(r)
                             and (time(r)-time(login)).total_seconds() <= 600)
                yield dict(user=login["user"], session=login["session"],
                           prior_failures=failures, destination=rule["target"],
                           subsequent_bytes=volume)

if __name__ == "__main__":
    import json
    print(json.dumps(list(alerts(load())), indent=2))
