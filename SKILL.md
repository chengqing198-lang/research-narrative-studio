---
name: research-narrative-studio
metadata:
  version: "2.1"
description: Match locked experimental evidence to discipline-specific routes distilled from open peer reviews and develop independently auditable bilingual framing options. Use between analysis and manuscript drafting, then lock the author's explicit choice or title–spine combination.
---

# Research Narrative Studio v2.1

Work from completed analyses. Build a portfolio with different scientific questions, readers and exhibit sequences. Keep the denominator, comparator, sign, precision and scope attached to every claim. Preserve unsuccessful baselines, null effects and limits of observation. A SHA-256 receipt pins bytes. The author must still verify that a value and its interpretation follow from the cited row.

## Freeze the evidence

Run the commands below from the intended output directory. Set `$cli` to this skill's `scripts/narrative_studio_cli.py`. Each input is a UTF-8 JSON object.

```powershell
uv run python -B $cli lock-ledger --input-json raw.json --output ledger.json
uv run python -B $cli validate-options --ledger-json ledger.json --options-json options.json --output report.json
uv run python -B $cli render-cards --ledger-json ledger.json --options-json options.json --validation-json report.json --output gallery.md
```

The raw ledger uses these fields.

| Field | Contents |
|---|---|
| project_slug, primary_discipline, secondary_disciplines | Project name, one family and an array of additional families. Use BroadFlagship, EcoEnvEarth, EconCausalPolicy, CompAIVis, BioMedClinical or SciSciMeta. |
| evidence_files | Local paths relative to raw.json, or absolute paths. Each locked entry stores its resolved path, SHA-256 and byte count. |
| sample_scope | scope_tier (single_site_or_corpus, multi_region_or_cohort, continental_or_multi_domain or global), n_outer_units, outer_unit_name, holdout_or_identification and domain_bound. |
| verified_facts | At least three objects with fact_id, label, exact_value, context_or_ci and source_file. Use exact display strings and record any rounding and denominator in context_or_ci. |
| null_or_boundary_results | At least one boundary_id, finding, exact_value and implication. |
| closest_prior_art | At least two records with prior_id, citation, identifier_or_doi, what_they_did and structural_limit. |
| main_exhibits | At least one exhibit_id, kind (figure or table) and description. |

## Retrieve empirical routes

Run after freezing the ledger.

```powershell
uv run python -B $cli recommend-routes --ledger-json ledger.json --top-k 4 --output routes.json
```

Use EcoEnv, EarthHydro, EconPolicy, BioMed, PhysEng or CompAI, or the legacy aliases. EcoEnvEarth searches both ecology and Earth science. The other cross-cutting families use declared secondaries, with all families available when needed. Open the recommended family's overview and tactical card from [the discipline index](references/cross_disciplinary_framing_taxonomy.md). Match selection criteria to verified facts, then compare the alternative exhibit sequences. A field mentioned only by prior work or a boundary needs independent support in the current study.

A card's support counts describe the selected corpus. A pair warning reports the difference from its own sample baseline. Treat a named defense as an exhibit to verify. The positive examples and deficiencies provide observational evidence. The upstream CS source publishes cluster sizes and parent contrasts; missing per-cluster outcome counts appear as null. Routes with family-level risks label that evidence explicitly.

Optionally include `sub_pattern_id` and its mapped legacy `archetype_id`. Validation and rendering load the installed card and check two-move risks. Override the writing plan with `selection_basis` (why_pick_this_route and tradeoff_vs_other_options), `writing_route_5steps` (five strings), or `corpus_referee_risks` (strings or attack/defense records). A new validation binds enriched cards to their installed content.

## Build three or four cards

Choose three distinct archetypes and at least two admitted hooks from [the framing taxonomy](references/cross_disciplinary_framing_taxonomy.md). For each hook, inspect its evidence rule. Use [the reviewer objections](references/cross_disciplinary_anti_patterns.md) to determine the risks actually triggered. Draft in the language of the target readership. A broad phenomenon, identifiable mechanism and reusable protocol can require different first exhibits.

Set the document's `ledger_sha256` from the lock and `selected_option` to `DEFERRED_TO_HUMAN`. In its `options` array, use the following card fields.

| Fields | Authoring rule |
|---|---|
| option_id, archetype_id, hook_shape, hook_admission_evidence | Use IDs such as A/B/C and the taxonomy's exact names. Cite fact IDs and explain the isolating comparison. |
| title_en, title_zh, running_title, one_line_positioning_zh, core_claim_en | Use active verbs and a concrete subject. Keep titles sober and mechanism-grounded: avoid sensational numeric multipliers (such as 42-fold, 270× or N倍) in titles, reserving effect magnitudes for the abstract and results. Aim for at most 20 Chinese characters in a modifier before 的. Split longer ideas into clauses. The mechanical gate rejects runs above 22. |
| target_venue_tier, oral_vs_hc_positioning, primary_risk, reviewer_objection, empirical_defense | Name the readership, type of contribution, strongest objection and completed empirical defense. Positioning describes a venue fit. |
| unlike_delta_en | Start with “Unlike [prior + ID], …, we …” or “…, our …”. State the property, changed assumption or observable consequence. |
| abstract_4beat | Four strings named beat1_problem_claim, beat2_bottleneck, beat3_discovery, beat4_consequence. Lead with a claim or tension, then the prior limit, exact results and a bounded consequence. |
| narrative_spine | introduction_hook, ex_ante_hypothesis_or_question, results_and_exhibit_progression, discussion_and_scope_boundary. A reconstructed guiding question carries no claim of preregistration. Reserve fitted magnitudes and thresholds for Results. |
| cited_fact_ids, headline_fact_anchors, key_contributions | Cite at least three distinct facts. Put the exact display strings for two or more cited headline anchors into the abstract or contribution list. Escape currency dollar signs in Markdown. Check every additional number against its receipt. |
| addressed_boundary_ids, figure_claim_map | Cover every boundary in the discussion. Map every main exhibit exactly once with exhibit_id and sub_claim, in reading order. |
| composed_risk_flags | Array of objects with risk_id (full AP identifier) and mitigation_note. Cite the specific locked fact, prior, exhibit or boundary in the note. Use an empty array when no composition risk applies. |

Inspect report.json for per-card gates and error_details. Validation checks hash integrity and current evidence bytes, title overlap, language patterns, anchor strings, boundary IDs, scope, ex-ante wording and exhibit assignments. Read the claims in context to judge semantic diversity, novelty, causality and the adequacy of the cited defense.

## Author decision and drafting handoff

Present the passing gallery. Stop here until the author supplies a choice and target venue. Run the following only for an explicit decision. Here B supplies the spine, A the titles. Omit `--title-from` to take the whole option. An author can override either title with `--custom-title-en` or `--custom-title-zh`.

```powershell
uv run python -B $cli lock-choice --ledger-json ledger.json --options-json options.json --choice B --title-from A --target-venue "IEEE TVCG" --output-json LOCKED_NARRATIVE_CONTRACT.json --output-md WRITING_HANDOFF_BRIEF.md
```

Check custom titles and translations against the chosen spine. Hand the locked contract to academic-prose-deai for the manuscript and scientific-figure-pro for the exhibit sequence. Keep aesthetic variant choice with the author.
