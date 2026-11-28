"""
Regression & Unit Test Suite for PolyWiki Batch004 Round-2 Remediation (OPEN-01 to OPEN-08).
Runs offline with zero LLM API calls and zero modification to official Skill files.
"""

import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import round2_fidelity_audit_lib as lib  # noqa: E402


class TestOpen01LocalEvidenceMatching(unittest.TestCase):
    """OPEN-01 & OPEN-07: Forbid cross-document single-number fuzzy relinking; require unit-compatible local match."""

    def test_and22_mpa_matches_local_mor_sentence(self):
        mor_line = (
            "The modulus of rupture (MOR) values were 38 ± 7, 30.0 ± 7, and22 ± 10 MPa "
            "for the adhesive formulations containing 30, 50, and 70 lignin, respectively (Fig. 4g)."
        )
        res = lib.match_value_in_local_excerpt(22, "MPa", mor_line)
        self.assertTrue(res["matched"], f"Expected local match for and22 ± 10 MPa, got: {res}")
        self.assertEqual(res["matched_literal"], "22")

    def test_and22_mpa_must_never_match_zein_22_24_kda(self):
        zein_line = (
            "Sodium lignosulfonate (DS10, Domsjö, Sweden), softwood kraft lignin (SKL), "
            "zein (22–24 kDa, Sigma Aldrich), sulfuric acid (VWR, Sweden)."
        )
        res = lib.match_value_in_local_excerpt(22, "MPa", zein_line)
        self.assertFalse(res["matched"], "22 MPa must NEVER match 22-24 kDa (different physical quantity)!")

    def test_contact_angle_2deg_must_never_match_air_ring_2mm(self):
        fig5_line = "Here, the scale bar is 1 cm and the width of air ring is set at 2 mm."
        res = lib.match_value_in_local_excerpt("~2", "°", fig5_line)
        self.assertFalse(res["matched"], "~2 ° contact angle must NEVER match 2 mm air ring width!")

    def test_contact_angle_2deg_matches_local_l32_line(self):
        l32_line = (
            "Finally, we used the selective fluorination and plasma treatment to render the surface "
            "with a hybrid wettability, as exemplified by the water contact angles at the central circle "
            "(with a radius RSHL of 15 mm) and surrounding ring, being ~2° and ~162°, respectively."
        )
        res_2 = lib.match_value_in_local_excerpt("~2", "°", l32_line)
        res_162 = lib.match_value_in_local_excerpt("~162", "°", l32_line)
        self.assertTrue(res_2["matched"])
        self.assertTrue(res_162["matched"])
        self.assertEqual(res_2["comparator_in_excerpt"], "~")
        self.assertEqual(res_162["comparator_in_excerpt"], "~")

    def test_local_expansion_never_jumps_across_sections(self):
        md_lines = [
            "Materials: zein (22–24 kDa, Sigma Aldrich).",
            "Results: The modulus of rupture (MOR) values were 38 ± 7, 30.0 ± 7, and22 ± 10 MPa.",
        ]
        # Truncated excerpt from a third unrelated line cannot jump to zein line
        expanded_none = lib.expand_truncated_excerpt_locally("Unrelated methods sentence without value", 22, "MPa", md_lines)
        self.assertIsNone(expanded_none)
        # Valid same-line prefix expansion succeeds on MOR line
        expanded_ok = lib.expand_truncated_excerpt_locally(
            "The modulus of rupture (MOR) values were 38 ± 7,", 22, "MPa", md_lines
        )
        self.assertIsNotNone(expanded_ok)
        self.assertIn("and22 ± 10 MPa", expanded_ok)

    def test_yield_7pct_must_never_match_homodimer_7(self):
        l40_line = (
            "The reaction of 4 with 1,4-diiodoperfluorobutane (5a) on 5 gram scale provided a crude product "
            "that was triturated with dichloromethane to afford 53% of pure 6a as a white solid. "
            "Additional desired product was observed in the supernatant, but recovery was complicated by "
            "the presence of homodimer 7."
        )
        res = lib.match_value_in_local_excerpt(7.0, "%", l40_line)
        self.assertFalse(res["matched"], "7.0% yield must NEVER match compound label 'homodimer 7'!")


