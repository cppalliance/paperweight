"""Analyze Experiment 018: tightened future_evolution and early_design on DeepSeek V4 Flash vs Gemini Helium."""
import json
from pathlib import Path

from analyze_013 import CRITS, PAPERS, load_human_means, pearson, spearman


def load_arm(path_tmpl: str):
    out = {r: {} for r in (1, 2, 3)}
    for r in (1, 2, 3):
        for pid in PAPERS:
            out[r][pid] = json.loads(Path(path_tmpl.format(r=r, pid=pid)).read_text(encoding="utf-8"))[0]
    return out


def summarize(name: str, data: dict, human_totals: dict):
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
    q_pct = 100 * same_q / stable_pos if stable_pos else 0.0
    print(f"\n  {name:20s}: triage_u={triage_u}/10 | rep={check_u}/{check_tot} ({100*check_u/check_tot:.1f}%) | exact_vec={ex_vec}/10 | exact_score={ex_sc}/10 | quote_stab={same_q}/{stable_pos} ({q_pct:.1f}%) | retries={retries}/{subs} ({100*retries/subs:.1f}%)")
    print(f"    vs human mean (0-14): per-run r={run_rs}, rho={run_rhos} | mean r={mr:.3f}, rho={mrho:.3f}")
    for pid in PAPERS:
        rows = [data[r][pid] for r in (1, 2, 3)]
        print(f"    {pid:8s} (human={human_totals[pid]:5.2f}): {'/'.join(r['status'] for r in rows)} | scores={[r['raw_present_count'] for r in rows]} | bits={' / '.join(r['bits'] for r in rows)}")
    print("    per-criterion rep:", {c: f"{u}/{t}" for c, (u, t) in per_crit.items()})
    return {
        "triage_u": triage_u, "check_u": check_u, "check_tot": check_tot,
        "ex_vec": ex_vec, "ex_sc": ex_sc, "same_q": same_q, "stable_pos": stable_pos,
        "retries": retries, "subs": subs, "mr": mr, "mrho": mrho, "per_crit": per_crit,
    }


def cross_model(label: str, ds: dict, he: dict):
    print(f"\n=== {label}: CROSS-MODEL AGREEMENT (MAJORITY VOTE, DIAGNOSTIC) ===")
    agree = total = 0
    fe_agree = fe_total = 0
    exact_6 = []
    fe_idx = CRITS.index("future_evolution")
    for pid in PAPERS:
        d_bits = [ds[r][pid]["bits"] for r in (1, 2, 3)]
        h_bits = [he[r][pid]["bits"] for r in (1, 2, 3)]
        if len(set(d_bits + h_bits)) == 1:
            exact_6.append((pid, d_bits[0]))
        for i, cid in enumerate(CRITS):
            dv = [int(ds[r][pid]["points"][i]["present"]) for r in (1, 2, 3)]
            gv = [int(he[r][pid]["points"][i]["present"]) for r in (1, 2, 3)]
            dm = 1 if sum(dv) >= 2 else 0
            gm = 1 if sum(gv) >= 2 else 0
            total += 1
            if dm == gm:
                agree += 1
            if i == fe_idx:
                fe_total += 1
                if dm == gm:
                    fe_agree += 1
            if dm != gm or len(set(dv)) > 1 or len(set(gv)) > 1:
                dq = next((ds[r][pid]["points"][i]["quote"] for r in (1, 2, 3) if int(ds[r][pid]["points"][i]["present"]) == dm), "")
                gq = next((he[r][pid]["points"][i]["quote"] for r in (1, 2, 3) if int(he[r][pid]["points"][i]["present"]) == gm), "")
                tag = "MODEL-DIFF" if dm != gm else "split"
                print(f"  [{tag:10s}] {pid:8s} :: {cid:19s} | deepseek={dv} helium={gv}")
                if dm != gm:
                    print(f"               deepseek: {dq[:140]!r}")
                    print(f"               helium:   {gq[:140]!r}")
    print(f"  Cross-model majority-vote: {agree}/{total} ({100*agree/total:.1f}%) | future_evolution={fe_agree}/{fe_total} ({100*fe_agree/fe_total:.1f}%) | 6/6 exact papers={len(exact_6)}/10: {exact_6}")


