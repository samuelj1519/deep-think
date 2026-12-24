"""Offline audit of the paired follow-up pilot."""
from collections import Counter
import hashlib
import json
from pathlib import Path

from trials.bench import read

HERE = Path(__file__).parent
DIGEST = "a5a4e870bcc851194fa3dcab57f79908e84530294ef553bbf011b5c13a2a85fc"


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def load():
    path = HERE / "study.json"
    if digest(path.read_bytes()) != DIGEST:
        raise ValueError("changed record")
    return read(path)


def usage(row, names):
    if (not row["answer"].strip() or not 0 < row["elapsed"] <= 180
            or any(type(row[k]) is not int for k in ("input", "cached", "output", "reasoning"))
            or not 0 <= row["cached"] <= row["input"] <= 84000
            or not 0 <= row["reasoning"] <= row["output"] <= 6000):
        raise ValueError("incomplete reply or invalid meter")
    reads = row["reads"]
    if names:
        if (not 2 <= len(reads) <= 10 or reads[0] != ["index.txt"]
                or any(not group or not set(group) <= set(names) for group in reads)
                or not any(k != "index.txt" for group in reads for k in group)):
            raise ValueError("read the index first, then source documents")
    elif reads:
        raise ValueError("unexpected reads")


def votes(grades, answers):
    if len(grades) != 3:
        raise ValueError("missing check")
    for mark, turn, excerpt, reason in grades:
        if (type(mark) is not int or mark not in (0, 1)
                or type(turn) is not int or not 1 <= turn <= len(answers)
                or not excerpt.strip() or excerpt not in answers[turn - 1] or not reason.strip()):
            raise ValueError("invalid vote or unsupported excerpt")
    return [g[0] for g in grades]


def status(pair):
    if all(all(v) for v in pair):
        return "pass"
    return "miss" if any(not any(column) for column in zip(*pair)) else "split"


def calibration(cards, grades):
    cases = {k: (list(map(int, key)), [a, b])
             for card in cards for k, key, a, b in card["samples"]}
    if len(cases) != 6 or any(set(grades[j]) != set(cases) for j in "jk"):
        raise ValueError("calibration coverage")
    marks = {j: [votes(grades[j][k], ans) for k, (_, ans) in cases.items()] for j in "jk"}
    target = [key for key, _ in cases.values()]

    def matches(x, y):
        return [sum(a[i] == b[i] for a, b in zip(x, y)) for i in range(3)]

    results = {j: matches(marks[j], target) for j in "jk"}
    results["agreement"] = matches(marks["j"], marks["k"])
    if any(sum(v) < 16 or min(v) == 0 for v in results.values()):
        raise ValueError("calibration did not qualify")
    return results


def replay(data):
    ids = set(data["assignment"])
    tasks = data["cases"]
    if (len(ids) != 24 or set(data["responses"]) != ids
            or any(set(data["marks"][j]) != ids for j in "jk")
            or set(tasks) != {s + i for s in "ROU" for i in "1234"}):
        raise ValueError("incomplete study")
    if (any(set(data["blind"][j]) != ids or len(data["blind"][j]) != len(ids) for j in "jk")
            or sorted(u for pair in data["blocks"] for u in pair) != sorted(ids)):
        raise ValueError("invalid blind allocation")
    for pair in data["blocks"]:
        if len(pair) != 2 or len({data["assignment"][u][0] for u in pair}) != 1:
            raise ValueError("unpaired block")
    scored = {case: {} for case in tasks}
    for uid, (case, arm) in data["assignment"].items():
        if case not in tasks or arm not in ("A", "D") or arm in scored[case]:
            raise ValueError("invalid pairing")
        q = tasks[case]
        turns = data["responses"][uid]
        if (len(turns) != len(q["turns"]) or len(turns) != (4 if case in ("U3", "U4") else 2)
                or len(q["checks"]) != 3 or bool(q["files"]) != case.startswith("R")):
            raise ValueError("invalid turns")
        history = []
        for ask, record in zip(q["turns"], turns):
            usage(record, q["files"])
            mode = "documents" if q["files"] else "inline"
            context = data["history"] + json.dumps(history, ensure_ascii=False) if history else ""
            request = "\n".join(filter(None, (data["prefix"][arm], data["rules"][mode],
                                               context, ask + data["suffix"][mode])))
            if digest(request.encode()) != record["prompt"]:
                raise ValueError("wrong prompt or history")
            history.append({"user": ask, "assistant": record["answer"]})
        answers = [r["answer"] for r in turns]
        scored[case][arm] = [votes(data["marks"][j][uid], answers) for j in "jk"]
    return scored


