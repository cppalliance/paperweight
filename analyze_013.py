"""Analyze Experiment 013: direct vs hybrid_dossier on Joaquin's 10 legacy ground-truth papers."""
import csv
import json
import math
import re
from pathlib import Path

CRITS = [
    "problem",
    "quantitative_reach",
    "alternatives",
    "scope_restraint",
    "adoption_cost",
    "future_evolution",
    "benchmarks",
    "why_standard",
    "checkable_artifact",
    "field_experience",
]
PAPERS = [
    "P3045R9",
    "P2728R14",
    "P0260R20",
    "P1040R11",
    "P3091R6",
    "P2806R5",
    "P3100R8",
    "P2826R4",
    "P2287R6",
    "P2719R7",
]
ARMS = ["direct", "hybrid_dossier"]


def pearson(xs, ys):
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    num = sum((a - mx) * (b - my) for a, b in zip(xs, ys))
    dx = math.sqrt(sum((a - mx) ** 2 for a in xs))
    dy = math.sqrt(sum((b - my) ** 2 for b in ys))
    return num / (dx * dy) if dx and dy else None


def rankdata(vals):
    n = len(vals)
    order = sorted(range(n), key=lambda i: vals[i])
    ranks = [0.0] * n
    i = 0
    while i < n:
        j = i
        while j + 1 < n and vals[order[j + 1]] == vals[order[i]]:
            j += 1
        avg = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            ranks[order[k]] = avg
        i = j + 1
    return ranks


def spearman(xs, ys):
    return pearson(rankdata(xs), rankdata(ys))


def load_human_means(ground_md: Path):
    text = ground_md.read_text(encoding="utf-8")
    m = re.search(r"```csv\s*\n(paper,criterion,.*?)```", text, re.DOTALL)
    assert m, "CSV block missing"
    by_paper = {}
    totals = {}
    for row in csv.DictReader(m.group(1).strip().splitlines()):
        pid = row["paper"].upper()
        mean = float(row["mean"])
        by_paper.setdefault(pid, {})[row["criterion"]] = mean
        totals[pid] = totals.get(pid, 0.0) + mean
    return by_paper, totals


