#!/usr/bin/env python3
"""Print the experiments of one or more papers in full.   python3 scripts/show.py <paper id>[/e3] ... [--json]"""
import argparse, json, textwrap
from _data import load_paper

w = lambda s, i="    ": textwrap.fill(str(s or ""), 108, initial_indent=i, subsequent_indent=i)
j = lambda xs: "; ".join(map(str, xs or [])) or "not stated"


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("ids", nargs="+"); ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    for x in a.ids:
        pid, _, eid = x.partition("/")
        try:
            m = load_paper(pid)
        except Exception as e:
            print(f"== {x}: not found ({e})\n"); continue
        exps = [e for e in m["experiments"] if not eid or e["id"] == eid]
        if a.json:
            print(json.dumps(exps, ensure_ascii=False, indent=1)); continue
        L = m.get("links") or {}
        print(f"== {m['id']} | {m['venue']} | {m['title']}\n   {L.get('arxiv') or L.get('pdf')}")
        for e in exps:
            print(f"\n-- {m['id']}/{e['id']}: {e.get('name')}  [{e.get('role')}{', appendix' if e.get('in_appendix') else ''}; {e.get('where')}]")
            print(f"   pattern: {j(e.get('pattern'))} | tests: {j(e.get('claim_type'))} | shown as: {j(e.get('evidence_form'))}")
            print(f"   question: {e.get('question')}")
            print(f"   varies: {j(e.get('independent_variables'))}\n   measures: {j(e.get('dependent_variables'))}")
            print(f"   holds fixed: {j(e.get('controlled'))}\n   controls stated: {j(e.get('controls'))}")
            print(f"   baselines: {j(e.get('baselines'))}\n   datasets: {j(e.get('datasets'))}\n   replication: {e.get('replication')}")
            print("   result:"); print(w(e.get("result")))
            if e.get("result_quote"):
                print(w(f'quote: "{e["result_quote"]}"'))
            if e.get("limitations_stated"):
                print(f"   limitations stated: {j(e['limitations_stated'])}")
            print("   [atlas] design template:"); print(w(e.get("design_template")))
            print(f"   [atlas] falsifier: {e.get('falsifier')}")
            if e.get("threats"):
                print(f"   [atlas] possible confounders: {j(e['threats'])}")
            print(f"   evidence: figures {e.get('figures') or '-'} tables {e.get('tables') or '-'}")
        print()


if __name__ == "__main__":
    main()
