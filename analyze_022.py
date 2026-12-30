"""Analyze Experiment 022: full parity sweep of gemini/gemini-helium (low effort) vs DeepSeek V4 Flash."""
import json
import sqlite3
from pathlib import Path

from analyze_013 import CRITS as J_CRITS, PAPERS as J_PAPERS, load_human_means, pearson, spearman

E11_PAPERS = ["P2300R0", "P2392R0", "P0709R0", "P3045R0"]


def load_paper_arm(tmpl: str, pids):
    out = {r: {} for r in (1, 2, 3)}
    for r in (1, 2, 3):
        for pid in pids:
            out[r][pid] = json.loads(Path(tmpl.format(r=r, pid=pid)).read_text(encoding="utf-8"))[0]
    return out


def load_008_arm(folder: Path):
    out = {r: {} for r in (1, 2, 3)}
    for r in (1, 2, 3):
        for s in (1, 2, 3, 4):
            for entry in json.loads((folder / f"r{r}_s{s}.json").read_text(encoding="utf-8")):
                out[r][entry["id"]] = entry
    return out


def stats_block(data: dict, pids, crits):
    triage_u = check_u = check_tot = ex_vec = ex_sc = stable_pos = same_q = retries = subs = pos = pos_tot = 0
    for pid in pids:
        rows = [data[r][pid] for r in (1, 2, 3)]
        retries += sum(row.get("total_retries", 0) for row in rows)
        subs += sum(1 + len(row.get("points", [])) for row in rows)
        if len({(row["status"], row["track"]) for row in rows}) == 1:
            triage_u += 1
        if any(row["status"] == "not_proposal" for row in rows):
            continue
        bs = [row["bits"] for row in rows]
        cs = [row["raw_present_count"] for row in rows]
        if len(set(bs)) == 1:
            ex_vec += 1
        if len(set(cs)) == 1:
            ex_sc += 1
        for i in range(len(crits)):
            check_tot += 1
            if len({b[i] for b in bs}) == 1:
                check_u += 1
            for row in rows:
                pos_tot += 1
                if row["points"][i]["present"]:
                    pos += 1
            if all(b[i] == "1" for b in bs):
                stable_pos += 1
                if len({row["points"][i]["quote"] for row in rows}) == 1:
                    same_q += 1
    n_scored = check_tot // len(crits)
    return {
        "triage_u": triage_u, "n_docs": len(pids),
        "check_u": check_u, "check_tot": check_tot,
        "ex_vec": ex_vec, "ex_sc": ex_sc, "n_scored": n_scored,
        "same_q": same_q, "stable_pos": stable_pos,
        "retries": retries, "subs": subs,
        "pos": pos, "pos_tot": pos_tot,
    }


def cross_agree(a: dict, b: dict, pids, crits):
    ag = tot = 0
    diffs = []
    for pid in pids:
        if any(a[r][pid]["status"] == "not_proposal" for r in (1, 2, 3)):
            continue
        for i, cid in enumerate(crits):
            av = [int(a[r][pid]["points"][i]["present"]) for r in (1, 2, 3)]
            bv = [int(b[r][pid]["points"][i]["present"]) for r in (1, 2, 3)]
            am = 1 if sum(av) >= 2 else 0
            bm = 1 if sum(bv) >= 2 else 0
            tot += 1
            if am == bm:
                ag += 1
            else:
                diffs.append((pid, cid, av, bv))
    return ag, tot, diffs


def fmt(label, s):
    qp = 100 * s["same_q"] / max(1, s["stable_pos"])
    rp = 100 * s["check_u"] / max(1, s["check_tot"])
    retp = 100 * s["retries"] / max(1, s["subs"])
    posp = 100 * s["pos"] / max(1, s["pos_tot"])
    print(f"  {label:24s} | tri={s['triage_u']}/{s['n_docs']} | rep={s['check_u']}/{s['check_tot']} ({rp:.1f}%) | exV={s['ex_vec']}/{s['n_scored']} | exS={s['ex_sc']}/{s['n_scored']} | qStab={s['same_q']}/{s['stable_pos']} ({qp:.1f}%) | ret={s['retries']}/{s['subs']} ({retp:.1f}%) | pos={s['pos']}/{s['pos_tot']} ({posp:.1f}%)")


def human_corr(data: dict, human_totals: dict):
    means = [sum(data[r][p]["raw_present_count"] for r in (1, 2, 3)) / 3.0 for p in J_PAPERS]
    ys = [human_totals[p] for p in J_PAPERS]
    return pearson(means, ys), spearman(means, ys)


def journal_check(root: Path):
    print("\n=== 4. EXP 022 JOURNAL VERIFICATION (COMPLETED RUNS ONLY) ===")
    for sub in ("008_direct", "008_rag", "011_direct", "011_hybrid", "011_rag", "013_direct", "013_hybrid"):
        dbs = sorted((root / ".papers/runs/022_helium_low").glob(f"{sub}_*.sqlite"))
        ok = bad = pt = ct = rt = 0
        models = set()
        for db in dbs:
            con = sqlite3.connect(str(db))
            st, mod = con.execute("SELECT status, model FROM runs WHERE run_id=1").fetchone()
            models.add(mod)
            if st == "completed":
                ok += 1
                for (ans,) in con.execute("SELECT answer FROM records WHERE kind='answer' AND answer LIKE '%prompt_tokens%'").fetchall():
                    u = json.loads(ans).get("Ok", {}).get("metrics", {}).get("usage") or {}
                    pt += u.get("prompt_tokens", 0) or 0
                    ct += u.get("completion_tokens", 0) or 0
                    rt += u.get("reasoning_tokens", 0) or 0
            else:
                bad += 1
            con.close()
        print(f"  {sub:12s}: completed={ok} incomplete={bad} models={models} prompt={pt:,} comp={ct:,} reasoning={rt:,}")


