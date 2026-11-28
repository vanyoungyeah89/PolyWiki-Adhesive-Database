"""
PolyWiki Batch004 Round-2 Deterministic Fidelity Audit & Matching Library.

Strictly adheres to PolyFT/PolyWiki-Extraction-Skill v1.0-rc2 (Commit a5852abc7457fa745e732d5116ff9274fdf849ba)
SKILL.md and specification/CURRENT.md:
- SUPPLIED-CORPUS TEXT ONLY (no image reading, no OCR, no unprovided SI).
- Five-entity & three-stage scientific model unchanged.
- Strictly forbids cross-document single-number fuzzy evidence relinking (OPEN-01 / OPEN-07).
- Strictly forbids silent keyword-based stage mutation (OPEN-02).
- Strictly forbids lexical-similarity automatic MechanismEvidence.support_list linkage (OPEN-03).
- Fixes numeric/comparator/punctuation/Unicode-scientific-notation regex parsing (OPEN-04).
"""

from __future__ import annotations

import math
import re
import unicodedata
from dataclasses import dataclass
from typing import Any

# Physical-dimension families used to reject cross-quantity false matches (e.g. MPa vs kDa, ° vs mm)
UNIT_DIMENSIONS: dict[str, str] = {
    "pa": "stress", "kpa": "stress", "mpa": "stress", "gpa": "stress", "n/mm2": "stress", "n mm-2": "stress",
    "da": "molar_mass", "kda": "molar_mass", "g/mol": "molar_mass", "kg/mol": "molar_mass", "g mol-1": "molar_mass", "kg mol-1": "molar_mass",
    "°": "angle", "deg": "angle", "degree": "angle", "degrees": "angle",
    "nm": "length", "um": "length", "µm": "length", "μm": "length", "mm": "length", "cm": "length", "m": "length",
    "n": "force", "mn": "force", "kn": "force",
    "j/m2": "energy_area", "j m-2": "energy_area", "n/m": "energy_area", "n m-1": "energy_area", "n/cm": "energy_area", "n cm-1": "energy_area",
    "%": "percent", "wt%": "percent", "mol%": "percent", "vol%": "percent",
    "°c": "temperature", "k": "temperature",
    "s": "time", "ms": "time", "min": "time", "h": "time", "hr": "time", "day": "time", "days": "time",
    "s/cm": "conductivity", "s cm-1": "conductivity", "ms/cm": "conductivity", "ms cm-1": "conductivity",
    "kcal/mol": "molar_energy", "kcal mol-1": "molar_energy", "kj/mol": "molar_energy", "kj mol-1": "molar_energy",
    "°c-1": "tcr", "k-1": "tcr",
    "dimensionless": "dimensionless", "": "dimensionless",
}

# Glued English function words observed in PMC JATS XML -> Markdown conversion (e.g., "and22 ± 10 MPa")
GLUED_WORD_PREFIXES = ("and", "or", "to", "of", "at", "by", "in", "as", "from", "with", "about", "around", "over", "under", "than")

# Chemical/label words immediately preceding a standalone integer that identify a compound/figure, NOT a measurement
NON_MEASUREMENT_LABELS = ("homodimer", "compound", "sample", "monomer", "polymer", "entry", "figure", "fig", "table", "scheme", "route", "quadrant", "group", "type", "step", "state", "cycle")

COMPARATOR_PATTERN = re.compile(
    r"(up\s+to\s*[~≈∼]?|more\s+than\s*[~≈∼]?|less\s+than\s*[~≈∼]?|at\s+least\s*[~≈∼]?|"
    r"over\s*[~≈∼]?|around\s*[~≈∼]?|about\s*[~≈∼]?|approximately\s*[~≈∼]?|ca\.\s*[~≈∼]?|"
    r"≥|≤|>=|<=|>|<|≈|~|∼)",
    re.I,
)


@dataclass(frozen=True)
class ParsedNumberToken:
    value: float
    raw_literal: str
    start: int
    end: int
    trailing_unit_snippet: str
    comparator: str | None
    is_compound_label: bool


