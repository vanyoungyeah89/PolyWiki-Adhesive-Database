"""
Automated Test Suite for the Four-Gate Anti-Contamination Toolkit:
- Gate 1: scripts/pmc_xml_to_clean_md.py (XML glued-word separation, license extraction, image ignoring)
- Gates 2 & 3: scripts/readonly_quality_gate.py (physical read-only invariance + all 6 contamination detectors)
- Gate 4: scripts/apply_owner_decisions.py (in-place refusal, blank-decision skip, append-only remediation_history)
"""

import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import pmc_xml_to_clean_md as gate1  # noqa: E402
import readonly_quality_gate as gate23  # noqa: E402
import apply_owner_decisions as gate4  # noqa: E402


class TestGate1CleanXmlConverter(unittest.TestCase):
    def test_glued_word_digit_separated_and_license_extracted_and_images_ignored(self):
        sample_xml = """<?xml version="1.0" encoding="UTF-8"?>
        <article xmlns:xlink="http://www.w3.org/1999/xlink">
          <front>
            <journal-meta><journal-title-group><journal-title>Green Chemistry</journal-title></journal-title-group></journal-meta>
            <article-meta>
              <article-id pub-id-type="doi">10.1039/test12345</article-id>
              <article-id pub-id-type="pmc">9999999</article-id>
              <title-group><article-title>Test Bio-Based Adhesive</article-title></title-group>
              <pub-date><year>2026</year></pub-date>
              <permissions>
                <license license-type="open-access" xlink:href="https://creativecommons.org/licenses/by/4.0/">
                  <license-p>This article is licensed under Creative Commons Attribution 4.0.</license-p>
                </license>
              </permissions>
            </article-meta>
          </front>
          <body>
            <sec>
              <title>Results</title>
              <p>The MOR values were 38 ± 7, 30.0 ± 7, <italic>and</italic>22 ± 10 MPa for lignin adhesives.<graphic xlink:href="img1.png"/></p>
              <fig><label>Fig. 1</label><caption><p>Lap shear strength reached 12.5 MPa.</p></caption><graphic xlink:href="fig1.tif"/></fig>
            </sec>
          </body>
        </article>
        """
        md, meta = gate1.convert_jats_xml_to_markdown(sample_xml)
        self.assertIn("and 22 ± 10 MPa", md)
        self.assertNotIn("and22", md)
        self.assertNotIn("img1.png", md)
        self.assertNotIn("fig1.tif", md)
        self.assertIn("**Fig. 1 (Caption Text):** Lap shear strength reached 12.5 MPa.", md)
        self.assertEqual(meta["doi"], "10.1039/test12345")
        self.assertEqual(meta["pmcid"], "PMC9999999")
        self.assertEqual(meta["license_url"], "https://creativecommons.org/licenses/by/4.0/")
        self.assertTrue(meta["is_cc_by_open"])