def main():
    root = Path(__file__).resolve().parent
    _, human_totals = load_human_means(root / "2026-12-30-paperweight-ground-data.md")

    ds_013 = load_arm(str(root / "experiments/results/013/direct/r{r}_{pid}.json"))
    he_016 = load_arm(str(root / "experiments/results/016/r{r}_{pid}.json"))
    ds_018 = load_arm(str(root / "experiments/results/018_v2/deepseek/r{r}_{pid}.json"))
    he_018 = load_arm(str(root / "experiments/results/018_v2/helium/r{r}_{pid}.json"))

    print("=== 1. EXP 018 (TIGHTENED) VS BASELINES (EXP 013 DS, EXP 016 HELIUM) ===")
    summarize("exp013_deepseek", ds_013, human_totals)
    summarize("exp018_deepseek", ds_018, human_totals)
    summarize("exp016_helium", he_016, human_totals)
    summarize("exp018_helium", he_018, human_totals)

    print("\n=== 2. TARGETED CHECKS: FUTURE_EVOLUTION & EARLY_DESIGN ===")
    fe_idx = CRITS.index("future_evolution")
    targets = {"P2728R14": 1, "P3045R9": 1, "P3091R6": 0, "P3100R8": 0, "P2806R5": 0}
    for pid in PAPERS:
        d13 = [int(ds_013[r][pid]["points"][fe_idx]["present"]) for r in (1, 2, 3)]
        d18 = [int(ds_018[r][pid]["points"][fe_idx]["present"]) for r in (1, 2, 3)]
        h16 = [int(he_016[r][pid]["points"][fe_idx]["present"]) for r in (1, 2, 3)]
        h18 = [int(he_018[r][pid]["points"][fe_idx]["present"]) for r in (1, 2, 3)]
        tgt = f"target={targets[pid]}" if pid in targets else "         "
        print(f"  {pid:8s} {tgt} | DS 013={d13} -> 018={d18} | HE 016={h16} -> 018={h18}")
        if pid in targets:
            for lbl, arm in (("DS018", ds_018), ("HE018", he_018)):
                qs = [arm[r][pid]["points"][fe_idx]["quote"] for r in (1, 2, 3) if arm[r][pid]["points"][fe_idx]["present"]]
                if qs:
                    print(f"      {lbl} pos quote ({len(qs)}/3): {qs[0][:140]!r}")
    print("\n  Triage changes (P3045R9 & any non-unanimous / non-expected):")
    for pid in PAPERS:
        t13 = [ds_013[r][pid]["status"] for r in (1, 2, 3)]
        t18d = [ds_018[r][pid]["status"] for r in (1, 2, 3)]
        t16 = [he_016[r][pid]["status"] for r in (1, 2, 3)]
        t18h = [he_018[r][pid]["status"] for r in (1, 2, 3)]
        if pid == "P3045R9" or len(set(t13 + t18d + t16 + t18h)) > 1:
            print(f"    {pid:8s}: DS 013={t13} -> 018={t18d} | HE 016={t16} -> 018={t18h}")

    cross_model("EXP 013 DS vs EXP 016 HE", ds_013, he_016)
    cross_model("EXP 018 DS vs EXP 018 HE", ds_018, he_018)

    print("\n=== 3. WITHIN-MODEL SHIFT (BASELINE -> EXP 018, MAJORITY VOTE) ===")
    for label, old, new in (("deepseek (013 -> 018)", ds_013, ds_018), ("helium (016 -> 018)", he_016, he_018)):
        changed = 0
        print(f"  {label}:")
        for pid in PAPERS:
            for i, cid in enumerate(CRITS):
                ov = [int(old[r][pid]["points"][i]["present"]) for r in (1, 2, 3)]
                nv = [int(new[r][pid]["points"][i]["present"]) for r in (1, 2, 3)]
                om = 1 if sum(ov) >= 2 else 0
                nm = 1 if sum(nv) >= 2 else 0
                if om != nm:
                    changed += 1
                    print(f"    SHIFT {pid:8s} :: {cid:19s} | {ov} -> {nv}")
        print(f"    Total majority-vote shifts: {changed}/100")


if __name__ == "__main__":
    main()