def normalize_math_text(s: str) -> str:
    """Normalize Unicode dashes, spaces, and superscript markers without destroying sentence punctuation."""
    s = unicodedata.normalize("NFKC", str(s))
    s = (
        s.replace("\u2212", "-")   # Unicode minus −
        .replace("\u2013", "-")    # en-dash –
        .replace("\u2014", "-")    # em-dash —
        .replace("\u2009", " ")    # thin space
        .replace("\u00a0", " ")    # NBSP
        .replace("\u2005", " ")    # four-per-em space
    )
    # Remove thousands commas inside digits (e.g. 15,000 -> 15000)
    s = re.sub(r"(\d),(\d{3})(?!\d)", r"\1\2", s)
    s = re.sub(r"(\d),(\d{3})(?!\d)", r"\1\2", s)
    return s


def canonical_unit_dimension(unit: str | None) -> str | None:
    if unit is None:
        return None
    u = normalize_math_text(unit).strip().lower()
    u = re.sub(r"\^", "", u)
    u = re.sub(r"\s+", " ", u)
    if u in UNIT_DIMENSIONS:
        return UNIT_DIMENSIONS[u]
    # Handle slash/space variants
    u_compact = u.replace(" ", "")
    for k, dim in UNIT_DIMENSIONS.items():
        if k and k.replace(" ", "") == u_compact:
            return dim
    return None


def _is_compound_label_before(text: str, start: int) -> bool:
    prefix = text[max(0, start - 24):start].lower().rstrip()
    for lbl in NON_MEASUREMENT_LABELS:
        if re.search(rf"\b{lbl}\.?$", prefix):
            return True
    return False


def _detect_preceding_comparator(text: str, start: int) -> str | None:
    window = text[max(0, start - 24):start]
    m = re.search(
        r"(up\s+to\s*[~≈∼]?|more\s+than\s*[~≈∼]?|less\s+than\s*[~≈∼]?|at\s+least\s*[~≈∼]?|"
        r"over\s*[~≈∼]?|around\s*[~≈∼]?|about\s*[~≈∼]?|approximately\s*[~≈∼]?|ca\.\s*[~≈∼]?|"
        r"≥|≤|>=|<=|>|<|≈|~|∼)\s*$",
        window,
        re.I,
    )
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else None


