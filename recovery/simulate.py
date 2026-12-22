"""Deterministic dependency-aware recovery model with bounded parallelism."""
import argparse
import json

def simulate(scenario):
    capacity = scenario["parallel_slots"]
    if type(capacity) is not int or capacity < 1:
        raise ValueError("Positive integer parallel_slots required")
    items = scenario["services"]
    services = {s["name"]: s for s in items}
    if len(services) != len(items):
        raise ValueError("Duplicate service")
    for s in items:
        for key in ("duration", "rto", "rpo"):
            if type(s[key]) is not int or s[key] < (1 if key == "duration" else 0):
                raise ValueError("Invalid " + key)
        age = s["backup_age"]
        if age is not None and (type(age) is not int or age < 0):
            raise ValueError("Invalid backup age")
        if set(s["depends_on"]) - services.keys():
            raise ValueError("Unknown dependency")
    pending = set(services)
    running = {}
    completed = {}
    blocked = {}
    now = 0
    while pending or running:
        for name in sorted(list(pending)):
            s = services[name]
            if any(d in blocked for d in s["depends_on"]):
                blocked[name] = "dependency unavailable"
                pending.remove(name)
            elif s["backup_age"] is None or s["integrity_verified"] is not True:
                blocked[name] = "recovery evidence unavailable"
                pending.remove(name)
        ready = sorted((n for n in pending if set(services[n]["depends_on"]) <= completed.keys()),
                       key=lambda n: (services[n]["rto"], n))
        for name in ready[:capacity-len(running)]:
            pending.remove(name)
            running[name] = (now, now + services[name]["duration"])
        if not running:
            if pending and any(any(d in blocked for d in services[n]["depends_on"]) for n in pending):
                continue
            for name in sorted(pending):
                blocked[name] = "cyclic or unresolved dependency"
            break
        now = min(end for start, end in running.values())
        for name, (start, end) in list(running.items()):
            if end == now:
                s = services[name]
                completed[name] = {"start": start, "finish": end, "rto_met": end <= s["rto"],
                                   "rpo_met": s["backup_age"] <= s["rpo"]}
                del running[name]
    return {"recovered": completed, "blocked": blocked,
            "objectives_met": not blocked and all(x["rto_met"] and x["rpo_met"] for x in completed.values())}

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("scenario")
    args = p.parse_args()
    with open(args.scenario) as f:
        print(json.dumps(simulate(json.load(f)), indent=2))
