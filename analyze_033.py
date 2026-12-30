"""Analyze Experiment 033: RAG contradiction/context verifier vs full-paper direct verifier."""
import json
import sqlite3
from pathlib import Path


def main():
    root = Path(__file__).resolve().parent
    claims = json.loads((root / "experiments/033-claims.json").read_text(encoding="utf-8"))
    arms = ("astra_rag", "astra_direct", "helium_rag", "helium_direct")

    print("=== 1. EXP 033 VERDICT MATRIX (15 REAL CLAIMS, 6.5 KB - 431 KB) ===")
    for c in claims:
        tag = c["tag"]
        row = []
        for a in arms:
            d = json.loads((root / f"experiments/results/033_rag_verify/{a}/{tag}.json").read_text(encoding="utf-8"))
            row.append(f"{a}={d['verdict']}(r={d.get('retries',0)})")
        print(f"\n  {tag:22s} ({c['id']:7s} {c['bytes']//1024:3d}KB) | {' | '.join(row)}")
        print(f"    note: {c['note']}")
        for a in arms:
            d = json.loads((root / f"experiments/results/033_rag_verify/{a}/{tag}.json").read_text(encoding="utf-8"))
            if d["verdict"] != "holds":
                print(f"    [{a:13s}] {d['verdict']:12s}: {d['reason'][:140]}")
                print(f"                    quote: {d['evidence_quote'][:140]!r}")

    print("\n=== 2. TOKEN, RETRY, & DURATION TOTALS (15 CALLS PER ARM) ===")
    for label, pat in [
        ("astra_rag", ".papers/runs/033_rag_verify/astra_rag_*.sqlite"),
        ("astra_direct", ".papers/runs/033_rag_verify/astra_dir_*.sqlite"),
        ("helium_rag", ".papers/runs/033_rag_verify/he_rag_*.sqlite"),
        ("helium_direct", ".papers/runs/033_rag_verify/he_dir_*.sqlite"),
    ]:
        dbs = sorted(root.glob(pat))
        pt = ct = rt = ok = 0
        durs = []
        mods = set()
        for db in dbs:
            con = sqlite3.connect(str(db))
            s, e, st, mod = con.execute("SELECT started_at, ended_at, status, model FROM runs WHERE run_id=1").fetchone()
            mods.add(mod)
            if st == "completed":
                ok += 1
                if isinstance(s, (int, float)) and isinstance(e, (int, float)):
                    durs.append((e - s) / 1000.0)
                for (ans,) in con.execute("SELECT answer FROM records WHERE kind='answer' AND answer LIKE '%prompt_tokens%'").fetchall():
                    u = json.loads(ans).get("Ok", {}).get("metrics", {}).get("usage") or {}
                    pt += u.get("prompt_tokens", 0) or 0
                    ct += u.get("completion_tokens", 0) or 0
                    rt += u.get("reasoning_tokens", 0) or 0
            con.close()
        durs.sort()
        med = durs[len(durs) // 2] if durs else 0.0
        mx = durs[-1] if durs else 0.0
        print(f"  {label:14s}: ok={ok}/15 models={mods} prompt={pt:,} comp={ct:,} reason={rt:,} med/max={med:.1f}s/{mx:.1f}s")

    print("\n=== 3. VERDICT COUNTS PER ARM (OUT OF 15 CLAIMS) ===")
    for a in arms:
        cnt = {"holds": 0, "qualified": 0, "contradicted": 0, "misapplied": 0}
        ret = 0
        for c in claims:
            d = json.loads((root / f"experiments/results/033_rag_verify/{a}/{c['tag']}.json").read_text(encoding="utf-8"))
            cnt[d["verdict"]] += 1
            ret += d.get("retries", 0)
        print(f"  {a:14s}: {cnt} | retries={ret}/15")


if __name__ == "__main__":
    main()
