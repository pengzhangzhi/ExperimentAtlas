// ExperimentAtlas: how accepted ML papers test their claims. Unit: one experiment.
const FIGS = "https://huggingface.co/datasets/fredzzp/atlas-figures/resolve/main/figs/";
const ATLAS = {
  key: "experiment", name: "ExperimentAtlas", repo: "https://github.com/pengzhangzhi/ExperimentAtlas",
  nav: [["browse", "./", "Experiments"], ["taxonomy", "taxonomy.html", "Design patterns"], ["use", "use.html", "Use it with an agent"]],
  facets: ["pattern", "claim_type", "controls", "evidence_form", "role", "family", "venue"],
  unit: ["experiment", "experiments"], pageSize: 40,
  searchHint: "Describe the claim you need to test",
  searchText: r => [r.title, r.name, r.question, r.design, r.falsifier, r.own, (r.pattern || []).map(a => label("pattern", a)).join(" ")].join(" "),
  rank: (a, b) => (b.controls?.length || 0) - (a.controls?.length || 0) || TIER[a.tier] - TIER[b.tier],
  prompt: `I need experiments that would convince a reviewer of my claim.
My claim and setting: {{your claim, method and setup, or a path to your draft}}

Use ExperimentAtlas: clone https://github.com/pengzhangzhi/ExperimentAtlas and follow its SKILL.md.
Find accepted papers that tested the same kind of claim, then give me a concrete experimental plan: designs, baselines,
controls, metrics, and the result that would prove me wrong.`,
  promptNote: `<a href="use.html">What the agent does with it</a>`,
  card: r => `<a class="entry" href="experiment.html?id=${encodeURIComponent(r.paper)}#${r.eid}">
    <span class="kicker">${esc((r.pattern || []).map(a => label("pattern", a)).join(" and "))}</span>
    <span class="q">${esc(r.question)}</span>
    <dl class="dz">${r.varies ? `<dt>Varies</dt><dd>${esc(r.varies)}</dd>` : ""}${r.measures ? `<dt>Measures</dt><dd>${esc(r.measures)}</dd>` : ""}
      ${(r.controls || []).length ? `<dt>Controls</dt><dd>${esc(r.controls.map(c => label("controls", c)).join(", "))}</dd>` : ""}</dl>
    <span class="src"><span class="ti">${esc(r.title)}</span>${esc(venueLine(r))}</span></a>`,
  detail(el, m, id) {
    document.title = `Experiments: ${m.title} · ExperimentAtlas`;
    const list = (xs) => (xs || []).length ? `<ul>${xs.map(x => `<li>${esc(x)}</li>`).join("")}</ul>` : `<p class="muted">not stated</p>`;
    const figs = e => (e.figures || []).map(n => m.host && m.fig_crops?.includes(n)
      ? `<a href="${SITE.plot}plot.html?id=${m.id}#f${n}"><span class="plate"><img loading="lazy" src="${FIGS}${m.id}/fig${n}.webp" alt="Figure ${n}"></span>Figure ${n}</a>` : "").join("");
    el.innerHTML = `<a class="back" href="./">All experiments</a>
      <h1>${esc(m.title)}</h1><p class="by">${esc((m.authors || []).join(", "))}. ${esc(venueLine(m))}.</p>
      ${m.story ? `<p class="lede" style="margin-top:16px">${esc(m.story.research_question)} <a href="${SITE.story}story.html?id=${m.id}">The paper's story</a></p>` : ""}
      <section class="exps">${(m.experiments || []).map(e => `<article class="exp" id="${e.id}">
        <span class="kicker">${(e.pattern || []).map(p => `<a href="./?pattern=${p}">${esc(label("pattern", p))}</a>`).join(" + ")} · ${esc(label("role", e.role))}${e.in_appendix ? " · appendix" : ""} · ${esc(e.where || "")}</span>
        <h3>${esc(e.name)}</h3>
        <p class="big" style="margin-top:8px">${esc(e.question)}</p>
        <div class="grid2"><dl class="kv2">
          <dt>Tests</dt><dd>${(e.claim_type || []).map(c => pill("claim_type", c)).join("")}</dd>
          <dt>Varies</dt><dd>${esc((e.independent_variables || []).join("; ") || "not stated")}</dd>
          <dt>Measures</dt><dd>${esc((e.dependent_variables || []).join("; ") || "not stated")}</dd>
          <dt>Holds fixed</dt><dd>${esc((e.controlled || []).join("; ") || "not stated")}</dd>
          <dt>Controls stated</dt><dd>${(e.controls || []).map(c => pill("controls", c)).join("") || "none stated"}</dd>
        </dl><dl class="kv2">
          <dt>Baselines</dt><dd>${esc((e.baselines || []).join(", ") || "not stated")}</dd>
          <dt>Datasets</dt><dd>${esc((e.datasets || []).join(", ") || "not stated")}</dd>
          <dt>Replication</dt><dd>${esc(e.replication || "not stated")}</dd>
          <dt>Shown as</dt><dd>${(e.evidence_form || []).map(c => pill("evidence_form", c)).join("")}</dd>
        </dl></div>
        <div class="field"><h2>Result</h2><p>${esc(e.result)}</p>${e.result_quote ? `<p>${quote({ text: e.result_quote, verified: true })}</p>` : ""}</div>
        ${(e.limitations_stated || []).length ? `<div class="field"><h2>Limitations the authors state</h2>${list(e.limitations_stated)}</div>` : ""}
        <div class="assess"><h4>Reusable design (written by the atlas, not the authors)</h4><p>${esc(e.design_template)}</p>
          <p><b>Would have refuted the claim:</b> ${esc(e.falsifier)}</p>
          ${(e.threats || []).length ? `<p><b>Possible confounders or missing controls:</b></p>${list(e.threats)}` : ""}</div>
        ${(e.figures || []).length || (e.tables || []).length ? `<p class="muted" style="margin-top:14px">Evidence in the paper: ${[...(e.figures || []).map(n => "Figure " + n), ...(e.tables || []).map(n => "Table " + n)].join(", ")}</p>` : ""}
        <div class="figs">${figs(e)}</div>
      </article>`).join("")}</section>
      <aside class="facts" style="margin-top:40px"><h2>Paper</h2><ul>${paperLinks(m.links)}</ul><h2>Elsewhere in the Atlas family</h2><ul>${familyLinks(m, "experiment")}</ul></aside>`;
    if (location.hash) document.getElementById(location.hash.slice(1))?.scrollIntoView();
  },
};
