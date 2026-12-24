"""Recompute this study from its sealed inputs and independent judgments offline."""
from collections import Counter
import hashlib
import json
from pathlib import Path
from random import Random

from trials.bench import read

ROOT = Path(__file__).parent
DIGEST = "bdd36d8a94eba4336ebfc38b894eb0b7745788aebddd23da034709a39712f4ca"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def load():
    path = ROOT / "study.json"
    if digest(path.read_bytes()) != DIGEST:
        raise ValueError("study changed")
    return read(path)


def content(answer):
    return tuple(answer[j][0] for j in "jk")


def votes(answer):
    scores = content(answer)
    if len(answer["answer"].split()) > 140:
        return tuple(min(v, 1) for v in scores)
    return scores


def compare(left, right):
    if left == right:
        return "tie"
    if min(left) < 2 and min(right) < 2:
        return "neither"
    if min(left) >= 2 and all(a > b for a, b in zip(left, right)):
        return "win"
    if min(right) >= 2 and all(a < b for a, b in zip(left, right)):
        return "loss"
    return "contested"


def validate(data):
    tasks = data["tasks"]
    expected = {(c + n, 1) for c in "ROLDP" for n in "12345678"}
    expected.update((c + "2", i) for c in "ROLDP" for i in (2, 3))
    if set(tasks) != {q for q, _ in expected}:
        raise ValueError("wrong tasks")
    seen = set()
    for arm, skill in data["texts"].items():
        if digest(skill.encode()) != data["skills"][arm]:
            raise ValueError("changed skill")
    if set(data["texts"]) != set("CDE"):
        raise ValueError("missing skill")
    for row, plan in zip(data["rows"], data["schedule"], strict=True):
        key = (row["id"], row["repeat"])
        if key != (plan["id"], plan["repeat"]) or key not in expected:
            raise ValueError("duplicate or unassigned task")
        expected.remove(key)
        phase = "valid" if key[0][-1] in "48" else "main" if key[1] == 1 else "repeat"
        arms = "BDE" if phase == "valid" else "ABCD"
        if row["phase"] != phase or set(row["answers"]) != set(arms):
            raise ValueError("wrong treatments")
        ids = set(plan["map"].values())
        if (set(plan["map"]) != set(arms) or sorted(plan["order"]) != list(arms)
                or any(sorted(plan["blind"][j]) != sorted(ids) for j in "jk")):
            raise ValueError("wrong allocation")
        for arm, answer in row["answers"].items():
            if answer["uid"] != plan["map"][arm]:
                raise ValueError("wrong pairing")
            text = tasks[key[0]]["ask"]
            prefix = {"A": "", "B": data["short"]}.get(arm, "$deep-think")
            prompt = "\n".join(filter(None, (prefix, data["rule"], text, data["limit"])))
            if (not answer["answer"].strip() or answer["uid"] in seen
                    or digest(prompt.encode()) != answer["prompt"] or answer["reads"]):
                raise ValueError("missing answer, duplicate ID or wrong prompt")
            seen.add(answer["uid"])
            if (any(type(answer[k]) is not int for k in ("input", "cached", "output", "reasoning"))
                    or not 0 <= answer["cached"] <= answer["input"] <= 42000
                    or not 0 <= answer["reasoning"] <= answer["output"] <= 6000
                    or not 0 < answer["elapsed"] <= 180):
                raise ValueError("invalid usage")
            for judge in "jk":
                score, reason = answer[judge]
                if type(score) is not int or score not in range(4) or not reason.strip():
                    raise ValueError("invalid judgment")
    if expected:
        raise ValueError("missing observations")


def summarize(rows, arm):
    items = [r["answers"][arm] for r in rows]
    passed = sum(min(votes(v)) >= 2 for v in items)
    uncached = sum(v["input"] - v["cached"] for v in items)
    output = sum(v["output"] for v in items)
    seconds = sum(v["elapsed"] for v in items)
    return dict(n=len(items), strict=passed, adequate=sum(min(content(v)) >= 2 for v in items),
                serious_flags=sum(0 in votes(v) for v in items),
                over_length=sum(len(v["answer"].split()) > 140 for v in items),
                words=sum(len(v["answer"].split()) for v in items),
                input=sum(v["input"] for v in items), uncached=uncached, output=output,
                seconds=round(seconds, 2),
                per_success=[round(x / passed, 2) for x in (uncached, output, seconds)] if passed else None)


def paired(rows, left, right):
    groups = {c: [] for c in "ROLDP"}
    labels = Counter()
    uncapped = Counter()
    words = [0, 0]
    individual = [0, 0]
    for row in rows:
        a, b = (row["answers"][arm] for arm in (left, right))
        uncapped[compare(content(a), content(b))] += 1
        x, y = votes(a), votes(b)
        label = compare(x, y)
        labels[label] += 1
        groups[row["id"][0]].append({"win": 1, "loss": -1}.get(label, 0))
        for i in range(2):
            individual[i] += int(x[i] >= 2 and x[i] > y[i]) - int(y[i] >= 2 and y[i] > x[i])
        if label == "tie":
            words[0] += len(a["answer"].split())
            words[1] += len(b["answer"].split())
    rng = Random(47601)
    boot = sorted(sum(sum(rng.choices(g, k=len(g))) for g in groups.values()) for _ in range(5000))
    return dict(labels=dict(labels), uncapped=dict(uncapped), n=len(rows),
                net=labels["win"] - labels["loss"],
                judge_net=individual, words_on_ties=words,
                by_group={k: [v.count(1), v.count(-1), len(v)] for k, v in groups.items()},
                bootstrap_net_count=[boot[125], boot[4874]])


def report(data):
    validate(data)
    result = {}
    for phase, arms in (("main", "ABCD"), ("repeat", "ABCD"), ("valid", "BDE")):
        rows = [r for r in data["rows"] if r["phase"] == phase]
        result[phase] = {a: summarize(rows, a) for a in arms}
        if phase != "repeat":
            for pair in (["DB", "DA", "DC", "BA", "CB"] if phase == "main" else ["ED", "EB", "DB"]):
                result[phase][pair] = paired(rows, *pair)
    result["all_three"] = {a: sum(all(min(votes(row["answers"][a])) >= 2
                                      for row in data["rows"] if row["id"] == c + "2")
                                  for c in "ROLDP") for a in "ABCD"}
    return result


if __name__ == "__main__":
    print(json.dumps(report(load()), indent=2, sort_keys=True))
