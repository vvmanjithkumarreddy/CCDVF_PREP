LOG = """09:12 Refactored proposal sidebar
10:45 Kickoff meeting with stakeholders
15:30 Waiting on legal review of MSA"""


def parse_log(log):
    """Turn 'HH:MM text' lines into (time, text) pairs."""
    entries = []
    for line in log.splitlines():
        time, text = line.split(" ")[:2]
        entries.append((time, text))
    return entries


def blockers(entries):
    """Return entries that are waiting on something."""
    return [e for e in entries if "waiting" in e[1]]


print(blockers(parse_log(LOG)))