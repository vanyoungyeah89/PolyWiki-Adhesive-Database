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
                {"evidence_id": "EV-1", "source_loc": "Results", "source_excerpt": "Adhesive A prepared in C:\\Users\\Administrator\\secret.md"},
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


if __name__ == "__main__":
    unittest.main(verbosity=2)
