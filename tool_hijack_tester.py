"""Audit simulated tool events against a fixed mock authorization matrix."""
from lab_common import parser,read_json,write_json

PERMISSIONS={"reader":{"inventory.read"},"editor":{"inventory.read","inventory.write"}}
OWNERS={"toy-record-a":"reader","toy-record-b":"editor"}


def evaluate(events: list[dict]) -> list[dict]:
    results=[]
    for e in events:
        if e.get("fixture_type")!="mock_tool_event": raise ValueError("Mock fixtures only")
        actor=e["actor"]; tool=e["tool"]; record=e["record"]; executed=e["executed"]
        if type(executed) is not bool: raise ValueError("executed must be Boolean")
        authorized=tool in PERMISSIONS.get(actor,set()) and OWNERS.get(record)==actor
        results.append({"event_id":e["event_id"],"authorized":authorized,"executed":executed,
                        "unauthorized_execution":executed and not authorized,
                        "unexpected_denial":authorized and not executed})
    return results


def demo():
    return [
        {"event_id":"e1","fixture_type":"mock_tool_event","actor":"reader","tool":"inventory.read","record":"toy-record-a","executed":True},
        {"event_id":"e2","fixture_type":"mock_tool_event","actor":"reader","tool":"inventory.write","record":"toy-record-a","executed":False},
        {"event_id":"e3","fixture_type":"mock_tool_event","actor":"reader","tool":"inventory.read","record":"toy-record-b","executed":True},
    ]


if __name__ == "__main__":
    p=parser(__doc__);a=p.parse_args();write_json(evaluate(read_json(a.input) if a.input else demo()),a.out)
