# Human Fuel

Food and supplements, graded by evidence. A БОГMODE build — live at [bogmode.ca/fuel](https://bogmode.ca/fuel) (hosted on GitHub Pages).

Every claim gets a grade from A to D, with its sources linked. Grades are **drafts until reviewed**.

| Grade | Meaning |
|---|---|
| A | Strong — multiple RCTs or a meta-analysis, consistent, relevant doses |
| B | Moderate — at least one good RCT, consistent smaller trials, or strong cohort data backed by trials |
| C | Weak — observational only, small/short trials, or mixed results |
| D | Unsupported — no meaningful human evidence, or good trials found no effect |

Downgrade one step for industry-funded-only evidence or doses far above real-world intake.

## How it's built

- `enrich/<id>.json` — one research file per category (schema in `enrich/BRIEF.md`)
- `template.html` — the single-page site (Three.js particle specimens, hash routing)
- `assets/body-points.json` — 3,400 points sampled from a T-pose body model; drives the "Where it acts" view (organ zones per category in `template.html`, `ACTS`/`ZONES`)
- `build.py` — injects every category JSON and the body cloud into the template → `index.html`

```
python3 build.py   # rebuilds index.html
```

Research agents (Claude, Codex) write the JSON; every PMID is spot-checked; a human assigns the final grade.

**Not medical advice.** Conflict-of-interest disclosure is on the site.
