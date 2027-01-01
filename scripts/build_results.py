import json
import os
import sys
from datetime import datetime, timezone
from xml.etree import ElementTree


def outcome(case):
    if case.find("failure") is not None or case.find("error") is not None:
        return "failed"
    return "skipped" if case.find("skipped") is not None else "passed"


report, destination = sys.argv[1:]
tests = [
    {
        "name": case.attrib["name"],
        "file": case.attrib["classname"].replace(".", "/") + ".py",
        "seconds": float(case.attrib["time"]),
        "outcome": outcome(case),
    }
    for case in ElementTree.parse(report).iter("testcase")
]
results = {
    "finished": datetime.now(timezone.utc).isoformat(),
    "commit": os.environ.get("GITHUB_SHA", ""),
    "run": os.environ.get("GITHUB_RUN_ID", ""),
    "tests": tests,
}
with open(destination, "w") as output:
    json.dump(results, output)