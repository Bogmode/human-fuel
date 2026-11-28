# Human Fuel enrichment brief

Human Fuel is an evidence-graded nutrition reference (a БОГMODE build). You are enriching ONE category.

## Hard rules
1. Use WebSearch/WebFetch to find and OPEN every source. Every factual claim cites a real source you actually found, with PMID and/or DOI and a working URL (PubMed, PMC, Cochrane, journal, or official body). If you cannot find one, write "NO SOURCE FOUND". Never invent citations, authors, journals, years or numbers.
2. Source preference: Cochrane reviews > meta-analyses of RCTs > large RCTs > guidelines/position stands (WHO, Health Canada DRIs, NIH ODS fact sheets, EFSA, ISSN) > cohort studies. Record study type.
3. Mark industry_funded true when funding or author disclosures show industry ties (e.g. many ISSN position stand authors have supplement-industry ties — check and note).
4. Grade the claim, not the ingredient:
   - A Strong — multiple RCTs or meta-analysis, consistent, relevant doses
   - B Moderate — at least one good RCT, consistent smaller trials, or strong cohort data backed by trials
   - C Weak — observational only, small/short trials, or mixed results
   - D Unsupported — no meaningful human evidence, or good trials found no effect
   - Downgrade one step if evidence is industry-funded only or uses doses far above real-world intake.
5. Out of scope: prebiotics, resistant starch, fibre supplements, and any specific branded ingredient. Do not cover them.
6. Plain language, paraphrased in your own words. No quote longer than 15 words. Canadian spelling (fibre, favour).
7. Prefer Health Canada for official intakes where it exists; NIH ODS otherwise.

## Output
Write ONE JSON file (valid JSON, UTF-8) to the path you are given, with exactly this shape:
{
 "id":"kebab-case-id","name":"Display name","kind":"Supplement | Macronutrient | Micronutrient | Stimulant",
 "encyclopedia":{
  "what_it_is":"2–3 sentences","how_it_works":"2–3 sentences, plain language",
  "food_sources":["..."],
  "official_intake":[{"body":"Health Canada / NIH ODS / WHO / EFSA","value":"...","source":"key"}],
  "upper_limit":{"value":"... or 'None set'","source":"key"},
  "common_myths":[{"myth":"...","reality":"...","source":"key"}],
  "glossary":[{"term":"...","definition":"..."}]},
 "verdict":"1–2 sentence bottom line",
 "nums":[["Label","Value"],["Label","Value"],["Label","Value"]],
 "claims":[{"claim":"...","suggested_grade":"A|B|C|D","why":"1–2 sentences, cites what the evidence showed","sources":["key"]}],
 "flags":["interactions, at-risk groups, safety caveats"],
 "sources":[{"key":"short-key","citation":"Author AA et al. Title. Journal. Year;Vol(Issue):pages.","pmid":"","doi":"","url":"","study_type":"meta-analysis | RCT | cohort | guideline | review | fact sheet","industry_funded":false,"verified":true}],
 "open_questions":["..."],
 "confidence_notes":"anything you were unsure about"
}
Targets: 4–6 claims, 6–10 sources, 2–3 myths, 3–5 glossary terms. nums values short (≤18 chars). Quality over quantity.
"verified": true only if you opened the page and confirmed title/authors/year match.