class TestGates2And3ReadOnlyQualityGate(unittest.TestCase):
    def test_catches_all_six_contamination_classes_and_never_modifies_inputs(self):
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            pdir = tmp / "papers" / "P_TEST"
            pdir.mkdir(parents=True)
            report_dir = tmp / "gate_report"

            poisoned_ent = {
                "schema": "polywiki.five_entities.v0.8.1",
                "source_doi": "10.1000/test",
                "entities": {
                    "MaterialComposition": [{"id": "MC-1", "name": "Adhesive A", "evidence_refs": ["EV-1"]}],
                    "ProcessCondition": [{"id": "PC-1", "name": "Acid-catalyzed degradation of polymer", "stage": "processing", "evidence_refs": ["EV-1"]}],
                    "TestProtocol": [{"id": "TP-1", "technique": "lap shear", "evidence_refs": ["EV-1"]}],
                    "PropertyRecord": [
                        # Check 1: leaked review_flag; Check 4: range midpoint 71.35 of 59.7-83.0
                        {"id": "PR-MID", "material": "MC-1", "property": "contact_angle", "value": 71.35, "unit": "°", "review_flag": "leaked", "evidence_refs": ["EV-MID"]},
                        # Check 4: unit conversion 9700 Da from 9.7 kDa
                        {"id": "PR-UNIT", "material": "MC-1", "property": "Mn", "value": 9700, "unit": "Da", "evidence_refs": ["EV-UNIT"]},
                        # Check 2: cross-quantity mismatch 22 MPa vs zein (22-24 kDa)
                        {"id": "PR-XDIM", "material": "MC-1", "property": "MOR", "value": 22, "unit": "MPa", "evidence_refs": ["EV-XDIM"]},
                        # Check 3: table collision (same material+property+empty conditions, distinct values)
                        {"id": "PR-TBL1", "material": "MC-1", "property": "Tg", "value": -48, "unit": "°C", "evidence_refs": ["EV-TBL1"]},
                        {"id": "PR-TBL2", "material": "MC-1", "property": "Tg", "value": -50, "unit": "°C", "evidence_refs": ["EV-TBL2"]},
                        # Clean record with trailing period (must NOT false-alarm!)
                        {"id": "PR-CLEAN", "material": "MC-1", "property": "dispersity", "value": 1.19, "unit": "dimensionless", "evidence_refs": ["EV-UNIT"]},
                    ],
                    "MechanismEvidence": [
                        # Check 5: broadcast fan-out >= 3 MEs sharing PR-CLEAN
                        {"id": "ME-1", "driver": "d1", "response_property": "p", "support_list": ["PR-CLEAN"], "evidence_refs": ["EV-1"]},
                        {"id": "ME-2", "driver": "d2", "response_property": "p", "support_list": ["PR-CLEAN"], "evidence_refs": ["EV-1"]},
                        {"id": "ME-3", "driver": "d3", "response_property": "p", "support_list": ["PR-CLEAN"], "evidence_refs": ["EV-1"]},
                    ],
                },
            }
            evs = [
                {"evidence_id": "EV-1", "source_loc": "Results", "source_excerpt": "Adhesive A prepared in " + "/".join(["C:", "Users", "fixture", "secret.md"])},
                {"evidence_id": "EV-MID", "source_loc": "Table 1", "source_excerpt": "contact angle was 59.7°–83.0°"},
                {"evidence_id": "EV-UNIT", "source_loc": "Methods", "source_excerpt": "M_n,SEC = 9.7 kDa, Ð_M = 1.19."},
                {"evidence_id": "EV-XDIM", "source_loc": "Materials", "source_excerpt": "zein (22–24 kDa, Sigma Aldrich)"},
                {"evidence_id": "EV-TBL1", "source_loc": "Table 1, row A", "source_excerpt": "| A | -48 |"},
                {"evidence_id": "EV-TBL2", "source_loc": "Table 1, row B", "source_excerpt": "| B | -50 |"},
            ]
            ent_p = pdir / "entities.json"
            ev_p = pdir / "evidence.jsonl"
            ent_p.write_text(json.dumps(poisoned_ent, ensure_ascii=False), encoding="utf-8")
            ev_p.write_text("\n".join(json.dumps(e, ensure_ascii=False) for e in evs) + "\n", encoding="utf-8")

            h_ent_before = hashlib.sha256(ent_p.read_bytes()).hexdigest()
            h_ev_before = hashlib.sha256(ev_p.read_bytes()).hexdigest()

            summary = gate23.run_batch_gate(tmp / "papers", report_dir)
            checks_hit = set(summary["by_check"].keys())

            self.assertIn("CHECK1_AUDIT_KEY_LEAK", checks_hit)
            self.assertIn("CHECK2_NUMERIC_MISMATCH_OR_TRUNCATED", checks_hit)
            self.assertIn("CHECK3_TABLE_CONTEXT_COLLISION", checks_hit)
            self.assertIn("CHECK4_RANGE_MIDPOINT_FABRICATED", checks_hit)
            self.assertIn("CHECK4_UNIT_CONVERSION", checks_hit)
            self.assertIn("CHECK5_STAGE_ADVISORY_MISMATCH", checks_hit)
            self.assertIn("CHECK5_ME_BROADCAST_FANOUT", checks_hit)
            self.assertIn("CHECK6_PRIVACY_PATH_LEAK", checks_hit)

            # Verify PR-CLEAN (1.19.) did NOT trigger CHECK2
            detail = json.loads((report_dir / "GATE_FINDINGS_DETAIL.json").read_text(encoding="utf-8"))
            pr_clean_err = [f for f in detail["findings"] if f["target"] == "PropertyRecord::PR-CLEAN" and f["check"] == "CHECK2_NUMERIC_MISMATCH_OR_TRUNCATED"]
            self.assertEqual(pr_clean_err, [])

            # Physical read-only guarantee: exact SHA-256 unchanged!
            self.assertEqual(hashlib.sha256(ent_p.read_bytes()).hexdigest(), h_ent_before)
            self.assertEqual(hashlib.sha256(ev_p.read_bytes()).hexdigest(), h_ev_before)

    def test_inprocess_official_text_evidence_validator_catches_evidence_only_errors(self):
        official_repo = REPO_ROOT.parent / "PolyWiki-Extraction-Skill_official"
        if not (official_repo / "scripts" / "validate_text_evidence.py").exists():
            self.skipTest("Official PolyWiki-Extraction-Skill_official repo not present")
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            pdir = tmp / "papers" / "P_EV_ONLY"
            md_dir = tmp / "mds" / "P_EV_ONLY"
            pdir.mkdir(parents=True)
            md_dir.mkdir(parents=True)
            report_dir = tmp / "gate_report"

            md_path = md_dir / "P_EV_ONLY.md"
            md_path.write_text("# Test Paper\n\nAdhesive A showed lap shear strength of 5.2 MPa.\n", encoding="utf-8")

            # Structurally valid entities.json (0 structural errors), but EV-1 has a non-verbatim excerpt.
            ent = {
                "schema": "polywiki.five_entities.v0.8.1",
                "source_doi": "10.1000/test-ev-only",
                "entities": {
                    "MaterialComposition": [{"id": "MC-1", "name": "Adhesive A", "material_type": "adhesive", "evidence_refs": ["EV-1"]}],
                    "ProcessCondition": [],
                    "TestProtocol": [],
                    "PropertyRecord": [],
                    "MechanismEvidence": [],
                },
            }
            evs = [
                {
                    "evidence_id": "EV-1",
                    "source_file": "P_EV_ONLY.md",
                    "source_kind": "body_text",
                    "source_loc": "Results",
                    "source_excerpt": "This fabricated sentence is NOT in the markdown source.",
                }
            ]
            (pdir / "entities.json").write_text(json.dumps(ent, ensure_ascii=False), encoding="utf-8")
            (pdir / "evidence.jsonl").write_text(json.dumps(evs[0], ensure_ascii=False) + "\n", encoding="utf-8")

            summary = gate23.run_batch_gate(
                tmp / "papers", report_dir, official_repo=official_repo, md_root=tmp / "mds"
            )
            self.assertNotIn("CHECK6_OFFICIAL_VALIDATOR", summary["by_check"])
            self.assertEqual(summary["by_check"].get("CHECK6_TEXT_EVIDENCE_VALIDATOR"), 1)
            detail = json.loads((report_dir / "GATE_FINDINGS_DETAIL.json").read_text(encoding="utf-8"))
            te_finding = [f for f in detail["findings"] if f["check"] == "CHECK6_TEXT_EVIDENCE_VALIDATOR"][0]
            self.assertIn("TEXT_EXCERPT_NOT_IN_INPUT", te_finding["detail"])