def extract_numbers_with_context(text: str) -> list[ParsedNumberToken]:
    """
    Deterministic numeric parser fixing OPEN-04 bugs:
    1. Allows trailing sentence periods (e.g. '94.', '1.19.', '1.27.', 'over 2000.') without eating '.'.
    2. Recognizes negative numbers with whitespace between minus and digits (e.g. 'ΔE = − 11.56 kcal mol^-1').
    3. Recognizes Unicode scientific-notation multipliers ('×', '·' U+00B7, '·' U+0387, '*', 'x').
    4. Handles PMC XML glued English function words (e.g. 'and22 ± 10 MPa') while flagging compound labels ('homodimer 7').
    """
    t = normalize_math_text(text)
    tokens: list[ParsedNumberToken] = []
    occupied_spans: list[tuple[int, int]] = []

    def overlaps(s: int, e: int) -> bool:
        return any(not (e <= os_ or s >= oe_) for os_, oe_ in occupied_spans)

    # 1. Scientific notation with × / x / X / * / · (U+00B7) / · (U+0387)
    sci_re = re.compile(
        r"(?<![A-Za-z0-9.])(-\s*\d+(?:\.\d+)?|\d+(?:\.\d+)?)\s*[×xX*·\u00b7\u0387]\s*10\s*\^?\s*([+-]?\s*\d{1,2})(?!\d)"
    )
    for m in sci_re.finditer(t):
        try:
            mant = float(re.sub(r"\s+", "", m.group(1)))
            exp = int(re.sub(r"\s+", "", m.group(2)))
            val = mant * (10.0 ** exp)
            s, e = m.start(), m.end()
            occupied_spans.append((s, e))
            tokens.append(ParsedNumberToken(
                value=val,
                raw_literal=m.group(0),
                start=s,
                end=e,
                trailing_unit_snippet=t[e:e + 24].strip(),
                comparator=_detect_preceding_comparator(t, s),
                is_compound_label=_is_compound_label_before(t, s),
            ))
        except Exception:
            pass

    # 2. Spaced negative sign numbers: e.g. "= - 11.56" or "ΔE = - 11.56" (only when preceded by operator/start/space)
    neg_spaced_re = re.compile(r"(?:(?<=^)|(?<=[=(\[:,\s]))-\s+(\d+(?:\.\d+)?)(?!(?:\.\d|\d))")
    for m in neg_spaced_re.finditer(t):
        s, e = m.start(), m.end()
        if overlaps(s, e):
            continue
        val = -float(m.group(1))
        occupied_spans.append((s, e))
        tokens.append(ParsedNumberToken(
            value=val,
            raw_literal=m.group(0),
            start=s,
            end=e,
            trailing_unit_snippet=t[e:e + 24].strip(),
            comparator=_detect_preceding_comparator(t, s),
            is_compound_label=False,
        ))

    # 3. Standard numbers (allowing sentence-ending '.' via negative lookahead `(?!(?:\.\d|\d))`!)
    # Also supports XML-glued function words like "and22" via explicit prefix check.
    plain_re = re.compile(r"(-?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?)(?!(?:\.\d|\d))")
    for m in plain_re.finditer(t):
        s, e = m.start(), m.end()
        if overlaps(s, e):
            continue
        # Check left boundary: allow non-alnum OR known glued function word (e.g. "and22")
        if s > 0 and (t[s - 1].isalnum() or t[s - 1] == "."):
            if t[s - 1].isalpha():
                left_word_m = re.search(r"([A-Za-z]+)$", t[:s])
                if not (left_word_m and left_word_m.group(1).lower() in GLUED_WORD_PREFIXES):
                    continue
            else:
                continue
        raw_num = m.group(1)
        # Do not treat a hyphen in a range like "60%-70%" as negative only — emit unsigned too
        val = float(raw_num)
        comp = _detect_preceding_comparator(t, s)
        is_lbl = _is_compound_label_before(t, s)
        # If directly followed by a letter like "6a" (chemical compound label), mark as compound label
        if e < len(t) and t[e].isalpha() and not re.match(r"^(kda|da|mpa|kpa|gpa|pa|nm|um|µm|μm|mm|cm|mn|kn|mg|kg|ms|min|hr|wt|mol|vol|hz|khz|mhz|v|mv|kv|a|ma|na|w|mw|kw|j|kj|mj|k|c|s|h|g|n|m)\b", t[e:e + 6], re.I):
            is_lbl = True
        trail = t[e:e + 24].strip()
        # Check if '-' is actually a range dash (preceded immediately by digit/unit without operator)
        if raw_num.startswith("-") and s > 0 and (t[s - 1].isdigit() or t[s - 1] in "%°"):
            tokens.append(ParsedNumberToken(
                value=abs(val), raw_literal=raw_num[1:], start=s + 1, end=e,
                trailing_unit_snippet=trail, comparator=None, is_compound_label=is_lbl,
            ))
        else:
            tokens.append(ParsedNumberToken(
                value=val, raw_literal=raw_num, start=s, end=e,
                trailing_unit_snippet=trail, comparator=comp, is_compound_label=is_lbl,
            ))
            # If raw_num started with '-' inside a spaced range like "22 - 24 kDa", also note unsigned magnitude only when preceded by digit
            if raw_num.startswith("-") and re.search(r"\d\s*$", t[:s]):
                tokens.append(ParsedNumberToken(
                    value=abs(val), raw_literal=raw_num[1:], start=s + 1, end=e,
                    trailing_unit_snippet=trail, comparator=None, is_compound_label=is_lbl,
                ))

    return tokens


def parse_target_value_and_comparator(val_raw: Any) -> tuple[float | None, str | None]:
    """Extract numeric float and any leading comparator from a PropertyRecord.value."""
    if isinstance(val_raw, (int, float)):
        return float(val_raw), None
    s = normalize_math_text(str(val_raw)).strip()
    comp_m = re.match(r"^(≥|≤|>=|<=|>|<|≈|~|∼|up\s+to|over|around|about|approximately|ca\.|more\s+than|less\s+than|at\s+least)\s*", s, re.I)
    comp = comp_m.group(1).strip() if comp_m else None
    rest = s[comp_m.end():].strip() if comp_m else s
    toks = extract_numbers_with_context(rest)
    if toks:
        return toks[0].value, comp
    return None, comp


