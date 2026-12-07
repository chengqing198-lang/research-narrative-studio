"""Freeze receipts, audit framing portfolios, and hand off an explicit human choice."""
import argparse
from copy import deepcopy
from hashlib import sha256
from itertools import combinations
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import empirical_routes as routes

FAMILIES = list(routes.ALIASES)
SCOPES = "single_site_or_corpus multi_region_or_cohort continental_or_multi_domain global".split()
ARCHETYPES = set("""A1_RULER_REATTRIBUTION A2_CROSS_REGIME_SIGN_REVERSAL A3_POLICY_BLINDSPOT_AUDIT
B1_CONSERVATION_BY_CONSTRUCTION B2_MULTISCALE_CEILING_DECOMPOSITION B3_EFFORT_CONFOUND_ISOLATION
C1_PRETREATMENT_IDENTIFICATION_RESCUE C2_VALUATION_INCIDENCE_FLIP D1_LIMIT_CHARACTERIZE_AND_SURPASS
D2_DECOMPOSE_AND_DELEGATE_VERIFIER D3_COUNTER_INTUITIVE_MINIMALISM F1_DIAGNOSTIC_SUBSTRATE_AND_PROTOCOL""".split())
HOOKS = """H1_surprising_empirical_reveal H2_measurement_or_identification_reattribution
H3_counter_intuitive_minimalism_or_conservation H4_reusable_substrate_and_actionable_remedy""".split()
RISKS = """AP1_STACKED_UNIDENTIFIED_MOVES AP2_SCOPE_EVIDENCE_OVERCLAIM AP3_METHODOLOGICAL_DRESSING_DELTA
AP4_DEFINITION_OR_CLICHE_OPENER AP5_BURIED_NULL_OR_BOUNDARY AP6_DIAGNOSIS_WITHOUT_REMEDY""".split()
BEATS = ("beat1_problem_claim", "beat2_bottleneck", "beat3_discovery", "beat4_consequence")
SPINE = ("introduction_hook", "ex_ante_hypothesis_or_question", "results_and_exhibit_progression",
         "discussion_and_scope_boundary")
STOP = set("a an the and or of for in on at by with across from to as is are that which how".split())
BUZZ = re.compile(r"\b(?:delv(?:e[ds]?|ing)|leverag(?:e[ds]?|ing)|underscor(?:e[ds]?|ing)|multifaceted|pivotal|harness(?:es|ed|ing)?|foster(?:s|ed|ing)?|intricate|nuanced|paradigm[- ]shifting)\b", re.I)
SCAFFOLD = re.compile(r"(?:stage-|phase-|track-|v[12]\.|codex|antigravity|arm_|spec_)", re.I)
DEFINITION = re.compile(r"^(?:in recent years\b|with the rapid development of\b|[^.!?]+\smeans\b|[^.!?]+\sis an?\s+(?:\w+[\s-]+){0,3}(?:method|model|system|framework|technique|process)\s+(?:that|which)\b)", re.I)
PROPERTY = re.compile(r"\b(?:estim(?:at|and)|identif|recov|preserv|bound|isolat|reduc|increas|decreas|compar|revers|detect|quantif|measur|remov|prevent|separat|expos|locali[sz]|resolv|repair|protect|retain|restor|distinguish|predict|eliminat|chang|recover|reveal|yield|test|extend|drop|conserv|limit|track|report|achiev|correct|pass|locat|show|cut|retain|pinpoint)\w*\b\s+\S+", re.I)
CJK = r"[\u3400-\u9fff]"
STACK = re.compile(CJK + r"{23,}的")
GATES = ("title_hygiene", "chinese_title_and_syntax", "claim_first_opener", "hook_admission",
         "substantive_prior_art_delta", "exact_fact_conservation", "boundary_honesty", "scope_evidence_parity",
         "ex_ante_hypothesis_purity", "exhibit_bijection_and_antipatterns")


def read(path):
    value = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    if not isinstance(value, dict):
        raise ValueError(f"{path}: expected a JSON object")
    return value


def save(path, value):
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    if not isinstance(value, str):
        value = json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False)
    with tempfile.NamedTemporaryFile(dir=target.parent, delete=False, mode="w", encoding="utf-8", newline="\n") as tmp:
        temporary = Path(tmp.name)
        try:
            tmp.write(value.rstrip() + "\n")
            tmp.close()
            os.replace(temporary, target)
        finally:
            tmp.close()
            temporary.unlink(missing_ok=True)


