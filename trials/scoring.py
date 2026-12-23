"""Blind projection and paired scoring of validated trial records."""

import math
import re


def _text(value):
    return isinstance(value, str) and bool(value.strip())


def validate_allocation(run):
    if not isinstance(run, dict):
        raise ValueError("run must be an object")
    problems, arms, records = run.get("problems"), run.get("arms"), run.get("records")
    if not isinstance(problems, dict) or not problems:
        raise ValueError("missing problem allocation")
    for case, prompt in problems.items():
        if not _text(case) or not re.fullmatch(r"[a-z]+[0-9]+[ab]", case) or not _text(prompt):
            raise ValueError("invalid case ID or prompt")
    families = {case[:-1] for case in problems}
    if len(problems) != 2 * len(families):
        raise ValueError("every family must include variants a and b")
    opened = run.get("open")
    for names in (arms, opened):
        if not isinstance(names, list) or not all(map(_text, names)) or len(names) != len(set(names)):
            raise ValueError("arm names and open families must be lists of unique names")
    if not arms or not set(opened) <= families or not isinstance(records, list):
        raise ValueError("missing allocation, arm or corresponding open family")


def _index(run):
    validate_allocation(run)
    problems, arms, records = run["problems"], run["arms"], run["records"]
    if not records:
        raise ValueError("no observations")
    by_case, ids = {}, set()
    for row in records:
        if not isinstance(row, dict):
            raise ValueError("record must be an object")
        arm, case, uid = row.get("arm"), row.get("case"), row.get("id")
        if arm not in arms or not _text(case) or case not in problems or not _text(uid):
            raise ValueError("record outside allocation or missing ID")
        if (arm, case) in by_case or uid in ids:
            raise ValueError("duplicate arm and case or duplicate ID")
        if not isinstance(row.get("answer"), str) or row.get("status") not in (
            "ok", "error", "timeout", "over_budget", "violation", "unknown",
        ):
            raise ValueError("invalid response or status")
        ids.add(uid)
        by_case[arm, case] = row
    return by_case


def blind(run: dict) -> dict:
    rows = sorted(_index(run).values(), key=lambda row: row["id"])
    return {row["id"]: {"case": row["case"], "answer": row["answer"]} for row in rows}


def _costs(rows, successes):
    inputs, seconds, intervals = [], [], []
    for row in rows.values():
        total, cached, elapsed = row.get("input"), row.get("cached"), row.get("seconds")
        for value in (total, cached, row.get("output")):
            if value is not None and (type(value) is not int or value < 0):
                raise ValueError("usage must be a nonnegative integer")
        if total is not None and cached is not None:
            if total < cached:
                raise ValueError("cached input exceeds total input")
            inputs.append(total - cached)
        start = row.get("started")
        for value in (start, elapsed):
            if value is not None and (type(value) not in (int, float) or not math.isfinite(value) or value < 0):
                raise ValueError("start and duration must be finite and nonnegative")
        if elapsed is not None:
            seconds.append(elapsed)
            if start is not None:
                intervals.append((start, start + elapsed))
    uncached = sum(inputs) if rows and len(inputs) == len(rows) else None
    attempts = sum(seconds) if rows and len(seconds) == len(rows) else None
    wall = None
    if rows and len(intervals) == len(rows):
        wall = edge = 0
        for start, end in sorted(intervals):
            wall += max(0, end - max(start, edge))
            edge = max(edge, end)
    return {
        "uncached_input": uncached,
        "attempt_seconds": attempts,
        "wall_seconds": wall,
        "input_per_success": uncached / successes if successes and uncached is not None else None,
        "attempt_seconds_per_success": attempts / successes if successes and attempts is not None else None,
        "wall_seconds_per_success": wall / successes if successes and wall is not None else None,
    }


def _summarize(cases, rows, labels):
    answered = {case for case, row in rows.items() if row["answer"].strip()}
    judged = {case: labels[rows[case]["id"]]["pass"] for case in answered if rows[case]["id"] in labels}
    accepted = {case for case, passed in judged.items() if passed}
    non_ok = {case: row["status"] for case, row in rows.items() if row["status"] != "ok"}
    pairs = len(cases) // 2

    def paired(passed):
        return sum(case.endswith("a") and case[:-1] + "b" in passed for case in passed)

    raw = paired(accepted)
    strict = paired(accepted - non_ok.keys())
    return {
        "pairs": pairs,
        "strict": strict,
        "strict_rate": strict / pairs if pairs else None,
        "raw_pairs": raw,
        "raw_pair_rate": raw / pairs if pairs else None,
        "answered": len(answered),
        "raw_pass": len(accepted),
        "raw_rate": len(accepted) / len(answered) if answered else None,
        "missing": sorted(cases - judged.keys()),
        "wrong": sorted(judged.keys() - accepted),
        "non_ok": non_ok,
        **_costs(rows, strict),
    }


def score(run: dict, labels: dict) -> dict:
    by_case = _index(run)
    if not isinstance(labels, dict) or labels.keys() - {row["id"] for row in by_case.values()}:
        raise ValueError("judgments must reference IDs in this run")
    for label in labels.values():
        if (not isinstance(label, dict) or label.keys() != {"pass", "reason"}
                or type(label["pass"]) is not bool or not _text(label["reason"])):
            raise ValueError("a judgment requires a boolean pass and nonempty reason")
    opened = {case for case in run["problems"] if case[:-1] in run["open"]}
    groups = {"closed": run["problems"].keys() - opened, "open": opened}
    report = {}
    for arm in run["arms"]:
        report[arm] = {}
        for name, cases in groups.items():
            rows = {case: by_case[arm, case] for case in sorted(cases) if (arm, case) in by_case}
            report[arm][name] = _summarize(cases, rows, labels)
    return report
