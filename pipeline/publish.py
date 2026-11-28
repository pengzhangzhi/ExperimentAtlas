"""Publish ExperimentAtlas from the shared knowledge records (Fig1-Atlas pipeline: c1_parse -> k1_read).

  python pipeline/publish.py [--know-dir knowledge_v1]
  -> data/index.jsonl (one line per experiment), data/papers/<paper>.json (all experiments of a paper), references/taxonomy.json
"""
import argparse, json, shutil
from pathlib import Path
from corpus import papers, knowledge, plots, ids, q, write_jsonl, CACHE, FIG1

ROOT = Path(__file__).resolve().parent.parent
TAX = "experiment.v1.json"


def embed_text(r):
    """the design, not the topic: pattern, question shape, abstracted design and falsifier"""
    return " ".join([r.get("own") or "", r.get("design") or "", r.get("falsifier") or ""])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--know-dir", default="knowledge_v1")
    ap.add_argument("--plot-dir", default="plots_v1")
    a = ap.parse_args()
    P = papers()
    tax = json.loads((FIG1 / "pipeline" / "taxonomy" / TAX).read_text())
    pat = tax["axes"]["pattern"]["labels"]
    rows, out = [], ROOT / "data" / "papers"
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    for pid in ids(a.know_dir):
        k = knowledge(pid, a.know_dir)
        if not k or "experiments" not in k:
            continue
        m = P[pid]
        crops = sorted(int(p.stem[3:]) for p in (CACHE / "corpus_figs" / pid).glob("fig*.webp")) if m["host"] else []
        pl = plots(pid, a.plot_dir) or {}
        exps = []
        for e in k["experiments"]:
            e = dict(e)
            e["result_quote"] = q(e.get("result_quote"))
            e["pattern"] = [x for x in (e.get("pattern") or []) if x][:2]
            exps.append(e)
            iv, dv = e.get("independent_variables") or [], e.get("dependent_variables") or []
            rows.append({"id": f"{pid}/{e['id']}", "paper": pid, "eid": e["id"], "title": m["title"], "venue": m["venue"], "tier": m["tier"],
                         "name": e.get("name"), "question": e.get("question"), "pattern": e["pattern"],
                         "family": sorted({pat[x]["family"] for x in e["pattern"] if x in pat}),
                         "claim_type": e.get("claim_type") or [], "controls": e.get("controls") or [], "evidence_form": e.get("evidence_form") or [],
                         "role": e.get("role"), "varies": "; ".join(iv)[:160], "measures": "; ".join(dv)[:160],
                         "design": e.get("design_template"), "falsifier": e.get("falsifier"), "own": e.get("experiment_in_own_words"),
                         "figures": e.get("figures") or [], "tables": e.get("tables") or [], "in_appendix": bool(e.get("in_appendix"))})
        rec = {k_: m.get(k_) for k_ in ("id", "title", "authors", "venue", "tier", "links", "fig1", "host")}
        rec.update(experiments=exps, fig_crops=crops, claims=[{"id": c["id"], "text": c.get("text"), "supported_by": c.get("supported_by")} for c in k.get("claims", [])],
                   story={"research_question": k.get("story", {}).get("research_question")},
                   n_panels=sum(len(f.get("panels", [])) for f in pl.get("figures", []) if f.get("is_data_figure")), n_experiments=len(exps),
                   annotation={"model": k["_meta"]["model"], "taxonomy": k["_meta"]["taxonomy"], "date": k["_meta"]["date"]})
        (out / f"{pid}.json").write_text(json.dumps(rec, ensure_ascii=False))
    write_jsonl(ROOT / "data" / "index.jsonl", rows)
    tax["axes"]["family"] = {"title": "Design family", "q": "Which group of designs", "multi": 2,
                             "labels": {k_: {"name": v} for k_, v in tax["families"].items()}}
    tax["axes"]["venue"] = {"title": "Venue", "q": "Where the paper was accepted", "multi": 1, "labels": {v: {"name": v} for v in sorted({r["venue"] for r in rows})}}
    (ROOT / "references").mkdir(exist_ok=True)
    (ROOT / "references" / "taxonomy.json").write_text(json.dumps(tax, ensure_ascii=False, indent=1))
    print(f"published {len(rows)} experiments from {len(set(r['paper'] for r in rows))} papers")


if __name__ == "__main__":
    main()