def digest(value):
    canonical = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return sha256(canonical.encode("utf-8")).hexdigest()


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def strings(value):
    if isinstance(value, str):
        return [value]
    if isinstance(value, (list, dict)):
        children = value.values() if isinstance(value, dict) else value
        return [s for child in children for s in strings(child)]
    return []


def require(condition, message):
    if not condition:
        raise ValueError(message)


def text_fields(row, keys):
    require(isinstance(row, dict) and all(nonempty(row.get(k)) for k in keys),
            "Expected text fields: " + ", ".join(keys))


def receipt(path):
    size = 0
    checksum = sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            size += len(chunk)
            checksum.update(chunk)
    return {"path": str(path), "bytes": size, "sha256": checksum.hexdigest()}


def freeze(raw, base):
    data = deepcopy(raw)
    require("ledger_sha256" not in data, "Expected a raw ledger")
    text_fields(data, ["project_slug", "primary_discipline"])
    secondary = data.get("secondary_disciplines")
    require(data["primary_discipline"] in FAMILIES and isinstance(secondary, list)
            and all(f in FAMILIES for f in secondary), "Unknown or missing discipline")
    scope = data.get("sample_scope")
    text_fields(scope, ["scope_tier", "outer_unit_name", "holdout_or_identification", "domain_bound"])
    require(scope["scope_tier"] in SCOPES and type(scope.get("n_outer_units")) is int
            and scope["n_outer_units"] > 0, "Invalid scope tier or outer unit count")
    paths = data.get("evidence_files")
    require(isinstance(paths, list) and paths and all(nonempty(p) for p in paths), "Expected local evidence paths")
    resolved = [(base / p).resolve(strict=True) for p in paths]
    require(len(set(resolved)) == len(resolved), "Duplicate evidence path")
    data["evidence_files"] = [receipt(p) for p in resolved]
    for field, minimum, keys in (
        ("verified_facts", 3, ["fact_id", "label", "exact_value", "context_or_ci", "source_file"]),
        ("null_or_boundary_results", 1, ["boundary_id", "finding", "exact_value", "implication"]),
        ("closest_prior_art", 2, ["prior_id", "citation", "identifier_or_doi", "what_they_did", "structural_limit"]),
        ("main_exhibits", 1, ["exhibit_id", "kind", "description"])):
        rows = data.get(field)
        require(isinstance(rows, list) and len(rows) >= minimum, f"{field} needs at least {minimum} entries")
        seen = set()
        for row in rows:
            text_fields(row, keys)
            identifier = row[keys[0]]
            require(identifier not in seen, f"Duplicate {field} ID: {identifier}")
            seen.add(identifier)
            if field == "verified_facts":
                src = (base / row["source_file"]).resolve()
                require(src in resolved, f"{identifier}: source_file outside evidence_files")
                row["source_file"] = str(src)
            if field == "main_exhibits":
                require(row["kind"] in ("figure", "table"), f"{identifier}: invalid exhibit kind")
    data["ledger_sha256"] = digest(data)
    return data


def check_lock(ledger):
    require(ledger.get("ledger_sha256") == digest({k: v for k, v in ledger.items() if k != "ledger_sha256"}),
            "Locked ledger payload differs from its SHA-256")
    for entry in ledger["evidence_files"]:
        require(receipt(Path(entry["path"])) == entry, "Evidence changed: " + entry["path"])


def tokens(value):
    return re.findall(r"[a-z0-9]+(?:['’][a-z]+)?", value.casefold())


def mentions(value, identifier):
    return bool(re.search(r"(?<!\w)" + re.escape(identifier) + r"(?!\w)", value))


def exact(value, text):
    # Guard short numeric anchors such as 40 against matching 140, 0.40 or -40.
    prefix = r"(?<![\w.+−-])" if value[0].isdigit() else r"(?<!\w)"
    suffix = r"(?!\w|\.\d)"
    return bool(re.search(prefix + re.escape(value) + suffix, text))


def title_ok(title):
    words = re.findall(r"[A-Za-z0-9]+(?:[-'’][A-Za-z0-9]+)*", title)
    return 4 <= len(words) <= 18 and not (BUZZ.search(title) or SCAFFOLD.search(title))


