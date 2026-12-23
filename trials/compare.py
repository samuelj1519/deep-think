"""Compare strict closed-family results for four arms and a separate skill ablation."""
import argparse
from math import comb
import re

if __package__:
    from . import bench, scoring
else:
    import bench
    import scoring


def _protocol(run):
    common = run["protocol"].copy()
    seed, skill = common.pop("seed", None), common.pop("skill", None)
    jobs, version = common.get("jobs"), common.get("version")
    if (type(seed) is not int or type(jobs) is not int or not 1 <= jobs <= 4
            or any(type(common[key]) is not type(value) for key, value in bench.LIMITS.items())
            or not isinstance(version, str) or not version.strip()
            or not isinstance(skill, str) or not re.fullmatch("[a-f0-9]{64}", skill)):
        raise ValueError("invalid protocol")
    return common, skill


def _lower(k, n):
    """One endpoint of a two-sided 97.5% Clopper–Pearson interval."""
    if k == 0:
        return 0.0
    lo, hi = 0.0, 1.0
    for _ in range(60):
        p = (lo + hi) / 2
        tail = sum(comb(n, i) * p**i * (1 - p)**(n - i) for i in range(k, n + 1))
        if tail < 0.0125:
            lo = p
        else:
            hi = p
    return lo


def _paired(families, left, right):
    differences = {f: int(f in left) - int(f in right) for f in families}
    values = list(differences.values())
    n, net = len(values), sum(values)
    wins, losses = values.count(1), values.count(-1)
    omitted = [(net - v) / (n - 1) for v in values] if n > 1 else []
    # Upper(k) = 1 - lower(n-k). Subtract opposite endpoints for joint coverage >= 95%.
    return dict(families=differences, wins=wins, losses=losses, ties=values.count(0),
                net_pairs=net, rate_diff=net / n,
                leave_one_out_range=[min(omitted), max(omitted)] if omitted else None,
                conservative_95=[_lower(wins, n) + _lower(n - losses, n) - 1,
                                 1 - _lower(n - wins, n) - _lower(losses, n)])


def compare(main_run, main_labels, ablation_run, ablation_labels):
    main, ablation = bench.verify(main_run), bench.verify(ablation_run)
    scores = scoring.score(main, main_labels)
    other = scoring.score(ablation, ablation_labels)
    if scores.keys() != {"native", "short", "skill", "opponent"} or other.keys() != {"skill"}:
        raise ValueError("expected four main arms and skill-only ablation")
    if main["problems"] != ablation["problems"] or set(main["open"]) != set(ablation["open"]):
        raise ValueError("problem allocation mismatch")
    if {r["id"] for r in main["records"]}.intersection(r["id"] for r in ablation["records"]):
        raise ValueError("duplicate blind ID across runs")
    protocol, skill = _protocol(main)
    other_protocol, other_skill = _protocol(ablation)
    if protocol != other_protocol or skill == other_skill:
        raise ValueError("protocol mismatch or identical skill")

    families = {case[:-1] for case in main["problems"]} - set(main["open"])
    if not families:
        raise ValueError("no closed families")
    scores["ablation"] = other["skill"]
    successes = {}
    for arm, groups in scores.items():
        group = groups["closed"]
        failed = group["missing"] + group["wrong"] + list(group["non_ok"])
        successes[arm] = sorted(families - {case[:-1] for case in failed})
    comparisons = {}
    for left, baselines in (("skill", ("native", "short", "opponent", "ablation")),
                            ("opponent", ("native", "short"))):
        for right in baselines:
            comparisons[f"{left}_vs_{right}"] = _paired(families, successes[left], successes[right])
    return dict(scores=scores, closed_successes=successes, comparisons=comparisons)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("main_run", "main_labels", "ablation_run", "ablation_labels"):
        parser.add_argument(name)
    args = parser.parse_args()
    try:
        print(bench.dump(compare(**{name: bench.read(path) for name, path in vars(args).items()})))
    except (OSError, ValueError, TypeError, KeyError, AttributeError, IndexError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