class TestOpen02ProcessStageAdvisory(unittest.TestCase):
    """OPEN-02: Official CURRENT.md §3 stage boundaries & no silent mutation."""

    def test_chemical_degradation_and_transamidation_are_synthesis(self):
        pc_deg = {"id": "PC-acidic-degradation", "name": "Acid-catalyzed degradation of ABA-50 in toluene at 60 °C", "stage": None}
        pc_tr = {"id": "PC-MODEL-TRANSAMIDATION", "name": "Ti1-catalyzed coordination transamidation of BH with CLA", "stage": None}
        r1 = lib.suggest_stage_for_review(pc_deg)
        r2 = lib.suggest_stage_for_review(pc_tr)
        self.assertEqual(r1["suggested_stage"], "synthesis")
        self.assertEqual(r2["suggested_stage"], "synthesis")
        # Must NEVER mutate input dict silently
        self.assertIsNone(pc_deg["stage"])
        self.assertIsNone(pc_tr["stage"])

    def test_posttreatment_and_storage_are_post_treatment(self):
        pc_oven = {"id": "PC_posttreatment_80C_residual_monomer_removal", "name": "80 C oven to remove residual monomers after polymerization"}
        pc_store = {"id": "PC-shelf-storage", "name": "Shelf storage of as-prepared emulsions at room temperature"}
        self.assertEqual(lib.suggest_stage_for_review(pc_oven)["suggested_stage"], "post-treatment")
        self.assertEqual(lib.suggest_stage_for_review(pc_store)["suggested_stage"], "post-treatment")

    def test_physical_self_assembly_is_processing(self):
        pc_mic = {"id": "PC-spherical-micelles", "name": "solvent switch preparation of spherical micelles"}
        self.assertEqual(lib.suggest_stage_for_review(pc_mic)["suggested_stage"], "processing")

    def test_dual_chemical_and_physical_is_ambiguous_for_human_review(self):
        pc_dual = {"id": "PC_F30_Fe3O4C_prep", "name": "UV photopolymerization in mold with magnetic alignment casting"}
        r = lib.suggest_stage_for_review(pc_dual)
        self.assertEqual(r["status"], "AMBIGUOUS_PENDING_HUMAN_REVIEW")
        self.assertIsNone(r["suggested_stage"])


class TestOpen03MechanismSupportLinkage(unittest.TestCase):
    """OPEN-03: Forbid lexical-similarity automatic linkage; allow empty support_list."""

    def test_prunes_unverified_lexical_links_and_allows_empty(self):
        me = {"id": "ME-preload-water-exclusion-adhesion"}
        lexical_candidates = ["PR-PAE13T-adhesion-glass", "PR-PAE13T-adhesion-iron"]
        res = lib.validate_me_support_linkage(me, lexical_candidates, explicit_text_linked_pr_ids=set())
        self.assertEqual(res["retained_support_list"], [])
        self.assertEqual(res["rejected_unverified_links"], lexical_candidates)
        self.assertTrue(res["empty_allowed"])

    def test_retains_only_explicit_text_supported_links(self):
        me = {"id": "ME-metal-coordination-bond-energy"}
        candidates = ["PR-PAE13T-adhesion-iron", "PR-PAE13T-adhesion-pigskin", "PR-PAE13TC05-adhesion-energy-rubber"]
        explicit = {"PR-PAE13T-adhesion-iron", "PR-PAE13T-adhesion-pigskin"}
        res = lib.validate_me_support_linkage(me, candidates, explicit_text_linked_pr_ids=explicit)
        self.assertEqual(res["retained_support_list"], ["PR-PAE13T-adhesion-iron", "PR-PAE13T-adhesion-pigskin"])
        self.assertEqual(res["rejected_unverified_links"], ["PR-PAE13TC05-adhesion-energy-rubber"])