def scope_ok(text, scope):
    if scope != "single_site_or_corpus":
        return True
    # Qualifying or explicitly testing a broad rule is different from asserting it.
    qualified = re.sub(r"\b(?:no|non[- ]|limits? (?:of|to)|testing|tests?|rejects?|challenges?|questions?|fails? to establish)\s*(?:an? |the )?(?:universal|global|across all sciences)\b", "", text, flags=re.I)
    return not re.search(r"\b(?:universal(?:ly)?|global(?:ly)?|across all sciences)\b|全球|所有学科|普适(?:规律|定律|法则)", qualified, re.I)


def chinese_fields(value):
    if isinstance(value, list):
        for child in value:
            yield from chinese_fields(child)
    if isinstance(value, dict):
        for key, child in value.items():
            if key.endswith("_zh"):
                yield from strings(child)
            else:
                yield from chinese_fields(child)


def string_list(value):
    return isinstance(value, list) and all(nonempty(s) for s in value)


def unique_ids(value, valid, minimum):
    return (string_list(value) and len(set(value)) == len(value)
            and len(value) >= minimum and set(value).issubset(valid))


def validate_card(o, ledger):
    issues = {gate: [] for gate in GATES}
    facts = {row["fact_id"]: row["exact_value"] for row in ledger["verified_facts"]}
    boundaries = {row["boundary_id"] for row in ledger["null_or_boundary_results"]}
    exhibits = {row["exhibit_id"] for row in ledger["main_exhibits"]}
    priors = [row["prior_id"] for row in ledger["closest_prior_art"]]
    beats = o.get("abstract_4beat", {})
    spine = o.get("narrative_spine", {})

    def check(index, condition, message):
        if not condition:
            issues[GATES[index - 1]].append(message)

    title = o.get("title_en", "")
    check(1, title_ok(title), "Use a 4–18 word English title free of buzzwords and scaffolding.")
    check(2, all(nonempty(o.get(k)) and re.search(CJK, o[k]) for k in ("title_zh", "one_line_positioning_zh"))
          and not SCAFFOLD.search(o["title_zh"]) and not BUZZ.search(o["title_zh"])
          and not any(STACK.search(s) for s in chinese_fields(o)), "Supply Chinese copy and split the long modifier before 的.")
    for opener in (beats.get(BEATS[0]), spine.get(SPINE[0])):
        check(3, nonempty(opener) and not DEFINITION.search(opener.strip()), "Open the abstract and introduction on a finding or tension.")
    admission = o.get("hook_admission_evidence", "")
    check(4, o.get("hook_shape") in HOOKS and any(mentions(admission, fid) for fid in facts),
          "Choose an admitted hook and cite its fact ID.")
    delta = o.get("unlike_delta_en", "")
    parts = re.split(r",\s*(?=(?:we|our|this|the present)\b)", delta, flags=re.I)
    contribution = parts[-1] if len(parts) > 1 else ""
    property_text = re.sub(r"\bcombin(?:e[sd]?|ing)\b.*?\band\b", "", contribution, flags=re.I)
    check(5, delta.startswith("Unlike ") and any(mentions(parts[0], pid) for pid in priors)
          and PROPERTY.search(property_text) and not re.search(r"uses? a different pattern|adopts? a novel framework|appl(?:y|ies) a different framework", delta, re.I),
          "Name the prior in the Unlike clause and state the changed property or observable result.")
    cited = o.get("cited_fact_ids")
    anchors = o.get("headline_fact_anchors")
    check(6, unique_ids(cited, facts, 3), "Cite at least three distinct locked facts.")
    check(6, unique_ids(anchors, facts, 2) and string_list(cited) and set(anchors) <= set(cited),
          "Headline anchors must be distinct cited fact IDs.")
    contributions = o.get("key_contributions")
    evidence_text = "\n".join(strings(beats) + strings(contributions))
    for fid in anchors if string_list(anchors) else []:
        if fid in facts:
            check(6, exact(facts[fid], evidence_text), f"{fid}: missing exact value {facts[fid]!r}.")
    for field in strings(o):
        if re.search(r"(?<!\\)\$(?=\s*\d)", field):
            check(6, False, "Escape currency dollars in Markdown.")
            break
    check(7, unique_ids(o.get("addressed_boundary_ids"), boundaries, len(boundaries))
          and len(spine.get(SPINE[3], "").strip()) >= 40, "Address every boundary and explain its implications.")
    check(8, all(scope_ok(s, ledger["sample_scope"]["scope_tier"]) for s in [title, o.get("title_zh", ""), o.get("core_claim_en", "")]),
          "Bound the title and claim to the sampled population.")
    question = spine.get(SPINE[1], "")
    fitted = {v for value in facts.values() for v in re.findall(r"\d+\.\d+(?:[eE][+-]?\d+)?", value)}
    check(9, not re.search(r"\b(?:three[- ]?fold|two[- ]?fold|double[ds]?|triple[ds]?)\b", question, re.I)
          and not any(re.search(r"(?<!\d)" + re.escape(v) + r"(?!\d)", question) for v in fitted),
          "Move fitted decimals and post-hoc multiples out of the ex-ante question.")
    mapping = o.get("figure_claim_map")
    if isinstance(mapping, list) and all(isinstance(row, dict) for row in mapping):
        ids = [row.get("exhibit_id") for row in mapping]
        claims = [" ".join(row.get("sub_claim", "").casefold().split()).strip(" .") for row in mapping]
        valid_map = set(ids) == exhibits and len(ids) == len(exhibits) == len(set(claims)) and all(claims)
    else:
        valid_map = False
    check(10, valid_map, "Map each exhibit exactly once to a distinct sub-claim.")
    risks = o.get("composed_risk_flags", [])
    check(10, isinstance(risks, list), "Expected a list of risk records.")
    for risk in risks if isinstance(risks, list) else []:
        ok = isinstance(risk, dict) and risk.get("risk_id") in RISKS and nonempty(risk.get("mitigation_note"))
        note = risk["mitigation_note"] if ok else ""
        check(10, ok and len(note.strip()) >= 25 and any(mentions(note, i) for i in set(facts) | boundaries | exhibits | set(priors)),
              "Each triggered risk needs its ID and a concrete mitigation citing a locked fact, boundary, prior or exhibit.")
    return issues


