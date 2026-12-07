"""Round-trip and failure tests for the public framing-studio CLI."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

import narrative_studio_cli as studio

CLI = Path(studio.__file__)


def raw_ledger():
    return {
        "project_slug": "Repeated wetland surveys", "primary_discipline": "EcoEnvEarth",
        "secondary_disciplines": ["EconCausalPolicy", "BroadFlagship"],
        "sample_scope": {"scope_tier": "single_site_or_corpus", "n_outer_units": 20,
                         "outer_unit_name": "wetlands", "holdout_or_identification": "Reserve whole sites.",
                         "domain_bound": "One monitoring network."},
        "evidence_files": ["observations.csv"],
        "verified_facts": [dict(fact_id=f"F{i}", label=label, exact_value=value, context_or_ci="Held-out wetlands.",
                                source_file="observations.csv") for i, (label, value) in enumerate(
                                    [("Sites", "20"), ("Calibration bias", "0.226"), ("Loss", "19.13%")], 1)],
        "null_or_boundary_results": [dict(boundary_id="B1", finding="Single network", exact_value="1",
                                            implication="Evaluate transfer on a second network.")],
        "closest_prior_art": [dict(prior_id=f"P{i}", citation=f"Example comparison {i}", identifier_or_doi=f"local-{i}",
                                   what_they_did="Recorded single visits.", structural_limit="Missed return visits.")
                              for i in [1, 2]],
        "main_exhibits": [dict(exhibit_id="Fig1", kind="figure", description="Repeat-visit comparison"),
                          dict(exhibit_id="T2", kind="table", description="Site-held-out errors")]}


def portfolio(checksum):
    options = []
    for idx, (tag, title, archetype, venue) in enumerate([
            ("A", "Missed visits shift estimates of wetland occupancy", "A1_RULER_REATTRIBUTION", "Nature Water"),
            ("B", "Eligibility rules change the distribution of survey funds", "A3_POLICY_BLINDSPOT_AUDIT", "JEEM"),
            ("C", "A repeat visit protocol for monitoring wetlands", "F1_DIAGNOSTIC_SUBSTRATE_AND_PROTOCOL", "Patterns")]):
        options.append(dict(
            option_id=tag, title_en=title, archetype_id=archetype, hook_shape=studio.HOOKS[[1, 0, 3][idx]],
            hook_admission_evidence="F2 documents the paired calibration contrast.", title_zh="复访揭示漏测偏差",
            one_line_positioning_zh="按站点检验调查偏差。", running_title="Survey coverage",
            core_claim_en="Missed visits shifted occupancy estimates in the sampled network.",
            target_venue_tier=venue, oral_vs_hc_positioning="Measurement" if idx < 2 else "Reusable protocol",
            unlike_delta_en="Unlike P1, which pools sites, we isolate occupancy bias using repeated visits.",
            primary_risk="Transport beyond one network.", reviewer_objection="Do results transfer between networks?",
            empirical_defense="Use the within-network site holdouts and report the transfer boundary.",
            abstract_4beat=dict(zip(studio.BEATS, ["Missed visits bias occupancy estimates.",
                "A single visit cannot distinguish absence from a missed observation.",
                "The 20 wetlands gave calibration bias 0.226.", "Repeated visits identify missed occupancy."])),
            narrative_spine=dict(zip(studio.SPINE, ["Visit frequency changes the apparent distribution.",
                "How does observation frequency affect calibration?", "Compare repeated visits and held-out sites.",
                "One network defines the sampling frame. Other monitoring networks need a separate transfer test."])),
            cited_fact_ids=["F1", "F2", "F3"], headline_fact_anchors=["F1", "F2"],
            key_contributions=["Sites retained common follow-up windows."], addressed_boundary_ids=["B1"],
            figure_claim_map=[dict(exhibit_id="Fig1", sub_claim="Revisits reveal previously missed occupancy."),
                              dict(exhibit_id="T2", sub_claim="Calibration transfers to held-out sites.")],
            composed_risk_flags=[dict(risk_id=studio.RISKS[1], mitigation_note="B1 limits inference to the sampled monitoring network.")]))
    return dict(ledger_sha256=checksum, selected_option="DEFERRED_TO_HUMAN", options=options)


class StudioTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        (self.folder / "observations.csv").write_bytes(b"n,bias,loss\n20,0.226,19.13%\n")
        self.raw = raw_ledger()
        self.lock()
        self.ledger = self.read("ledger.json")
        self.doc = portfolio(self.ledger["ledger_sha256"])
        self.card = self.doc["options"][0]

    def write(self, name, data):
        (self.folder / name).write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")

    def read(self, name):
        return json.loads((self.folder / name).read_text(encoding="utf-8"))

    def cli(self, *args, code=0):
        run = subprocess.run([sys.executable, "-B", str(CLI), *args], cwd=self.folder, capture_output=True)
        self.assertEqual(run.returncode, code, run.stderr)

    def lock(self, code=0):
        self.write("raw.json", self.raw)
        self.cli("lock-ledger", "--input-json", "raw.json", "--output", "ledger.json", code=code)

    def audit(self, code=0, reason=""):
        self.write("options.json", self.doc)
        self.cli("validate-options", "--ledger-json", "ledger.json", "--options-json", "options.json",
                 "--output", "report.json", code=code)
        report = self.read("report.json")
        self.assertEqual(report["status"], "PASS" if code == 0 else "FAIL")
        if reason:
            self.assertIn(reason, "\n".join(report["error_details"]))
        return report

    def render(self, code=0):
        self.cli("render-cards", "--ledger-json", "ledger.json", "--options-json", "options.json",
                 "--validation-json", "report.json", "--output", "gallery.md", code=code)

    def choose(self, *args, code=0):
        self.cli("lock-choice", "--ledger-json", "ledger.json", "--options-json", "options.json", "--choice", "B",
                 "--target-venue", "JEEM", "--output-json", "choice.json", "--output-md", "brief.md", *args, code=code)

    def test_deterministic_freeze(self):
        self.assertEqual(self.ledger["evidence_files"][0]["sha256"],
                         hashlib.sha256((self.folder / "observations.csv").read_bytes()).hexdigest())
        self.assertEqual(self.ledger["evidence_files"][0]["bytes"], (self.folder / "observations.csv").stat().st_size)
        self.raw = dict(reversed(list(self.raw.items())))
        self.lock()
        self.assertEqual(self.ledger, self.read("ledger.json"))

    def test_missing_receipt(self):
        self.raw["evidence_files"].append("absent.csv")
        self.lock(1)
        self.assertEqual(self.ledger, self.read("ledger.json"))

    def test_unknown_source_and_duplicate_fact(self):
        self.raw["verified_facts"][0]["source_file"] = "outside.csv"
        self.lock(1)
        self.raw = raw_ledger()
        self.raw["verified_facts"][0]["fact_id"] = "F2"
        self.lock(1)

    def test_valid_multidisciplinary_portfolio(self):
        report = self.audit()
        self.assertEqual((report["errors"], report["warnings"]), (0, 0))
        self.assertEqual([len(r["gates"]) for r in report["card_audits"]], [10, 10, 10])

    def test_ledger_mismatch(self):
        self.doc["ledger_sha256"] = "a" * 64
        self.audit(1, "SHA")

    def test_stale_evidence(self):
        (self.folder / "observations.csv").write_bytes(b"different")
        self.audit(1, "Evidence changed")

    def test_tampered_payload(self):
        self.ledger["verified_facts"][0]["exact_value"] = "21"
        self.write("ledger.json", self.ledger)
        self.audit(1, "payload")

    def test_machine_winner(self):
        for field in ["auto_selected", "is_winner"]:
            self.card[field] = True
            self.audit(1, "premature")
            del self.card[field]
        self.doc["selected_option"] = "B"
        self.audit(1, "DEFERRED_TO_HUMAN")

    def test_small_portfolio(self):
        self.doc["options"].pop()
        self.audit(1, "at least three")

    def test_cosmetic_title_reordering(self):
        self.doc["options"][1]["title_en"] = "Wetland occupancy estimates shift with missed visits"
        self.audit(1, "too similar")

    def test_diversity(self):
        self.doc["options"][1]["archetype_id"] = self.card["archetype_id"]
        self.audit(1, "three archetypes")

    def test_definition_and_cliche(self):
        for opener in ["Calibration is a method that estimates bias.", "Calibration means measuring bias.",
                       "In recent years, wetland area declined.", "With the rapid development of maps, counts improved."]:
            self.card["abstract_4beat"][studio.BEATS[0]] = opener
            self.audit(1, "claim_first_opener")
        self.card["abstract_4beat"][studio.BEATS[0]] = "Missed visits bias occupancy."
        self.card["narrative_spine"][studio.SPINE[0]] = "A survey is a process which takes time."
        self.audit(1, "claim_first_opener")

    def test_buzzword(self):
        self.card["title_en"] = "We leverage recorded visits to estimate bias"
        self.audit(1, "title_hygiene")

    def test_scaffolding(self):
        self.card["title_en"] = "Stage-2 predicts bias from missing visits"
        self.audit(1, "title_hygiene")

    def test_methodological_dressing(self):
        for phrase in ["uses a different pattern", "adopts a novel framework", "combines X and Y for the first time"]:
            self.card["unlike_delta_en"] = f"Unlike P1, our study {phrase}."
            self.audit(1, "substantive_prior_art_delta")

    def test_missing_anchor_and_substring(self):
        self.card["abstract_4beat"][studio.BEATS[2]] = "120 sites had bias 0.2261."
        self.audit(1, "missing exact value")
        self.card["key_contributions"] = ["There were 20 sites and bias was 0.226."]
        self.audit()

    def test_omitted_boundary(self):
        self.card["addressed_boundary_ids"] = []
        self.audit(1, "boundary_honesty")

    def test_single_corpus_overclaim(self):
        self.card["core_claim_en"] = "The mechanism applies across all sciences."
        self.audit(1, "scope_evidence_parity")

    def test_harking(self):
        for value in ["0.226", "19.13%", "threefold", "double", "triple"]:
            self.card["narrative_spine"][studio.SPINE[1]] = "Will the comparison yield " + value + "?"
            self.audit(1, "ex_ante_hypothesis_purity")

    def test_chinese_clause(self):
        self.card["nested"] = [{"caption_zh": "数" * 23 + "的意义"}]
        self.audit(1, "chinese_title_and_syntax")
        self.card["nested"][0]["caption_zh"] = "数" * 22 + "的意义"
        self.audit()

    def test_currency(self):
        self.card["key_contributions"] = ["A visit costs $30."]
        self.audit(1, "currency")
        self.card["key_contributions"] = [r"A visit costs \$30."]
        self.audit()

    def test_exhibit_bijection_and_risk(self):
        mapping = self.card["figure_claim_map"]
        mapping[1]["sub_claim"] = mapping[0]["sub_claim"]
        self.audit(1, "exhibit_bijection")
        self.card["composed_risk_flags"][0]["mitigation_note"] = "Later."
        self.audit(1, "mitigation")

    def test_invalid_hook_id_and_missing_citation(self):
        self.card["hook_admission_evidence"] = "F12 gives a contrast."
        self.audit(1, "hook_admission")
        self.card["hook_admission_evidence"] = "F1 shows the number of sites."
        self.card["hook_shape"] = "unknown"
        self.audit(1, "hook_admission")

    def test_gallery_and_stale_report(self):
        report = self.audit()
        self.render()
        md = (self.folder / "gallery.md").read_text(encoding="utf-8")
        for value in ["Option A", "Option B", "Option C", "DEFERRED_TO_HUMAN", "B1", "0.226",
                      self.ledger["ledger_sha256"], self.card["empirical_defense"]]:
            self.assertIn(value, md)
        self.write("report.json", dict(report, status="FAIL"))
        self.render(1)
        self.write("report.json", dict(report, ledger_sha256="wrong"))
        self.render(1)
        self.write("report.json", report)
        self.card["running_title"] += " revised"
        self.write("options.json", self.doc)
        self.render(1)

    def test_pure_choice(self):
        self.audit()
        self.choose()
        out = self.read("choice.json")
        self.assertEqual(out["locked_option"], self.doc["options"][1])
        for key in ("ledger_sha256", "verified_facts", "null_or_boundary_results"):
            self.assertEqual(out[key], self.ledger[key])
        self.assertIn(self.doc["options"][1]["title_zh"], (self.folder / "brief.md").read_text(encoding="utf-8"))

    def test_hybrid_choice_and_custom_titles(self):
        self.audit()
        self.choose("--title-from", "A")
        out = self.read("choice.json")["locked_option"]
        self.assertEqual(out["title_zh"], self.card["title_zh"])
        self.assertEqual(out["title_en"], self.card["title_en"])
        self.assertEqual(out["figure_claim_map"], self.doc["options"][1]["figure_claim_map"])
        self.choose("--custom-title-en", "Pivotal advances in wetland monitoring", code=1)
        self.choose("--custom-title-en", "A universal rule for wetland surveys", code=1)
        self.choose("--custom-title-zh", "量" * 24 + "的作用", code=1)
        self.choose("--custom-title-zh", "全球湿地监测的普适规律", code=1)
        self.choose("--custom-title-zh", "Codex 湿地调查", code=1)
        self.choose("--custom-title-en", "Return visits uncover missed occupancy", "--custom-title-zh", "复访揭示漏检")
        self.assertEqual(self.read("choice.json")["locked_option"]["title_zh"], "复访揭示漏检")

    def recommend(self, code=0, *extra):
        self.cli("recommend-routes", "--ledger-json", "ledger.json", "--output", "routes.json", *extra, code=code)
        return self.read("routes.json") if code == 0 else None

    def test_v2_recommend_routes_ecoenv_earthhydro(self):
        rec = self.recommend(0, "--top-k", "4")
        self.assertEqual(rec["ledger_sha256"], self.ledger["ledger_sha256"])
        self.assertEqual(rec["winner_selection"], "DEFERRED_TO_HUMAN")
        self.assertEqual(len(rec["recommendations"]), 4)
        for item in rec["recommendations"]:
            self.assertEqual(item["winner_selection"], "DEFERRED_TO_HUMAN")
            self.assertEqual(len(item["five_step_writing_route"]), 5)
            self.assertIn("when_to_pick", item["selection_basis"])
            self.assertIn("differentiation_vs_siblings", item["selection_basis"])

    def test_v2_recommend_routes_all_six_families(self):
        for fam, prefix in [("EcoEnv", "ECO-C"), ("EarthHydro", "EHG-C"), ("EconPolicy", "ECN-C"),
                            ("BioMed", "BMD-C"), ("PhysEng", "PHY-C"), ("CompAI", "CMP-")]:
            self.raw["primary_discipline"] = fam
            self.raw["secondary_disciplines"] = []
            self.lock()
            self.ledger = self.read("ledger.json")
            rec = self.recommend(0, "--top-k", "3")
            self.assertEqual(len(rec["recommendations"]), 3)
            self.assertTrue(all(r["sub_pattern_id"].startswith(prefix) for r in rec["recommendations"]))

    def test_v2_broad_flagship_searches_all_families(self):
        self.raw["primary_discipline"] = "BroadFlagship"
        self.raw["secondary_disciplines"] = []
        self.lock()
        self.ledger = self.read("ledger.json")
        rec = self.recommend(0, "--top-k", "4")
        self.assertEqual(len(rec["recommendations"]), 4)

    def test_v2_invalid_topk_rejected(self):
        self.recommend(1, "--top-k", "0")

    def test_v2_subpattern_card_enrichment_and_gallery_render(self):
        rec = self.recommend(0, "--top-k", "4")
        pick = rec["recommendations"][0]
        self.card["sub_pattern_id"] = pick["sub_pattern_id"]
        self.card["archetype_id"] = pick["archetype_id"]
        # Ensure portfolio still has >=3 distinct archetypes
        used_arch = {o["archetype_id"] for o in self.doc["options"][1:]}
        if self.card["archetype_id"] in used_arch:
            for alt in rec["recommendations"][1:]:
                if alt["archetype_id"] not in used_arch:
                    self.card["sub_pattern_id"] = alt["sub_pattern_id"]
                    self.card["archetype_id"] = alt["archetype_id"]
                    break
        self.audit(0)
        self.render(0)
        md = (self.folder / "gallery.md").read_text(encoding="utf-8")
        self.assertIn("Tactical route", md)
        self.assertIn("选择依据与同组取舍", md)
        self.assertIn("五步写作与证据推进路线", md)
        self.assertIn("审稿语料蒸馏风险与防御", md)

    def test_v2_unknown_subpattern_rejected(self):
        self.card["sub_pattern_id"] = "ECO-C99"
        self.audit(1, "Unknown or out-of-discipline sub_pattern_id")

    def test_v2_out_of_discipline_subpattern_rejected(self):
        self.raw["primary_discipline"] = "BioMed"
        self.raw["secondary_disciplines"] = []
        self.lock()
        self.ledger = self.read("ledger.json")
        self.doc["ledger_sha256"] = self.ledger["ledger_sha256"]
        self.card["sub_pattern_id"] = "EHG-C01"
        self.audit(1, "Unknown or out-of-discipline sub_pattern_id")

    def test_v2_mismatched_subpattern_archetype_rejected(self):
        rec = self.recommend(0, "--top-k", "1")
        pick = rec["recommendations"][0]
        self.card["sub_pattern_id"] = pick["sub_pattern_id"]
        wrong = "C2_VALUATION_INCIDENCE_FLIP" if pick["archetype_id"] != "C2_VALUATION_INCIDENCE_FLIP" else "B3_EFFORT_CONFOUND_ISOLATION"
        self.card["archetype_id"] = wrong
        self.audit(1, "Archetype differs from the selected tactical card")

    def test_v2_invalid_custom_5step_route_rejected(self):
        self.card["writing_route_5steps"] = ["Only step 1", "Only step 2"]
        self.audit(1, "Expected five nonempty writing steps")

    def test_v2_invalid_selection_basis_rejected(self):
        self.card["selection_basis"] = {"why_pick_this_route": ""}
        self.audit(1, "Invalid option selection_basis")

    def test_v21_cs_scale_parity_across_all_disciplines(self):
        lib = CLI.resolve().parents[1] / "references" / "disciplines"
        for fam in ("EcoEnv", "EarthHydro", "EconPolicy", "BioMed", "PhysEng"):
            idx = json.loads((lib / fam / "routes.json").read_text(encoding="utf-8"))
            self.assertGreaterEqual(len(idx["cards"]), 28, fam)
            total_n = sum(c["corpus_support"]["n_papers"] for c in idx["cards"])
            self.assertGreaterEqual(total_n, 1891, f"{fam} below Microsoft CS 1,891 baseline: {total_n}")
        comp = json.loads((lib / "CompAI" / "routes.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(comp["cards"]), 40)
        # Microsoft HDBSCAN assigns 989 of 1,891 CS papers to C00..C30; plus >=250 local open-review bridge papers
        self.assertGreaterEqual(sum(c["corpus_support"]["n_papers"] for c in comp["cards"]), 1200)

    def test_v21_antipattern_statistical_power(self):
        lib = CLI.resolve().parents[1] / "references" / "disciplines"
        for fam in ("EcoEnv", "EarthHydro", "EconPolicy", "BioMed", "PhysEng"):
            idx = json.loads((lib / fam / "routes.json").read_text(encoding="utf-8"))
            for ap in idx["anti_patterns"]:
                n_obs = ap.get("n_papers") or (ap.get("n_pos", 0) + ap.get("n_neg", 0))
                self.assertGreaterEqual(n_obs, 30, f"{fam} anti-pattern {ap.get('id')} has n={n_obs} < 30")
                self.assertLessEqual(ap["delta_p_pp"], -12.0 + 1e-9)


if __name__ == "__main__":
    result = unittest.main(exit=False)
    if result.result.wasSuccessful():
        print("ALL_RESEARCH_NARRATIVE_STUDIO_TESTS_PASS")
    sys.exit(int(not result.result.wasSuccessful()))
