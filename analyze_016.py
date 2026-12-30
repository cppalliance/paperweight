"""Analyze Experiment 016: gemini/gemini-helium vs runpod/deepseek-v4-flash (direct) on Joaquin's 10 papers."""
import json
from pathlib import Path

from analyze_013 import CRITS, PAPERS, load_human_means, pearson, spearman


def load_arm(path_tmpl: str):
    out = {r: {} for r in (1, 2, 3)}
    for r in (1, 2, 3):
        for pid in PAPERS:
            out[r][pid] = json.loads(Path(path_tmpl.format(r=r, pid=pid)).read_text(encoding="utf-8"))[0]
    return out


def main():
    root = Path(__file__).resolve().parent
    human_crit, human_totals = load_human_means(root / "2026-12-30-paperweight-ground-data.md")
    arms = {
        "deepseek_v4_flash": load_arm(str(root / "experiments/results/013/direct/r{r}_{pid}.json")),
        "gemini_helium": load_arm(str(root / "experiments/results/016/r{r}_{pid}.json")),
    }

    print("=== 1. MODEL COMPARISON (DIRECT MODE, JOAQUIN 10 PAPERS, 3 RUNS EACH) ===")
    for name, data in arms.items():
        triage_u = check_u = check_tot = ex_vec = ex_sc = stable_pos = same_q = retries = subs = 0
        per_crit = {c: [0, 0] for c in CRITS}
        mean_totals = []
        run_rs, run_rhos = [], []
        for r in (1, 2, 3):
            xs = [data[r][p]["raw_present_count"] for p in PAPERS]
            ys = [human_totals[p] for p in PAPERS]
            run_rs.append(round(pearson(xs, ys), 3))
            run_rhos.append(round(spearman(xs, ys), 3))
        for pid in PAPERS:
            rows = [data[r][pid] for r in (1, 2, 3)]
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
                per_crit[cid][1] += 1
                if len({b[i] for b in bs}) == 1:
                    check_u += 1
                    per_crit[cid][0] += 1
                if all(b[i] == "1" for b in bs):
                    stable_pos += 1
                    if len({row["points"][i]["quote"] for row in rows}) == 1:
                        same_q += 1
        mr = pearson(mean_totals, [human_totals[p] for p in PAPERS])
        mrho = spearman(mean_totals, [human_totals[p] for p in PAPERS])
        print(f"\n  {name:18s}: triage_u={triage_u}/10 | rep={check_u}/{check_tot} ({100*check_u/check_tot:.1f}%) | exact_vec={ex_vec}/10 | exact_score={ex_sc}/10 | quote_stab={same_q}/{stable_pos} | retries={retries}/{subs} ({100*retries/subs:.1f}%)")
        print(f"    vs human mean (0-14): per-run r={run_rs}, rho={run_rhos} | mean r={mr:.3f}, rho={mrho:.3f}")
        for pid in PAPERS:
            rows = [data[r][pid] for r in (1, 2, 3)]
            print(f"    {pid:8s} (human={human_totals[pid]:5.2f}): {'/'.join(r['status'] for r in rows)} | scores={[r['raw_present_count'] for r in rows]} | bits={' / '.join(r['bits'] for r in rows)}")
        print("    per-criterion rep:", {c: f"{u}/{t}" for c, (u, t) in per_crit.items()})

    print("\n=== 2. MODEL-TO-MODEL AGREEMENT & DIFFERENCES (MAJORITY VOTE, DIAGNOSTIC ONLY) ===")
    agree = total = 0
    for pid in PAPERS:
        for i, cid in enumerate(CRITS):
            dv = [int(arms["deepseek_v4_flash"][r][pid]["points"][i]["present"]) for r in (1, 2, 3)]
            gv = [int(arms["gemini_helium"][r][pid]["points"][i]["present"]) for r in (1, 2, 3)]
            dm = 1 if sum(dv) >= 2 else 0
            gm = 1 if sum(gv) >= 2 else 0
            total += 1
            if dm == gm:
                agree += 1
            if dm != gm or len(set(dv)) > 1 or len(set(gv)) > 1:
                dq = next((arms["deepseek_v4_flash"][r][pid]["points"][i]["quote"] for r in (1, 2, 3) if int(arms["deepseek_v4_flash"][r][pid]["points"][i]["present"]) == dm), "")
                gq = next((arms["gemini_helium"][r][pid]["points"][i]["quote"] for r in (1, 2, 3) if int(arms["gemini_helium"][r][pid]["points"][i]["present"]) == gm), "")
                tag = "MODEL-DIFF" if dm != gm else "split"
                print(f"  [{tag:10s}] {pid:8s} :: {cid:19s} | deepseek={dv} helium={gv}")
                if dm != gm:
                    print(f"               deepseek: {dq[:115]!r}")
                    print(f"               helium:   {gq[:115]!r}")
    print(f"\nMajority-vote cross-model agreement: {agree}/{total} ({100*agree/total:.1f}%)")


if __name__ == "__main__":
    main()