def validate(ledger, doc):
    errors, cards = [], []
    options = doc.get("options")
    try:
        check_lock(ledger)
        require(doc.get("ledger_sha256") == ledger["ledger_sha256"], "Portfolio ledger SHA mismatch")
        require(doc.get("selected_option") == "DEFERRED_TO_HUMAN", "Selection must be DEFERRED_TO_HUMAN")
        require(isinstance(options, list) and len(options) >= 3, "Supply at least three framing options")
        ids = []
        for o in options:
            text_fields(o, ("option_id", "archetype_id", "hook_shape", "title_en", "core_claim_en", "target_venue_tier",
                            "oral_vs_hc_positioning", "running_title", "primary_risk", "reviewer_objection", "empirical_defense"))
            tag = o["option_id"]
            ids.append(tag)
            if o.get("is_winner") is True or o.get("auto_selected") is True:
                errors.append(f"{tag}: premature selection")
            require(o["archetype_id"] in ARCHETYPES, f"{tag}: unknown archetype")
            text_fields(o.get("abstract_4beat"), BEATS)
            text_fields(o.get("narrative_spine"), (SPINE[0], SPINE[2], SPINE[3]))
            require(string_list(o.get("key_contributions")) and o["key_contributions"], f"{tag}: missing contributions")
            enriched = routes.enriched(o, ledger)
            gates = validate_card(enriched, ledger)
            audit = {"option_id": tag, "gates": gates}
            if "sub_pattern_id" in enriched:
                audit.update(sub_pattern_id=enriched["sub_pattern_id"],
                             enriched_card_sha256=digest(enriched),
                             empirical_anti_patterns=enriched["empirical_anti_patterns"])
            cards.append(audit)
            errors.extend(f"{tag}/{gate}: {msg}" for gate, msgs in gates.items() for msg in msgs)
        require(len(set(ids)) == len(ids), "Duplicate option ID")
        require(len({o["archetype_id"] for o in options}) >= 3 and len({o["hook_shape"] for o in options}) >= 2,
                "Portfolio needs three archetypes and two hook shapes")
        for a, b in combinations(options, 2):
            left, right = (set(tokens(o["title_en"])) - STOP for o in (a, b))
            if not left | right or len(left & right) / len(left | right) >= 0.60:
                errors.append(f"Titles too similar: {a['option_id']} and {b['option_id']}")
    except (ValueError, TypeError, KeyError, AttributeError, OSError) as err:
        errors.append(str(err))
    return {"status": "FAIL" if errors else "PASS", "errors": len(errors), "warnings": 0,
            "error_details": errors, "warning_details": [], "card_audits": cards,
            "ledger_sha256": ledger.get("ledger_sha256"), "options_sha256": digest(doc)}