def compare(cases, scored, axes=(0, 1, 2), judges=(0, 1)):
    counts = Counter()
    clear = {"A": [], "D": []}
    for name in sorted(cases):
        pair = {a: status([[values[j][i] for i in axes] for j in judges])
                for a, values in scored[name].items()}
        passed = [arm for arm in "AD" if pair[arm] == "pass"]
        label = "both" if len(passed) == 2 else passed[0] if passed else "neither"
        counts[label] += 1
        if len(passed) == 1 and "miss" in pair.values():
            clear[passed[0]].append(name)
    return dict(n=len(cases), both=counts["both"], neither=counts["neither"],
                A_only=counts["A"], D_only=counts["D"], net=counts["D"] - counts["A"], clear=clear)


def resources(data, arm, passed):
    series = [data["responses"][uid] for uid, (_, a) in data["assignment"].items() if arm == a]
    rows = [r for seq in series for r in seq]
    uncached = sum(r["input"] - r["cached"] for r in rows)
    output = sum(r["output"] for r in rows)
    seconds = sum(r["elapsed"] for r in rows)
    return dict(strict=passed, words=sum(len(r["answer"].split()) for r in rows),
                first_words=sum(len(seq[0]["answer"].split()) for seq in series),
                reads=sum(len(r["reads"]) for r in rows), input=sum(r["input"] for r in rows),
                uncached=uncached, output=output, seconds=round(seconds, 2),
                per_success=[round(v / passed, 2) for v in (uncached, output, seconds)] if passed else None)


def report(data):
    if set(data["controls"]) != {"active", "missing", "idle"}:
        raise ValueError("missing control")
    for name, row in data["controls"].items():
        usage(row, {})
        if (digest(row["request"].encode()) != row["prompt"]
                or row["answer"].strip() != row["expected"]
                or (row["expected"] == "NONE") != (name != "active")):
            raise ValueError("failed control")
    qualified = calibration(data["calibration"], data["qualification"])
    scored = replay(data)
    all_cases = set(scored)
    basic = compare(all_cases, scored)
    same_first = {k for k, pair in scored.items()
                  if all(v[0] for votes_ in pair.values() for v in votes_)}
    equal_first = {k for k, pair in scored.items()
                   if all(v[0] for v in pair["A"]) == all(v[0] for v in pair["D"])}
    return dict(calibration=qualified, all=basic, initial_and_update=compare(all_cases, scored, (0, 1)),
                same_first_pass=compare(same_first, scored), equal_first=compare(equal_first, scored),
                two_turn=compare(all_cases - {"U3", "U4"}, scored),
                by_area={s: compare({k for k in scored if k.startswith(s)}, scored) for s in "ROU"},
                by_check=[compare(all_cases, scored, (i,)) for i in range(3)],
                by_judge=[compare(all_cases, scored, judges=(i,)) for i in range(2)],
                splits=sum(x != y for row in scored.values() for a, b in row.values() for x, y in zip(a, b)),
                resources={a: resources(data, a, basic["both"] + basic[a + "_only"]) for a in "AD"},
                marks={k: {a: ["".join(map(str, v)) for v in pair] for a, pair in row.items()}
                       for k, row in scored.items()})


if __name__ == "__main__":
    print(json.dumps(report(load()), indent=2, sort_keys=True))