def _snippet_has_compatible_unit(target_dim: str | None, text: str, token: ParsedNumberToken) -> bool:
    """
    Verify physical-quantity/unit compatibility around a matched number token.
    Prevents cross-quantity false matches such as '22 MPa' matching '22-24 kDa' or '2°' matching '2 mm'.
    """
    if not target_dim or target_dim == "dimensionless":
        return True
    # Inspect local window after token (up to 40 chars, stopping at sentence break)
    after = normalize_math_text(text[token.end:token.end + 48])
    after = after.split(". ")[0]
    # Find explicit unit words in the immediate local span
    unit_hits = re.findall(
        r"(kda|da|mpa|kpa|gpa|(?<![a-z])pa(?![a-z])|kcal\s*mol\^?-?1|kj\s*mol\^?-?1|s\s*cm\^?-?1|ms\s*cm\^?-?1|"
        r"j\s*m\^?-?2|n\s*m\^?-?1|n\s*cm\^?-?1|°c\^?-?1|°c|°|%|wt%|mol%|nm|µm|μm|mm|cm|mn|kn|(?<![a-z])n(?![a-z]))",
        after,
        re.I,
    )
    if not unit_hits:
        # Check same sentence/clause for target dimension if it's a comma-separated list like "38 ± 7, 30.0 ± 7, and22 ± 10 MPa"
        clause = normalize_math_text(text[max(0, token.start - 40):token.end + 80])
        unit_hits = re.findall(
            r"(kda|da|mpa|kpa|gpa|(?<![a-z])pa(?![a-z])|kcal\s*mol\^?-?1|kj\s*mol\^?-?1|s\s*cm\^?-?1|ms\s*cm\^?-?1|"
            r"j\s*m\^?-?2|n\s*m\^?-?1|n\s*cm\^?-?1|°c\^?-?1|°c|°|%|wt%|mol%|nm|µm|μm|mm|cm|mn|kn)",
            clause,
            re.I,
        )
    if not unit_hits:
        return True  # Unitless local clause (e.g. table cell where unit is in column header)
    hit_dims = {canonical_unit_dimension(u) for u in unit_hits if canonical_unit_dimension(u)}
    return target_dim in hit_dims


def match_value_in_local_excerpt(
    target_val: Any,
    target_unit: str | None,
    excerpt: str,
    rel_tol: float = 1e-3,
) -> dict[str, Any]:
    """
    Check whether target_val (+ unit dimension) literally appears in the local source_excerpt.
    NEVER searches outside the provided local excerpt (cross-document single-number relinking is forbidden).
    """
    num, val_comp = parse_target_value_and_comparator(target_val)
    if num is None:
        return {"matched": False, "reason": "NON_NUMERIC_TARGET"}
    target_dim = canonical_unit_dimension(target_unit)
    tokens = extract_numbers_with_context(excerpt)
    for tok in tokens:
        if tok.is_compound_label:
            continue
        close = (num == 0 and tok.value == 0) or (num != 0 and math.isclose(num, tok.value, rel_tol=rel_tol, abs_tol=1e-12))
        if not close:
            continue
        if not _snippet_has_compatible_unit(target_dim, excerpt, tok):
            continue
        return {
            "matched": True,
            "matched_literal": tok.raw_literal,
            "comparator_in_excerpt": tok.comparator,
            "comparator_in_value": val_comp,
            "target_dimension": target_dim,
        }
    return {
        "matched": False,
        "reason": "NO_UNIT_COMPATIBLE_LITERAL_MATCH_IN_LOCAL_EXCERPT",
        "target_value": num,
        "target_dimension": target_dim,
    }


def expand_truncated_excerpt_locally(
    truncated_excerpt: str,
    target_val: Any,
    target_unit: str | None,
    md_lines: list[str],
) -> str | None:
    """
    Safe local-only excerpt expansion (OPEN-01 / OPEN-07 fix):
    ONLY expands when `truncated_excerpt` is an actual substring of a single line in `md_lines`
    AND that SAME line contains a unit-compatible literal match for `target_val`.
    Cross-section / cross-document single-number relinking is STRICTLY FORBIDDEN and returns None.
    """
    ex_norm = " ".join(normalize_math_text(truncated_excerpt).split())
    if len(ex_norm) < 12:
        return None
    for line in md_lines:
        ln_norm = " ".join(normalize_math_text(line).split())
        if ex_norm in ln_norm and len(line.strip()) > len(truncated_excerpt.strip()):
            res = match_value_in_local_excerpt(target_val, target_unit, line)
            if res["matched"]:
                return line.strip()
    return None