def bullets(items):
    return "\n".join("- " + item for item in items)


def fact_summary(ledger):
    scope = ledger["sample_scope"]
    out = [f"Ledger SHA-256 · {ledger['ledger_sha256']}", "## Evidence and scope · 实证依据",
           f"{scope['n_outer_units']} {scope['outer_unit_name']}. {scope['holdout_or_identification']} {scope['domain_bound']}",
           bullets(f"**{r['fact_id']} · {r['label']}** — {r['exact_value']}. {r['context_or_ci']}" for r in ledger["verified_facts"]),
           "## Boundaries · 适用边界", bullets(f"**{r['boundary_id']} · {r['finding']}** — {r['exact_value']}. {r['implication']}"
                                             for r in ledger["null_or_boundary_results"]),
           "## Closest comparisons · 对照研究", bullets(f"**{r['prior_id']}** · {r['citation']} ({r['identifier_or_doi']}). "
               f"{r['what_they_did']} {r['structural_limit']}" for r in ledger["closest_prior_art"])]
    return out


def card(o):
    parts = [f"### {o['title_en']}", o["title_zh"], o["one_line_positioning_zh"],
             f"**Running title** · {o['running_title']}", f"**Core claim** · {o['core_claim_en']}",
             f"**Closest-prior delta** · {o['unlike_delta_en']}", f"**Hook evidence** · {o['hook_admission_evidence']}",
             "#### Abstract blueprint · 摘要"]
    for i, (key, label) in enumerate(zip(BEATS, ["Claim", "Bottleneck", "Discovery", "Consequence"]), 1):
        parts.append(f"**{i}. {label}** · {o['abstract_4beat'][key]}")
    parts.extend(["#### Contributions · 贡献", bullets(o["key_contributions"]), "#### Narrative spine · 行文顺序"])
    for key, label in zip(SPINE, ["Introduction", "Theory and guiding question", "Results", "Discussion and scope"]):
        if key in o["narrative_spine"]:
            parts.append(f"**{label}** · {o['narrative_spine'][key]}")
    parts.extend(["#### Exhibit sequence · 图表论证顺序",
                  bullets(f"**{r['exhibit_id']}** · {r['sub_claim']}" for r in o["figure_claim_map"]),
                  f"**Reviewer objection** · {o['reviewer_objection']}", f"**Empirical defense** · {o['empirical_defense']}"])
    parts.extend(routes.render(o))
    return parts


def gallery(ledger, doc):
    options = doc["options"]
    def row(cells):
        return "| " + " | ".join(s.replace("|", r"\|").replace("\n", " ") for s in cells) + " |"
    matrix = [row(["Comparison"] + ["Option " + o["option_id"] for o in options]), row(["---"] * (1 + len(options)))]
    for label, key in (("Archetype", "archetype_id"), ("Target venue tier", "target_venue_tier"),
                       ("Oral / HC positioning", "oral_vs_hc_positioning"), ("Hook", "hook_shape"),
                       ("Primary risk", "primary_risk"), ("Pre-emption", "empirical_defense")):
        matrix.append(row([label] + [o[key] for o in options]))
    parts = [f"# {ledger['project_slug']} · Framing options / 叙事方案", *fact_summary(ledger),
             "## Compare the options · 方案对照", "\n".join(matrix)]
    for o in options:
        parts.extend(["## Option " + o["option_id"], *card(routes.enriched(o, ledger))])
    choices = ", ".join(o["option_id"] for o in options)
    parts += ["## Human decision · 由作者决定", f"**DEFERRED_TO_HUMAN** · Choose {choices}, or combine a title and spine. "
              f"可选整套方案，也可选 {options[0]['option_id']} 的标题和 {options[1]['option_id']} 的论证顺序。请同时指定目标期刊。"]
    return "\n\n".join(parts)