class TestGate4ControlledApplier(unittest.TestCase):
    def test_refuses_inplace_and_applies_only_approved_decisions(self):
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            in_dir = tmp / "v1"
            out_dir = tmp / "v2"
            pdir = in_dir / "P1"
            pdir.mkdir(parents=True)
            (pdir / "entities.json").write_text(json.dumps({
                "entities": {
                    "ProcessCondition": [{"id": "PC-1", "stage": "processing"}, {"id": "PC-2", "stage": "processing"}],
                    "PropertyRecord": [], "MechanismEvidence": [],
                }
            }), encoding="utf-8")
            (pdir / "review.json").write_text("{}", encoding="utf-8")

            # Must refuse in-place overwrite
            with self.assertRaises(ValueError):
                gate4.apply_owner_decisions(in_dir, in_dir, [], "owner", "v2")

            decisions = [
                {"paper_id": "P1", "action": "UPDATE_PC_STAGE", "target_id": "PC-1", "new_value": "synthesis", "owner_decision": "APPROVE", "reason": "chemical degradation"},
                {"paper_id": "P1", "action": "UPDATE_PC_STAGE", "target_id": "PC-2", "new_value": "synthesis", "owner_decision": "", "reason": "unapproved blank"},
            ]
            res = gate4.apply_owner_decisions(in_dir, out_dir, decisions, "vanyoungyeah89", "v2")
            self.assertEqual(res["applied"], 1)
            self.assertEqual(res["skipped"], 1)

            # Verify input v1 untouched, output v2 updated ONLY on PC-1 with remediation_history
            in_ent = json.loads((in_dir / "P1" / "entities.json").read_text(encoding="utf-8"))
            out_ent = json.loads((out_dir / "P1" / "entities.json").read_text(encoding="utf-8"))
            out_rev = json.loads((out_dir / "P1" / "review.json").read_text(encoding="utf-8"))
            self.assertEqual(in_ent["entities"]["ProcessCondition"][0]["stage"], "processing")
            self.assertEqual(out_ent["entities"]["ProcessCondition"][0]["stage"], "synthesis")
            self.assertEqual(out_ent["entities"]["ProcessCondition"][1]["stage"], "processing")
            self.assertEqual(len(out_rev["remediation_history"]), 1)
            self.assertEqual(out_rev["remediation_history"][0]["approved_by"], "vanyoungyeah89")

    def test_extended_units_pipe_cells_and_space_thousands(self):
        import round2_fidelity_audit_lib as audit_lib
        # 1. Slash conductivity units (mS/cm, S/cm) and spaced negative exponent (mS cm− 1)
        self.assertTrue(audit_lib.match_value_in_local_excerpt("1.2", "mS/cm", "The conductivity is 1.2 ± 0.1 mS/cm at 25 °C.")["matched"])
        self.assertTrue(audit_lib.match_value_in_local_excerpt("3.1 × 10− 4", "S/cm", "DC ionic conductivity reached 3.1 × 10− 4 S/cm.")["matched"])
        self.assertTrue(audit_lib.match_value_in_local_excerpt("6.44", "mS cm− 1", "Ionic conductivity was 6.44 mS cm− 1 at RT.")["matched"])
        # Cross-quantity rejection must remain strict
        self.assertFalse(audit_lib.match_value_in_local_excerpt("1.2", "mS/cm", "Film thickness was 1.2 mm.")["matched"])
        # 2. Resistivity glued Omega (~273Ω cm)
        self.assertTrue(audit_lib.match_value_in_local_excerpt("~273", "Ω cm", "electrolyte resistivity of ~273Ω cm (Fig. 3a)")["matched"])
        # 3. Time units (s, h) and spaced table row "22 402"
        self.assertTrue(audit_lib.match_value_in_local_excerpt("19.5", "s", "structures were achieved in 19.5 s.")["matched"])
        self.assertTrue(audit_lib.match_value_in_local_excerpt("1200", "h", "exhibits a duration of 1200 h at 5 mA cm^−^2.")["matched"])
        self.assertTrue(audit_lib.match_value_in_local_excerpt("22", "s", "PMMA/APP/S9 22 402 20.4 TTI (s)")["matched"])
        # 4. Space-grouped thousands ("10 113 g mol^-1", "49 600 g mol^–1")
        self.assertTrue(audit_lib.match_value_in_local_excerpt("10 113", "g mol^−1", "| OEG_13-b-DMA_25 | 8100 | 10 113 | 1.10 |")["matched"])
        self.assertTrue(audit_lib.match_value_in_local_excerpt("49 600", "g mol^–1", "Mn = 49 600 g mol^–1 by SEC.")["matched"])
        # 5. Unitless Markdown pipe-table cells must not collide with neighbor columns or captions
        self.assertTrue(audit_lib.match_value_in_local_excerpt(">99", "%", "| G_28-F_100 | >99 | 42 ± 14 | 33 ± 3 | Table 1 (nm)")["matched"])
        self.assertTrue(audit_lib.match_value_in_local_excerpt("86", "Pa", "| G_56-H_144 | 37 400 | 1.12 | 86 | yes |")["matched"])

    def test_gate_supports_top_level_five_entity_arrays_and_reports_entity_counts(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            pdir = root / "papers" / "P_TOP"
            rdir = root / "report"
            pdir.mkdir(parents=True)
            (pdir / "entities.json").write_text(json.dumps({
                "MaterialComposition": [{"id": "MC1", "name": "PMMA", "review_flag": "LEAK"}],
                "ProcessCondition": [],
                "TestProtocol": [],
                "PropertyRecord": [
                    {"id": "PR1", "material": "MC1", "property": "Tg", "value": 999, "unit": "°C", "evidence_refs": ["EV1"]},
                    {"id": "PR2", "material": "MC1", "property": "Angle", "value": 155.7, "unit": "°", "evidence_refs": ["EV2"]},
                ],
                "MechanismEvidence": [],
                "scientifically_verified": False,
                "knowledge_base_approved": False,
            }), encoding="utf-8")
            (pdir / "evidence.jsonl").write_text(
                json.dumps({"evidence_id": "EV1", "source_excerpt": "PMMA exhibited Tg = 105 °C."}) + "\n"
                + json.dumps({"evidence_id": "EV2", "source_excerpt": "Measured bond angle was ≈ 155.7°."}) + "\n",
                encoding="utf-8",
            )
            summary = gate23.run_batch_gate(root / "papers", rdir)
            self.assertEqual(summary["papers_scanned"], 1)
            self.assertEqual(summary["entities_scanned"]["MaterialComposition"], 1)
            self.assertEqual(summary["entities_scanned"]["PropertyRecord"], 2)
            self.assertEqual(summary["entities_scanned"]["total_entities"], 3)
            self.assertGreaterEqual(summary["by_check"].get("CHECK1_AUDIT_KEY_LEAK", 0), 1)
            self.assertGreaterEqual(summary["by_check"].get("CHECK2_NUMERIC_MISMATCH_OR_TRUNCATED", 0), 1)
            self.assertGreaterEqual(summary["by_check"].get("CHECK4_DROPPED_COMPARATOR", 0), 1)


class TestLocalNumericEvidence(unittest.TestCase):
    def check_gate(self, value, unit, excerpt, expected=None):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pr = dict(id="PR", value=value, unit=unit, evidence_refs=["EV"])
            (root / "entities.json").write_text(json.dumps({"PropertyRecord": [pr]}), encoding="utf8")
            ev = dict(evidence_id="EV", source_excerpt=excerpt)
            (root / "evidence.jsonl").write_text(json.dumps(ev), encoding="utf8")
            hits = gate23.audit_single_paper_readonly(root)
            self.assertEqual([h["severity"] for h in hits], [expected] if expected else [], excerpt)

    def test_over_word_boundary(self):
        self.check_gate(70, "%", "They cover 70%")
        self.check_gate(70, "%", "over 70%", "REVIEW")

    def test_table_footnotes_and_parallel_values(self):
        for text in ("12.5^a", "12.5a", "| 12.5[1] |", "| 12.5\n(0.30) | 4 s |"):
            self.check_gate(12.5, "nm", text)
        self.check_gate(7, "days", "7.0 and 6.7 days")
        self.check_gate(12, "nm", "| 12.5a |", "ERROR")
        self.check_gate(12.5, "nm", "| 12.51a |", "ERROR")
        self.check_gate(6, None, "compound 6a", "ERROR")

    def test_scientific_notation(self):
        for value, text in ((120000, "1.2 × 10^5"), (0.001, "10^{-3}"),
                            (15000, "1.5e4"), ("4.8 × 10^–3", "(4.8 ± 0.2) × 10^–3")):
            self.check_gate(value, "Pa", text + " Pa")
        self.check_gate(1.2, "Pa", "1.2 × 10^5 Pa", "ERROR")
        self.check_gate("2 × 10°", "Pa", "| 2 × 10° |", "ERROR")
        self.check_gate(1500, "Pa", "1.5e4 Pa", "ERROR")
        self.check_gate(15000, "Pa", ">1.5e4 Pa", "REVIEW")


if __name__ == "__main__":
    unittest.main(verbosity=2)