def suggest_stage_for_review(pc: dict[str, Any]) -> dict[str, Any]:
    """
    OPEN-02 compliant advisory classifier aligned strictly with official specification/CURRENT.md §3.
    NEVER mutates `pc` in place; returns a review advisory dict ONLY.
    Dual-nature boundary processes (e.g., in-situ photopolymerization during molding/bonding) are flagged
    as AMBIGUOUS_PENDING_HUMAN_REVIEW instead of guessed.
    """
    txt = (str(pc.get("id", "")) + " " + str(pc.get("name", "")) + " " + str(pc.get("description", ""))).lower()
    has_chem = any(k in txt for k in (
        "polymeriz", "copolymeriz", "synthes", "depolymeriz", "methanolysis", "alcoholysis",
        "hydrolysis", "solvolysis", "transamidat", "transesterif", "esterif", "degradat",
        "chemical recycling", "monomer recovery", "rop ", "rocop", "raft", "atrp", "upcycling",
    ))
    has_phys = any(k in txt for k in (
        "cast", "mold", "melt-press", "hot-press", "extrud", "coat", "micelle", "platelet",
        "cdsa", "solvent switch", "self-assembly", "electrospin", "transfer", "coin cell",
    ))
    has_post = any(k in txt for k in (
        "posttreatment", "post-treatment", "residual monomer", "shelf storage", "stored at",
        "aging", "anneal", "immersion", "swelling", "detachment", "debond", "self-healing",
        "phase switch", "solvent exchange",
    ))

    # Post-polymerization explicit phrase ("after polymerization ... oven ... remove residual monomers")
    if "residual monomer" in txt or "posttreatment" in txt or "post-treatment" in txt or "shelf storage" in txt or "water_immersion" in txt:
        return {"suggested_stage": "post-treatment", "status": "ADVISORY_ONLY", "basis": "CURRENT.md_sec3_post_treatment", "mutated": False}
    if has_chem and has_phys:
        return {"suggested_stage": None, "status": "AMBIGUOUS_PENDING_HUMAN_REVIEW", "basis": "DUAL_CHEMICAL_AND_PHYSICAL_BOUNDARY", "mutated": False}
    if has_chem:
        return {"suggested_stage": "synthesis", "status": "ADVISORY_ONLY", "basis": "CURRENT.md_sec3_synthesis_includes_chemical_conversion", "mutated": False}
    if has_phys and not has_post:
        return {"suggested_stage": "processing", "status": "ADVISORY_ONLY", "basis": "CURRENT.md_sec3_physical_processing_or_assembly", "mutated": False}
    if has_post:
        return {"suggested_stage": "post-treatment", "status": "ADVISORY_ONLY", "basis": "CURRENT.md_sec3_post_treatment", "mutated": False}
    return {"suggested_stage": None, "status": "AMBIGUOUS_PENDING_HUMAN_REVIEW", "basis": "NO_UNAMBIGUOUS_RULE_MATCH", "mutated": False}


def validate_me_support_linkage(
    me: dict[str, Any],
    candidate_pr_ids: list[str],
    explicit_text_linked_pr_ids: set[str] | None = None,
) -> dict[str, Any]:
    """
    OPEN-03 compliant MechanismEvidence support_list policy gate:
    - Lexical-similarity automatic linkage is FORBIDDEN.
    - Only PR IDs explicitly corroborated by author text in the mechanism's source evidence may be retained.
    - Empty support_list ([]) is explicitly valid and expected for qualitative or figure-only mechanisms.
    """
    explicit = explicit_text_linked_pr_ids or set()
    kept = [pid for pid in candidate_pr_ids if pid in explicit]
    rejected = [pid for pid in candidate_pr_ids if pid not in explicit]
    return {
        "me_id": me.get("id"),
        "retained_support_list": kept,
        "rejected_unverified_links": rejected,
        "empty_allowed": True,
        "lexical_auto_linking_forbidden": True,
    }
