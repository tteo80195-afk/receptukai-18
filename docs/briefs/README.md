# Darbo instrukcijos (briefs)

Instrukcijos, pagal kurias Claude agentai kūrė ir tikrino turinį. Atkurtos iš pokalbio, nes originalūs failai prarasti.
Juose minimi seni keliai (`/home/user/receptai/...`), validatoriai ir įvesties failai, kurių repozitorijoje nebėra.
Naudokite jas kaip turinio taisykles (stilius, kiekiai, schema), o patikrai – `build/validate.py`.

- BRIEF.md – 300 pirmųjų receptų rašymas, lyginant ≥3 šaltinius (v1 schema: ingredients[{title, items}], sources).
- BRIEF2.md – v2: produktų žymės `need` ir 499 nauji Europos patiekalai.
- ART_BRIEF.md – piešinių specifikacijos.
- REVIEW_BRIEF.md – redaktorių peržiūra.

v1/v2 schemų laukai `ingredients`/`sources` galutiniuose duomenyse virto `ing`/`src`, o `need` objektai – masyvais `[key, core, alts]`.