def main():
    root = Path(__file__).resolve().parent
    _, human_totals = load_human_means(root / "2026-12-30-paperweight-ground-data.md")

    e8_pids = sorted(load_008_arm(root / "experiments/results/v2_direct")[1].keys())

    pairs = [
        ("008_direct", load_008_arm(root / "experiments/results/v2_direct"), load_008_arm(root / "experiments/results/022_helium_low/008_direct"), e8_pids),
        ("008_rag", load_008_arm(root / "experiments/results/v2_rag"), load_008_arm(root / "experiments/results/022_helium_low/008_rag"), e8_pids),
        ("011_direct", load_paper_arm(str(root / "experiments/results/011/direct/r{r}_{pid}.json"), E11_PAPERS), load_paper_arm(str(root / "experiments/results/022_helium_low/011_direct/r{r}_{pid}.json"), E11_PAPERS), E11_PAPERS),
        ("011_hybrid_dossier", load_paper_arm(str(root / "experiments/results/011/hybrid_dossier/r{r}_{pid}.json"), E11_PAPERS), load_paper_arm(str(root / "experiments/results/022_helium_low/011_hybrid_dossier/r{r}_{pid}.json"), E11_PAPERS), E11_PAPERS),
        ("011_rag", load_paper_arm(str(root / "experiments/results/011/rag/r{r}_{pid}.json"), E11_PAPERS), load_paper_arm(str(root / "experiments/results/022_helium_low/011_rag/r{r}_{pid}.json"), E11_PAPERS), E11_PAPERS),
        ("013_direct", load_paper_arm(str(root / "experiments/results/013/direct/r{r}_{pid}.json"), J_PAPERS), load_paper_arm(str(root / "experiments/results/022_helium_low/013_direct/r{r}_{pid}.json"), J_PAPERS), J_PAPERS),
        ("013_hybrid_dossier", load_paper_arm(str(root / "experiments/results/013/hybrid_dossier/r{r}_{pid}.json"), J_PAPERS), load_paper_arm(str(root / "experiments/results/022_helium_low/013_hybrid_dossier/r{r}_{pid}.json"), J_PAPERS), J_PAPERS),
    ]

    print("=== 1. FULL PARITY SWEEP: DEEPSEEK VS HELIUM LOW (ALL V2 DATASETS & MODES) ===")
    pooled_ds = {"triage_u": 0, "n_docs": 0, "check_u": 0, "check_tot": 0, "ex_vec": 0, "ex_sc": 0, "n_scored": 0, "same_q": 0, "stable_pos": 0, "retries": 0, "subs": 0, "pos": 0, "pos_tot": 0}
    pooled_he = dict(pooled_ds)
    pooled_dir_ds = dict(pooled_ds)
    pooled_dir_he = dict(pooled_ds)
    pooled_ag = pooled_tot = 0

    for name, ds, he, pids in pairs:
        sd = stats_block(ds, pids, J_CRITS)
        sh = stats_block(he, pids, J_CRITS)
        ag, tot, diffs = cross_agree(ds, he, pids, J_CRITS)
        print(f"\n[{name}] cross-model majority-vote agreement: {ag}/{tot} ({100*ag/tot:.1f}%)")
        fmt("  DeepSeek", sd)
        fmt("  Helium low", sh)
        if name.startswith("013_"):
            dr, drho = human_corr(ds, human_totals)
            hr, hrho = human_corr(he, human_totals)
            print(f"    human mean (diag): DeepSeek r={dr:.3f}/rho={drho:.3f} | Helium low r={hr:.3f}/rho={hrho:.3f}")
        if name in ("008_direct", "011_direct", "013_direct"):
            for k in pooled_dir_ds:
                pooled_dir_ds[k] += sd[k]
                pooled_dir_he[k] += sh[k]
            pooled_ag += ag
            pooled_tot += tot
        for k in pooled_ds:
            pooled_ds[k] += sd[k]
            pooled_he[k] += sh[k]
        if diffs:
            print(f"    diffs ({len(diffs)}): {[(p, c, a, b) for p, c, a, b in diffs[:10]]}{' ...' if len(diffs) > 10 else ''}")

    print("\n=== 2. POOLED DIRECT (ALL 28 SCORED PAPERS, 30 DOCS, 7.8-431 KB, 90 RUNS PER MODEL) ===")
    fmt("DeepSeek direct pooled", pooled_dir_ds)
    fmt("Helium low direct pooled", pooled_dir_he)
    print(f"  Cross-model majority-vote agreement (direct, 28 papers): {pooled_ag}/{pooled_tot} ({100*pooled_ag/pooled_tot:.1f}%)")

    print("\n=== 3. POOLED ALL MODES (008/011/013, 192 DOC RUNS PER MODEL) ===")
    fmt("DeepSeek all modes", pooled_ds)
    fmt("Helium low all modes", pooled_he)

    journal_check(root)


if __name__ == "__main__":
    main()