class TestOpen04RegexParserPositiveNegativeBoundary(unittest.TestCase):
    """OPEN-04: Positive, negative, and boundary tests for numeric, punctuation, sign, comparator, and Unicode parsing."""

    def test_five_regex_false_positives_now_pass(self):
        # 1. >2000 with trailing period
        r1 = lib.match_value_in_local_excerpt(">2000", "", "which achieves a high on-off ratio over 2000.")
        self.assertTrue(r1["matched"])
        self.assertEqual(r1["comparator_in_excerpt"], "over")
        self.assertEqual(r1["comparator_in_value"], ">")

        # 2. Spaced Unicode minus: − 11.56
        r2 = lib.match_value_in_local_excerpt("−11.56", "kcal mol^-1", "a heterogeneous ionic H-bond (N-H···O = S, binding energy ΔE = − 11.56 kcal mol^−1)")
        self.assertTrue(r2["matched"])

        # 3. 94. with sentence period
        r3 = lib.match_value_in_local_excerpt(94, "", "Therefore, the total penalty was 6 points, giving an Eco-scale score of 94.")
        self.assertTrue(r3["matched"])
        self.assertEqual(r3["matched_literal"], "94")

        # 4. 1.19. with sentence period
        r4 = lib.match_value_in_local_excerpt(1.19, "dimensionless", "M_n,SEC = 9.7 kDa, Ð_M = 1.19.")
        self.assertTrue(r4["matched"])
        self.assertEqual(r4["matched_literal"], "1.19")

        # 5. 1.27. with sentence period
        r5 = lib.match_value_in_local_excerpt(1.27, "dimensionless", "M_n,SEC = 61.7 kDa, Ð_M = 1.27.")
        self.assertTrue(r5["matched"])
        self.assertEqual(r5["matched_literal"], "1.27")

    def test_unicode_middle_dot_scientific_notation(self):
        ex_greek = "the calculated temperature coefficient of resistances (TCRs) were ≈1.79\u038710^−3 °C^−1, and 2.79\u038710^−3 °C^−1, respectively."
        r_a = lib.match_value_in_local_excerpt(0.00179, "°C^-1", ex_greek)
        r_b = lib.match_value_in_local_excerpt(0.00279, "°C^-1", ex_greek)
        self.assertTrue(r_a["matched"])
        self.assertEqual(r_a["comparator_in_excerpt"], "≈")
        self.assertTrue(r_b["matched"])

        ex_mid = "to 2.78 \u00b7 10^−3 S cm^−1 at 85°C"
        r_c = lib.match_value_in_local_excerpt(0.00278, "S cm-1", ex_mid)
        self.assertTrue(r_c["matched"])

    def test_composite_comparator_preserved(self):
        ex = "withstand higher shear strain before failure (up to ∼70% strain at break)"
        r = lib.match_value_in_local_excerpt(70, "%", ex)
        self.assertTrue(r["matched"])
        self.assertEqual(r["comparator_in_excerpt"], "up to ∼")

    def test_negative_three_ai_arithmetic_derivations_still_rejected(self):
        # 1. 100 - 10 = 90%
        self.assertFalse(lib.match_value_in_local_excerpt(90, "%", "The maximum adhesion force decreases by only about 10% after 50 cycles.")["matched"])
        # 2. 150 times -> 15000%
        self.assertFalse(lib.match_value_in_local_excerpt(15000, "%", "A piece of copolymer was stretched into 150 times its original length without breaking")["matched"])
        # 3. 9 * 1.1 = 9.9 J m^-2
        self.assertFalse(lib.match_value_in_local_excerpt(9.9, "J m^-2", "ca. nine times higher that of the spherical particles (1.1 J m^−2)")["matched"])

    def test_boundary_positive_must_not_match_spaced_negative(self):
        ex = "binding energy ΔE = − 11.56 kcal mol^−1"
        self.assertFalse(lib.match_value_in_local_excerpt(11.56, "kcal mol^-1", ex)["matched"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