def main():
    root = Path(__file__).resolve().parent
    human_crit, human_totals = load_human_means(root / "2026-12-30-paperweight-ground-data.md")
    sizes = json.loads((root / "joaquin-10-hashes.json").read_text(encoding="utf-8"))

    data = {arm: {r: {} for r in (1, 2, 3)} for arm in ARMS}
    for arm in ARMS:
        for r in (1, 2, 3):
            for pid in PAPERS:
                rows = json.loads((root / f"experiments/results/013/{arm}/r{r}_{pid}.json").read_text(encoding="utf-8"))
                data[arm][r][pid] = rows[0]

    print("=== 1. ARM SUMMARY (JOAQUIN 10 PAPERS: 19-431 KB, 3 RUNS EACH) ===")
    for arm in ARMS:
        triage_u = check_u = check_tot = ex_vec = ex_sc = stable_pos = same_q = retries = subs = 0
        mean_totals = []
        run_rs, run_rhos = [], []
        per_crit_rep = {c: [0, 0] for c in CRITS}
        for r in (1, 2, 3):
            xs = [data[arm][r][p]["raw_present_count"] for p in PAPERS]
            ys = [human_totals[p] for p in PAPERS]
            run_rs.append(round(pearson(xs, ys), 3))
            run_rhos.append(round(spearman(xs, ys), 3))
        for pid in PAPERS:
            rows = [data[arm][r][pid] for r in (1, 2, 3)]
            retries += sum(row.get("total_retries", 0) for row in rows)
            subs += sum(1 + len(row.get("points", [])) for row in rows)
            if len({(row["status"], row["track"]) for row in rows}) == 1:
                triage_u += 1
            bs = [row["bits"] for row in rows]
            cs = [row["raw_present_count"] for row in rows]
            mean_totals.append(sum(cs) / 3.0)
            if len(set(bs)) == 1:
                ex_vec += 1
            if len(set(cs)) == 1:
                ex_sc += 1
            for i, cid in enumerate(CRITS):
                check_tot += 1
                per_crit_rep[cid][1] += 1
                if len({b[i] for b in bs}) == 1:
                    check_u += 1
                    per_crit_rep[cid][0] += 1
                if all(b[i] == "1" for b in bs):
                    stable_pos += 1
                    if len({row["points"][i]["quote"] for row in rows}) == 1:
                        same_q += 1
        mean_r = pearson(mean_totals, [human_totals[p] for p in PAPERS])
        mean_rho = spearman(mean_totals, [human_totals[p] for p in PAPERS])
        print(f"\n  {arm:15s}: triage_u={triage_u}/10 | rep={check_u}/{check_tot} ({100*check_u/check_tot:.1f}%) | exact_vec={ex_vec}/10 | exact_score={ex_sc}/10 | quote_stab={same_q}/{stable_pos} | retries={retries}/{subs} ({100*retries/max(1,subs):.1f}%)")
        print(f"    vs human mean (0-14): per-run r={run_rs}, rho={run_rhos} | mean r={mean_r:.3f}, rho={mean_rho:.3f}")
        for pid in PAPERS:
            rows = [data[arm][r][pid] for r in (1, 2, 3)]
            kb = sizes[pid]["bytes"] // 1024
            print(f"    {pid:8s} ({kb:3d} KB, human={human_totals[pid]:5.2f}): {'/'.join(r['status'] for r in rows)} | scores={[r['raw_present_count'] for r in rows]} | bits={' / '.join(r['bits'] for r in rows)}")
        print("    per-criterion rep:", {c: f"{u}/{t}" for c, (u, t) in per_crit_rep.items()})

    print("\n=== 2. CROSS-ARM DIFFERENCES (MAJORITY VOTE, DIAGNOSTIC ONLY) ===")
    for pid in PAPERS:
        for i, cid in enumerate(CRITS):
            d_votes = [int(data["direct"][r][pid]["points"][i]["present"]) for r in (1, 2, 3)]
            h_votes = [int(data["hybrid_dossier"][r][pid]["points"][i]["present"]) for r in (1, 2, 3)]
            dm = 1 if sum(d_votes) >= 2 else 0
            hm = 1 if sum(h_votes) >= 2 else 0
            if dm != hm or (len(set(d_votes)) > 1 or len(set(h_votes)) > 1):
                dq = next((data["direct"][r][pid]["points"][i]["quote"] for r in (1, 2, 3) if int(data["direct"][r][pid]["points"][i]["present"]) == dm), "")
                hq = next((data["hybrid_dossier"][r][pid]["points"][i]["quote"] for r in (1, 2, 3) if int(data["hybrid_dossier"][r][pid]["points"][i]["present"]) == hm), "")
                flag = "MAJ-DIFF" if dm != hm else "split"
                print(f"  [{flag:8s}] {pid:8s} :: {cid:19s} | direct={d_votes} hybrid={h_votes}")
                if dm != hm:
                    print(f"             direct q: {dq[:120]!r}")
                    print(f"             hybrid q: {hq[:120]!r}")

    print("\n=== 3. OVERLAPPING CHECK PAIRS VS HUMAN MEAN (PER PAPER, 3-RUN MEAN) ===")
    pairs = [
        ("problem", "motivation"),
        ("quantitative_reach", "audience"),
        ("alternatives", "prior_art"),
        ("why_standard", "vehicle"),
    ]
    for arm in ARMS:
        print(f"  {arm}:")
        for v2_c, h_c in pairs:
            idx = CRITS.index(v2_c)
            xs = [sum(int(data[arm][r][p]["points"][idx]["present"]) for r in (1, 2, 3)) / 3.0 for p in PAPERS]
            ys = [human_crit[p][h_c] for p in PAPERS]
            rval = pearson(xs, ys)
            print(f"    {v2_c:20s} vs {h_c:14s}: r={rval:.3f}" if rval is not None else f"    {v2_c:20s} vs {h_c:14s}: r=n/a (zero variance)")
        # Combine checkable_artifact + field_experience vs implementation
        i_art, i_fld = CRITS.index("checkable_artifact"), CRITS.index("field_experience")
        xs = [sum(int(data[arm][r][p]["points"][i_art]["present"]) + int(data[arm][r][p]["points"][i_fld]["present"]) for r in (1, 2, 3)) / 3.0 for p in PAPERS]
        ys = [human_crit[p]["implementation"] for p in PAPERS]
        print(f"    {'artifact+field':20s} vs {'implementation':14s}: r={pearson(xs, ys):.3f}")


if __name__ == "__main__":
    main()