def lock_choice(args, ledger, doc):
    by_id = {o["option_id"]: o for o in doc["options"]}
    source = args.title_from if args.title_from is not None else args.choice
    require(source in by_id and args.choice in by_id, "Unknown title or spine option ID")
    require(nonempty(args.target_venue), "A target venue is required")
    require(Path(args.output_json).resolve() != Path(args.output_md).resolve(), "Use distinct handoff output paths")
    o = routes.enriched(by_id[args.choice], ledger)
    o["title_en"] = by_id[source]["title_en"] if args.custom_title_en is None else args.custom_title_en
    o["title_zh"] = by_id[source]["title_zh"] if args.custom_title_zh is None else args.custom_title_zh
    if source != args.choice:
        o["running_title"] = by_id[source]["running_title"]
    issues = validate_card(o, ledger)
    require(not any(issues.values()), f"Chosen card failed audit: {issues}")
    contract = {**ledger, "ledger_sha256": ledger["ledger_sha256"], "options_sha256": digest(doc),
                "selected_option": args.choice, "title_from": source, "custom_title_en": args.custom_title_en,
                "custom_title_zh": args.custom_title_zh, "target_venue": args.target_venue,
                "locked_option": o, "status": "LOCKED_BY_HUMAN_CHOICE"}
    brief = "\n\n".join(["# Writing handoff · 写作交接", f"**Target** · {args.target_venue}",
                        f"**Spine** · {args.choice}   **Title source** · {source}", *card(o), *fact_summary(ledger),
                        "## Drafting and exhibits", "Use academic-prose-deai for prose and scientific-figure-pro for exhibits. "
                        "Carry forward the locked values, scope, boundary findings and exhibit sequence. "
                        "Keep post-experiment observations in Results and reserve aesthetic selection for the author."])
    save(args.output_json, contract)
    save(args.output_md, brief)


def parser():
    cli = argparse.ArgumentParser(description=__doc__)
    sub = cli.add_subparsers(dest="command", required=True)
    inputs = {"lock-ledger": ("input-json", "output"),
              "validate-options": ("ledger-json", "options-json", "output"),
              "render-cards": ("ledger-json", "options-json", "validation-json", "output"),
              "lock-choice": ("ledger-json", "options-json", "choice", "target-venue", "output-json", "output-md")}
    rec = sub.add_parser("recommend-routes")
    rec.add_argument("--ledger-json", required=True)
    rec.add_argument("--output", required=True)
    rec.add_argument("--top-k", type=int, default=4)
    for name, flags in inputs.items():
        cmd = sub.add_parser(name)
        for flag in flags:
            cmd.add_argument("--" + flag, required=True)
        if name == "lock-choice":
            for flag in ("title-from", "custom-title-en", "custom-title-zh"):
                cmd.add_argument("--" + flag)
    return cli


def main(argv=None):
    args = parser().parse_args(argv)
    try:
        if args.command == "lock-ledger":
            source = Path(args.input_json)
            save(args.output, freeze(read(source), source.resolve().parent))
            return 0
        ledger = read(args.ledger_json)
        if args.command == "recommend-routes":
            check_lock(ledger)
            save(args.output, routes.recommendation(ledger, args.top_k))
            return 0
        doc = read(args.options_json)
        report = validate(ledger, doc)
        if args.command == "validate-options":
            save(args.output, report)
            return int(report["status"] != "PASS")
        require(report["status"] == "PASS", "Portfolio failed validation: " + " | ".join(report["error_details"]))
        if args.command == "render-cards":
            supplied = read(args.validation_json)
            require(all(supplied.get(key) == report[key] for key in ("status", "ledger_sha256", "options_sha256", "errors")),
                    "Stale or failed validation report")
            if any("sub_pattern_id" in o for o in doc["options"]):
                require(supplied.get("card_audits") == report["card_audits"], "Route library or card changed since validation")
            save(args.output, gallery(ledger, doc))
        else:
            lock_choice(args, ledger, doc)
        return 0
    except (OSError, TypeError, KeyError, AttributeError, ValueError) as exc:
        print(f"{args.command}: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
