"""
Gates 2 & 3: Strictly Read-Only 6-Check Anti-Contamination Quality Gate.

ARCHITECTURAL GUARANTEE (Gate 2):
- This script is PHYSICALLY READ-ONLY on all paper input directories.
- It NEVER writes, modifies, or deletes `entities.json`, `evidence.jsonl`, `review.json`, or `source_manifest.json`.
- It ONLY writes audit reports into the user-specified external `--report-dir`:
  1. GATE_SUMMARY.md
  2. ONE_PAGE_OWNER_DECISION_QUEUE.csv (blank Owner_Decision column for human sign-off)
  3. GATE_FINDINGS_DETAIL.json

Six Deterministic Checks (Zero LLM API calls):
  1. Audit-key / line-number leak check in entities.json (review_flag, source_loc, _L53, etc.)
  2. Numeric literal + physical-dimension fidelity check (via round2_fidelity_audit_lib)
  3. Table row/column collision check (identical material+property+empty conditions -> multiple distinct values)
  4. Range midpoint fabrication, 10^k unit conversion, and dropped comparator check
  5. ProcessCondition.stage missing/advisory check + ME.support_list broadcast fan-out check (>= 3 MEs sharing same PR)
  6. Official validate_current.py (+ optional validate_text_evidence.py) + privacy / local-path leak scan
"""

from __future__ import annotations

import argparse
import csv
import importlib.util
import json
import math
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone, timedelta
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any

_OFFICIAL_TE_VALIDATOR_CACHE: dict[Path, Any] = {}

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
import round2_fidelity_audit_lib as audit_lib  # noqa: E402

FORBIDDEN_ENTITY_KEYS = {
    "review_flag", "review_level", "review_decision",
    "source_loc", "source_column_literal", "chemical_identity_v04",
}
LINE_SUFFIX_RE = re.compile(r"_L\d+\b")

UNIT_SCALE_PAIRS = [
    ("Da", "kDa", 1e-3), ("kDa", "Da", 1e3),
    ("Pa", "kPa", 1e-3), ("kPa", "MPa", 1e-3), ("MPa", "GPa", 1e-3),
    ("GPa", "MPa", 1e3), ("MPa", "kPa", 1e3),
    ("nm", "μm", 1e-3), ("nm", "µm", 1e-3), ("µm", "mm", 1e-3), ("μm", "mm", 1e-3),
    ("mg", "g", 1e-3), ("g", "kg", 1e-3), ("kg", "g", 1e3),
    ("mN", "N", 1e-3), ("mJ", "J", 1e-3), ("mW", "W", 1e-3),
]

PRIVACY_PATTERNS = [
    ("WIN_USERS_PATH", re.compile(r"[A-Za-z]:\\Users\\|[A-Za-z]:/Users/", re.I)),
    ("WIN_LOCAL_WORKSPACE", re.compile(r"[A-Za-z]:\\(?:study|work|Users)\\|[A-Za-z]:/(?:study|work|Users)/", re.I)),
    ("ADMIN_USER", re.compile(r"Administrator", re.I)),
    ("GDRIVE_CN_SYNC", re.compile("\u6211\u7684\u4e91\u7aef\u786c\u76d8")),
    ("API_KEY", re.compile(r"sk-[A-Za-z0-9]{16,}")),
]


def _load_ev_list(ev_path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    if not ev_path.exists():
        return rows
    for ln in ev_path.read_text(encoding="utf-8").splitlines():
        if ln.strip():
            rows.append(json.loads(ln))
    return rows


def _load_ev_map(ev_path: Path) -> dict[str, dict[str, Any]]:
    res: dict[str, dict[str, Any]] = {}
    for o in _load_ev_list(ev_path):
        res[o.get("evidence_id") or o.get("id")] = o
    return res


def _load_official_text_evidence_validator(official_repo: Path):
    """Load official validate_text_evidence() in-process without writing __pycache__."""
    resolved = official_repo.resolve()
    if resolved in _OFFICIAL_TE_VALIDATOR_CACHE:
        return _OFFICIAL_TE_VALIDATOR_CACHE[resolved]
    mod_path = resolved / "scripts" / "validate_text_evidence.py"
    if not mod_path.exists():
        raise FileNotFoundError(f"Official validate_text_evidence.py not found: {mod_path}")
    prev_dont_write = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec = importlib.util.spec_from_file_location("_official_validate_text_evidence", mod_path)
        if spec is None or spec.loader is None:
            raise ImportError(f"Cannot create module spec for {mod_path}")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        fn = getattr(mod, "validate_text_evidence")
    finally:
        sys.dont_write_bytecode = prev_dont_write
    _OFFICIAL_TE_VALIDATOR_CACHE[resolved] = fn
    return fn


def _detect_midpoint(target_f: float, text: str) -> tuple[float, float] | None:
    t = audit_lib.normalize_math_text(text)
    for m in re.finditer(r"(-?\d+(?:\.\d+)?)\s*(?:°|%|nm|µm|μm|mm|kPa|MPa|°C|K|h|min|s)?\s*[-~to]+\s*(-?\d+(?:\.\d+)?)", t):
        try:
            a, b = float(m.group(1)), float(m.group(2))
            if a != b and math.isclose(target_f, (a + b) / 2.0, rel_tol=1e-3, abs_tol=1e-6):
                return (a, b)
        except Exception:
            pass
    return None


def _detect_unit_conversion(target_f: float, unit: str | None, text: str) -> tuple[float, str, str] | None:
    if not unit:
        return None
    t = audit_lib.normalize_math_text(text)
    u_clean = audit_lib.normalize_math_text(unit).strip().lower()
    for from_u, to_u, factor in UNIT_SCALE_PAIRS:
        if u_clean == audit_lib.normalize_math_text(from_u).lower():
            scaled = target_f * factor
            pat_u = re.escape(audit_lib.normalize_math_text(to_u))
            for m in re.finditer(rf"(-?\d+(?:\.\d+)?)\s*{pat_u}(?![A-Za-z])", t, re.I):
                try:
                    lit_v = float(m.group(1))
                    if math.isclose(scaled, lit_v, rel_tol=1e-3, abs_tol=1e-9):
                        return (lit_v, to_u, m.group(0))
                except Exception:
                    pass
    return None


FIVE_ENTITY_KEYS = (
    "MaterialComposition",
    "ProcessCondition",
    "TestProtocol",
    "PropertyRecord",
    "MechanismEvidence",
)


def _extract_entities_dict(ent: dict[str, Any]) -> dict[str, list[Any]]:
    """Support both wrapped (`ent['entities']`) and top-level 5-entity array layouts."""
    inner = ent.get("entities")
    if isinstance(inner, dict):
        return {k: inner[k] for k in FIVE_ENTITY_KEYS if isinstance(inner.get(k), list)}
    return {k: ent[k] for k in FIVE_ENTITY_KEYS if isinstance(ent.get(k), list)}


def _numeric_context(text: str) -> str:
    """Normalize notation only in a working copy of the local evidence."""
    text = audit_lib.normalize_math_text(text)
    text = re.sub(r"10\s*\^\s*\{([+-]?\d+)\}", r"10^\1", text)
    text = re.sub(r"\(([-+]?\d+(?:\.\d+)?)\s*±\s*\d+(?:\.\d+)?\)(?=\s*[×x·*]\s*10\^)", r"\1", text)
    text = re.sub(r"(?<![\w.])(-?\d+(?:\.\d+)?)\s*[×xX·*]\s*10\^([+-]?\d+)", r"\1e\2", text)
    text = re.sub(r"(?<![\w.])10\^([+-]?\d+)", r"1e\1", text)
    text = re.sub(r"(?<=\d)-(?=\d)", " to ", text)
    text = re.sub(r"\bS[·⋅]cm", "S cm", text)
    # A wrapped parenthesis belongs to the same Markdown cell.
    text = re.sub(r"(?<=\d)\s*\n\s*(?=\(\d)", " ", text)
    # Strip only isolated footnotes. Preserve unit suffixes and chemical labels.
    text = re.sub(r"(?<=\d)\s*\^(?:[a-z]|\[\d+\])(?=\s|\||$)", "", text)
    text = re.sub(r"(?<=\d)\[\^?\d+\](?=\s*\|)", "", text)
    text = re.sub(r"(?<=\d)(?![ghkmnsw])[a-z](?=\s*\|)", "", text)
    return re.sub(r"(\d+\.\d+)(?![ghkmnsw])[a-z](?=\s*$)", r"\1", text)


_SUP_TRANS = str.maketrans("⁺⁻⁰¹²³⁴⁵⁶⁷⁸⁹", "+-0123456789")
_DISALLOWED_UNIT_WORDS = {
    "days", "hour", "hours", "week", "weeks", "year", "years",
    "cycles", "volt", "volts", "watt", "watts", "joule", "newton",
    "pascal", "gram", "grams", "meter", "metre", "kelvin", "hertz",
    "molar", "torr", "per",
}
_SAFE_SHORT_PROSE_WORDS = {
    "at", "to", "in", "on", "of", "for", "and", "or", "as", "by",
    "is", "are", "was", "not", "but", "the", "due", "via", "up",
    "all", "can", "may", "its", "our", "has", "had", "did", "low",
    "new", "raw", "dry", "wet", "hot",
}


def _expand_pow10_superscripts(text: str) -> str:
    """Convert Unicode superscript powers of 10 (e.g. 10⁵, 10⁻³) into explicit 10^5 / 10^-3.
    Plain integers like 105 are NEVER altered."""
    return re.sub(
        r"10([⁺⁻]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+)",
        lambda m: "10^" + m.group(1).translate(_SUP_TRANS),
        text,
    )


def _exact_pow10_exp(scale_val: Any) -> int | None:
    """Return integer exponent ONLY if scale_val is an exact positive power of 10.
    Never calls Decimal.normalize(), avoiding 28-digit context rounding (F20)."""
    if isinstance(scale_val, bool):
        return None
    if isinstance(scale_val, int):
        if scale_val <= 0:
            return None
        s = str(scale_val)
        if s[0] == "1" and all(ch == "0" for ch in s[1:]):
            return len(s) - 1
        return None
    if not isinstance(scale_val, float) or not math.isfinite(scale_val) or scale_val <= 0:
        return None
    try:
        t = Decimal(str(scale_val)).as_tuple()
    except InvalidOperation:
        return None
    if t.sign != 0 or len(t.digits) < 1 or t.digits[0] != 1 or not all(d == 0 for d in t.digits[1:]):
        return None
    return int(t.exponent) + len(t.digits) - 1


def _extract_exact_numeric_target(val_raw: Any, fallback_num: float) -> str | int | float:
    """Preserve full string precision of numeric PR values before float rounding (F19)."""
    if isinstance(val_raw, (int, float)) and not isinstance(val_raw, bool):
        return val_raw
    if isinstance(val_raw, str):
        s = audit_lib.normalize_math_text(val_raw).strip()
        s = re.sub(
            r"^(?:<=|>=|≤|≥|<|>|~|≈|∼|ca\.?|about|around|over|up\s+to|approximately)\s*",
            "",
            s,
            flags=re.I,
        ).strip()
        if re.match(r"^[+-]?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?$", s):
            return s
    return fallback_num


def _decimal_equal(num_val: Any, raw_str: str) -> bool:
    """Exact Decimal comparison between numeric PR value and literal excerpt token."""
    try:
        left = Decimal(str(num_val))
        cleaned = re.sub(r"\s+", "", audit_lib.normalize_math_text(raw_str))
        # Handle decimal comma like "11,7" ONLY when there are no dots and exactly 1-2 trailing digits? No, leave to caller/Decimal.
        right = Decimal(cleaned)
        return left == right
    except (InvalidOperation, ValueError):
        return False


def _canon_exact_unit_str(u: str) -> str:
    """Case-sensitive normalization for exact unit-prefix comparison (MPa != mPa, Pa != MPa, Da != kDa)."""
    s = audit_lib.normalize_math_text(_expand_pow10_superscripts(u)).strip()
    s = re.sub(r"\s*\^\s*\{?\s*([+-]?)\s*(\d+)\s*\}?", r"^\1\2", s)
    s = s.replace("Ω", "ω").replace("^", "")
    s = re.sub(r"(?<!\s)([+-])\s+(\d)", r"\1\2", s)
    return re.sub(r"\s+", " ", s).strip()


def _has_disallowed_unit_continuation(rest: str) -> bool:
    """Return True if text immediately following a matched base unit continues a compound unit or exponent."""
    if not rest:
        return False
    if re.match(r"^(?:[A-Za-z0-9/·⋅∙•\u2022×*^%‰°℃Ωωμµ+\-\u2212]|\.[A-Za-zμµ])", rest):
        return True
    if re.match(r"^\s*(?:[·⋅∙•\u2022×/*^%‰°℃μµ]|[+\-\u2212]\d)", rest):
        return True
    m_w = re.match(r"^\s+([A-Za-zμµ]+)", rest)
    if m_w:
        w = m_w.group(1)
        wl = w.lower()
        if wl in _DISALLOWED_UNIT_WORDS:
            return True
        if len(w) <= 3 and wl not in _SAFE_SHORT_PROSE_WORDS:
            return True
    return False


def _split_pipe_cells(line: str) -> list[str]:
    """Split a Markdown table row/header on pipes, stripping outer empty edge cells."""
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    return [c.strip() for c in s.split("|")]


def _parse_unit_scale_intent(unit_raw: Any) -> tuple[bool, int | None, str]:
    """Detect whether unit_raw carries a scientific scale factor (e.g. ×10^4, ×10⁵ Pa, ×10^{5} Pa, 10^3 MPa).
    Returns (has_scale_intent, exp_or_none, base_unit).
    If has_scale_intent is True and exp_or_none is None, caller MUST emit ERROR (never fall back to bare matching).
    """
    if not isinstance(unit_raw, str):
        return (False, None, "")
    u_norm = audit_lib.normalize_math_text(_expand_pow10_superscripts(unit_raw)).strip()
    u_norm = re.sub(r"10\s*\^\s*\{\s*([+-]?\s*\d+)\s*\}", r"10^\1", u_norm)
    has_intent = bool(re.search(r"(?:[×xX*·\u00b7\u0387]\s*10|\b10\s*\^)", u_norm))
    if not has_intent:
        return (False, None, unit_raw)
    m = re.match(r"^(?:[×xX*·\u00b7\u0387]\s*)?10\s*\^\s*([+-]?\s*\d+)(?:\s*(.*))?$", u_norm)
    if not m:
        return (True, None, "")
    try:
        exp = int(re.sub(r"\s+", "", m.group(1)))
    except ValueError:
        return (True, None, "")
    return (True, exp, (m.group(2) or "").strip())


def _match_scaled_scientific(
    num_val: Any,
    exp: int,
    base_unit: str | None,
    ev_objs: list[dict[str, Any]],
) -> dict[str, Any]:
    """Strictly match `num_val × 10^exp base_unit` per individual EV `source_excerpt` ONLY.
    Requires explicit `^` exponent marker (Unicode superscripts expanded first), checks sign boundary,
    disallows comma-separated prefixes (1,3), skips column-scoped table EVs (handled by table matcher),
    checks exact Decimal mantissa, exact integer exponent, case-sensitive unit prefix, and rejects
    compound/exponent continuations (Pa·s, Pa•s, Pa×s, Pa.s, Pa μs, Pa s, Pa kg, Pa%, Pa ^ - 1, etc.).
    """
    sci_re = re.compile(
        r"(?<![A-Za-z0-9.,])([+-]?\s*\d+(?:\.\d+)?)\s*[×xX*·\u00b7\u0387]\s*10\s*\^\s*\{?([+-]?\s*\d{1,2})\}?(?!\d)"
    )
    target_u = _canon_exact_unit_str(base_unit) if base_unit else ""
    for ev in ev_objs:
        raw_ex = str(ev.get("source_excerpt") or "")
        if not raw_ex:
            continue
        # Column-scoped table EVs must be verified strictly against their declared column (F15).
        raw_hdr = str(ev.get("source_header_excerpt") or "")
        if ev.get("source_column_literal") and "|" in raw_ex and "|" in raw_hdr:
            continue
        t = audit_lib.normalize_math_text(_expand_pow10_superscripts(raw_ex))
        for m in sci_re.finditer(t):
            try:
                m_exp = int(re.sub(r"\s+", "", m.group(2)))
            except ValueError:
                continue
            if not _decimal_equal(num_val, m.group(1)) or m_exp != exp:
                continue
            if target_u:
                after = t[m.end():m.end() + 48].split(". ")[0].lstrip()
                after_c = _canon_exact_unit_str(after)
                if not after_c.startswith(target_u):
                    continue
                if _has_disallowed_unit_continuation(after_c[len(target_u):]):
                    continue
            comp = audit_lib._detect_preceding_comparator(t, m.start())
            return {"matched": True, "matched_literal": m.group(0), "comparator_in_excerpt": comp}
    return {"matched": False}


def _match_table_scaled_scientific(
    num_val: Any,
    exp: int,
    base_unit: str | None,
    ev_objs: list[dict[str, Any]],
) -> dict[str, Any]:
    """Strictly match a scaled/scientific-unit PR against a column-aligned text_table row whose
    EXACT same column header carries an explicit scientific marker `×10^exp base_unit` (or `10^exp base_unit`).
    Plain integers like `105 Pa` or `× 105 Pa` NEVER match, cross-column header/value mixing is forbidden,
    error terms (`± 3`) are excluded, and conflicting explicit cell units (`3 MPa`) are rejected.
    """
    target_u = _canon_exact_unit_str(base_unit) if base_unit else ""
    hdr_sci_re = re.compile(
        r"(?:[×xX*·\u00b7\u0387]\s*)?(?<![0-9.])10\s*\^\s*\{?([+-]?\s*\d{1,2})\}?(?!\d)"
    )
    for ev in ev_objs:
        row = str(ev.get("source_excerpt") or "")
        header = str(ev.get("source_header_excerpt") or "")
        if "|" not in row or "|" not in header:
            continue
        header_cells = _split_pipe_cells(header)
        row_cells = _split_pipe_cells(row)
        if len(header_cells) < 2 or len(header_cells) != len(row_cells):
            continue
        col_lit = ev.get("source_column_literal")
        col_lit_c = _canon_exact_unit_str(str(col_lit)) if col_lit else None
        for h_cell, r_cell in zip(header_cells, row_cells):
            if col_lit_c is not None and _canon_exact_unit_str(h_cell) != col_lit_c:
                continue
            h_norm = audit_lib.normalize_math_text(_expand_pow10_superscripts(h_cell))
            col_ok = False
            for m in hdr_sci_re.finditer(h_norm):
                try:
                    m_exp = int(re.sub(r"\s+", "", m.group(1)))
                except ValueError:
                    continue
                if m_exp != exp:
                    continue
                if target_u:
                    after_c = _canon_exact_unit_str(h_norm[m.end():m.end() + 48].lstrip())
                    if not after_c.startswith(target_u):
                        continue
                    if _has_disallowed_unit_continuation(after_c[len(target_u):]):
                        continue
                col_ok = True
                break
            if not col_ok:
                continue
            c_norm = _numeric_context(r_cell)
            for token in audit_lib.extract_numbers_with_context(c_norm):
                if token.is_compound_label:
                    continue
                # Exclude uncertainty/error terms after ± or +/- (F18).
                if re.search(r"(?:±|\+/-)\s*$", c_norm[:token.start]):
                    continue
                # Reject conflicting explicit unit in the cell (F18).
                if re.match(r"^(?:[A-Za-zμµΩω°℃%‰])", c_norm[token.end:].strip()):
                    continue
                if _decimal_equal(num_val, token.raw_literal):
                    return {
                        "matched": True,
                        "matched_literal": token.raw_literal,
                        "comparator_in_excerpt": token.comparator,
                    }
    return {"matched": False}


def _match_local(value, unit, excerpt):
    text = _numeric_context(excerpt)
    target, _ = audit_lib.parse_target_value_and_comparator(value)
    dimension = audit_lib.canonical_unit_dimension(unit)
    shared_unit = re.compile(
        r"(?:\s*(?:,|and\b|or\b)\s*(?:and\s+)?[-+]?\d+(?:\.\d+)?(?:e[+-]?\d+)?)*"
        r"\s*(days?\b|K\b|M\b|S\s+cm\^-1)"
    )
    for token in audit_lib.extract_numbers_with_context(text):
        if token.is_compound_label or not math.isclose(target, token.value, rel_tol=1e-12):
            continue
        # Prefer an explicit local unit to unrelated quantities in a nearby clause.
        suffix = text[token.end:]
        direct = shared_unit.match(suffix)
        if direct and unit:
            if audit_lib.canonical_unit_dimension(direct[1]) != dimension:
                continue
        elif not audit_lib._snippet_has_compatible_unit(dimension, text, token):
            continue
        comp = token.comparator
        if comp and comp.lower().startswith("over") and not re.search(
            r"\bover\s*[~≈∼]?\s*$", text[:token.start], re.I
        ):
            comp = None
        return {"matched": True, "matched_literal": token.raw_literal, "comparator_in_excerpt": comp}
    return {"matched": False}


def audit_single_paper_readonly(
    paper_dir: Path,
    official_repo: Path | None = None,
    md_file: Path | None = None,
    me_fanout_threshold: int = 3,
) -> list[dict[str, Any]]:
    """Run all 6 deterministic anti-contamination checks on one paper directory (100% read-only)."""
    pid = paper_dir.name
    findings: list[dict[str, Any]] = []
    ent_path = paper_dir / "entities.json"
    ev_path = paper_dir / "evidence.jsonl"
    if not ent_path.exists():
        findings.append({"paper_id": pid, "check": "CHECK6_STRUCTURE", "severity": "ERROR", "target": "entities.json", "detail": "Missing entities.json"})
        return findings

    ent = json.loads(ent_path.read_text(encoding="utf-8"))
    evs = _load_ev_map(ev_path)
    entities = _extract_entities_dict(ent)

    # -------------------------------------------------------------------------
    # CHECK 1: Audit-key & line-number suffix leak in entities.json
    # -------------------------------------------------------------------------
    for kind, lst in entities.items():
        for obj in lst:
            oid = obj.get("id", "UNKNOWN")
            bad_keys = [k for k in obj if k in FORBIDDEN_ENTITY_KEYS or LINE_SUFFIX_RE.search(k)]
            if bad_keys:
                findings.append({
                    "paper_id": pid, "check": "CHECK1_AUDIT_KEY_LEAK", "severity": "ERROR",
                    "target": f"{kind}::{oid}", "detail": f"Forbidden audit/line keys in entities.json: {bad_keys}",
                })
            cond = obj.get("conditions")
            if isinstance(cond, dict):
                bad_ck = [k for k in cond if LINE_SUFFIX_RE.search(k)]
                if bad_ck:
                    findings.append({
                        "paper_id": pid, "check": "CHECK1_AUDIT_KEY_LEAK", "severity": "WARN",
                        "target": f"{kind}::{oid}.conditions", "detail": f"Line-number suffix leaked into condition keys: {bad_ck}",
                    })

    # -------------------------------------------------------------------------
    # CHECK 2, 3, 4: PropertyRecord numeric fidelity, midpoint, unit conversion, dropped comparator, table collision
    # -------------------------------------------------------------------------
    collision_buckets: dict[tuple[str, str, str], list[tuple[str, Any]]] = defaultdict(list)

    for pr in entities.get("PropertyRecord", []):
        pr_id = pr.get("id", "UNKNOWN")
        refs = pr.get("evidence_refs") or []
        ev_objs = [evs[r] for r in refs if r in evs]
        ev_text = " ".join(e.get("source_excerpt", "") for e in ev_objs)

        # CHECK 3: Track identical (material, property, conditions) buckets for table-context collision
        cond = pr.get("conditions")
        cond_key = json.dumps(cond, sort_keys=True, ensure_ascii=False) if cond else ""
        val_repr = pr.get("value") if "value" in pr else pr.get("value_range")
        if not cond_key and ev_objs and any("table" in str(e.get("source_loc", "")).lower() for e in ev_objs):
            collision_buckets[(str(pr.get("material", "")), str(pr.get("property", "")), cond_key)].append((pr_id, val_repr))

        # CHECK 4A: Simultaneous value and value_range
        if "value" in pr and "value_range" in pr and pr.get("value") is not None and pr.get("value_range") is not None:
            findings.append({
                "paper_id": pid, "check": "CHECK4_VALUE_AND_RANGE_BOTH_SET", "severity": "WARN",
                "target": f"PropertyRecord::{pr_id}",
                "detail": f"Both value={pr.get('value')} and value_range={pr.get('value_range')} present; check for fabricated midpoint.",
            })

        if "value" not in pr or pr.get("value") is None:
            continue

        val_raw = pr.get("value")
        unit_raw = pr.get("unit")
        if isinstance(val_raw, str):
            if re.search(r"[×xX·*]\s*10°", val_raw):
                findings.append({
                    "paper_id": pid, "check": "CHECK2_AMBIGUOUS_EXPONENT", "severity": "ERROR",
                    "target": f"PropertyRecord::{pr_id}",
                    "detail": f"Ambiguous exponent in {val_raw!r}. Check the original table.",
                })
                continue
            val_raw = _numeric_context(val_raw)
        val_type = str(pr.get("value_type") or "").strip().lower()
        if val_type == "categorical" and isinstance(val_raw, str):
            v_str = audit_lib.normalize_math_text(val_raw).strip()
            if len(v_str) <= 6 and re.search(r"[A-Za-z]", v_str) and re.search(r"\d", v_str):
                ev_norm = audit_lib.normalize_math_text(ev_text)
                if re.search(r"(?<![A-Za-z0-9])" + re.escape(v_str) + r"(?![A-Za-z0-9])", ev_norm, re.I):
                    continue
                findings.append({
                    "paper_id": pid, "check": "CHECK2_NUMERIC_MISMATCH_OR_TRUNCATED", "severity": "ERROR",
                    "target": f"PropertyRecord::{pr_id}",
                    "detail": f"Categorical code '{v_str}' has no literal match in local excerpt: {ev_text[:140]}",
                })
                continue

        num_f, val_comp = audit_lib.parse_target_value_and_comparator(val_raw)
        if num_f is None:
            continue

        num_target = _extract_exact_numeric_target(val_raw, num_f)
        val_scale = pr.get("value_scale")
        has_scale_intent = (val_scale is not None and val_scale != 1)
        unit_has_scale, unit_exp, unit_base = _parse_unit_scale_intent(unit_raw)
        if has_scale_intent:
            exp = _exact_pow10_exp(val_scale)
            if exp is None:
                match_res = {"matched": False}
            else:
                match_res = _match_scaled_scientific(num_target, exp, unit_raw, ev_objs)
                if not match_res["matched"]:
                    match_res = _match_table_scaled_scientific(num_target, exp, unit_raw, ev_objs)
        elif unit_has_scale:
            if unit_exp is None:
                match_res = {"matched": False}
            else:
                match_res = _match_scaled_scientific(num_target, unit_exp, unit_base, ev_objs)
                if not match_res["matched"]:
                    match_res = _match_table_scaled_scientific(num_target, unit_exp, unit_base, ev_objs)
        else:
            match_res = _match_local(val_raw, unit_raw, ev_text)
        if match_res["matched"]:
            # CHECK 4C: Dropped comparator/qualifier check
            ex_comp = match_res.get("comparator_in_excerpt")
            has_qual = bool(val_comp) or (isinstance(cond, dict) and bool(cond.get("value_qualifier")))
            if ex_comp and not has_qual:
                findings.append({
                    "paper_id": pid, "check": "CHECK4_DROPPED_COMPARATOR", "severity": "REVIEW",
                    "target": f"PropertyRecord::{pr_id}",
                    "detail": f"Excerpt has comparator '{ex_comp}' before '{match_res['matched_literal']}', missing in value/conditions.value_qualifier.",
                })
        else:
            # Diagnose WHY local unit-compatible literal match failed: midpoint vs unit conversion vs suspected derivation/truncation
            mid = _detect_midpoint(num_f, ev_text)
            uconv = _detect_unit_conversion(num_f, unit_raw, ev_text)
            if mid:
                findings.append({
                    "paper_id": pid, "check": "CHECK4_RANGE_MIDPOINT_FABRICATED", "severity": "ERROR",
                    "target": f"PropertyRecord::{pr_id}",
                    "detail": f"Scalar value={val_raw} equals midpoint of printed range {mid[0]}–{mid[1]} in excerpt.",
                })
            elif uconv:
                findings.append({
                    "paper_id": pid, "check": "CHECK4_UNIT_CONVERSION", "severity": "ERROR",
                    "target": f"PropertyRecord::{pr_id}",
                    "detail": f"Value {val_raw} {unit_raw} appears to be a 10^k conversion of literal '{uconv[2]}' in excerpt.",
                })
            else:
                findings.append({
                    "paper_id": pid, "check": "CHECK2_NUMERIC_MISMATCH_OR_TRUNCATED", "severity": "ERROR",
                    "target": f"PropertyRecord::{pr_id}",
                    "detail": f"Value '{val_raw}' ({unit_raw or 'unitless'}) has no unit-compatible literal match in local excerpt: {ev_text[:140]}",
                })

    for (mat, prop, _), items in collision_buckets.items():
        distinct_vals = {json.dumps(v, ensure_ascii=False) for _, v in items}
        if len(distinct_vals) >= 2:
            findings.append({
                "paper_id": pid, "check": "CHECK3_TABLE_CONTEXT_COLLISION", "severity": "WARN",
                "target": f"Material::{mat} / Property::{prop}",
                "detail": f"{len(items)} table PRs share identical empty conditions with distinct values: {items[:5]}",
            })

    # -------------------------------------------------------------------------
    # CHECK 5: ProcessCondition.stage missing/advisory & ME.support_list broadcast fan-out
    # -------------------------------------------------------------------------
    for pc in entities.get("ProcessCondition", []):
        pc_id = pc.get("id", "UNKNOWN")
        cur_stage = pc.get("stage")
        adv = audit_lib.suggest_stage_for_review(pc)
        if not cur_stage:
            findings.append({
                "paper_id": pid, "check": "CHECK5_STAGE_MISSING", "severity": "REVIEW",
                "target": f"ProcessCondition::{pc_id}",
                "detail": f"Missing stage; advisory={adv['suggested_stage']} ({adv['status']}).",
            })
        elif adv["status"] == "ADVISORY_ONLY" and adv["suggested_stage"] and adv["suggested_stage"] != cur_stage:
            findings.append({
                "paper_id": pid, "check": "CHECK5_STAGE_ADVISORY_MISMATCH", "severity": "REVIEW",
                "target": f"ProcessCondition::{pc_id}",
                "detail": f"Current stage='{cur_stage}' differs from CURRENT.md advisory='{adv['suggested_stage']}' ({adv['basis']}).",
            })

    pr_fanout: Counter[str] = Counter()
    pr_to_mes: dict[str, list[str]] = defaultdict(list)
    for me in entities.get("MechanismEvidence", []):
        me_id = me.get("id", "UNKNOWN")
        for pr_id in me.get("support_list") or []:
            pr_fanout[pr_id] += 1
            pr_to_mes[pr_id].append(me_id)
    for pr_id, cnt in pr_fanout.items():
        if cnt >= me_fanout_threshold:
            findings.append({
                "paper_id": pid, "check": "CHECK5_ME_BROADCAST_FANOUT", "severity": "WARN",
                "target": f"PropertyRecord::{pr_id}",
                "detail": f"Attached to {cnt} distinct MechanismEvidence entries ({pr_to_mes[pr_id][:5]}); inspect for lexical over-linking.",
            })

    # -------------------------------------------------------------------------
    # CHECK 6: Privacy scan + Official validate_current.py (+ optional validate_text_evidence.py)
    # -------------------------------------------------------------------------
    for fpath in sorted(paper_dir.glob("*")):
        if fpath.is_file():
            txt = fpath.read_text(encoding="utf-8", errors="ignore")
            for pname, rx in PRIVACY_PATTERNS:
                if rx.search(txt):
                    findings.append({
                        "paper_id": pid, "check": "CHECK6_PRIVACY_PATH_LEAK", "severity": "ERROR",
                        "target": fpath.name, "detail": f"Matched local privacy pattern {pname}",
                    })

    if official_repo is not None:
        env = dict(os.environ)
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        env["PYTHONUTF8"] = "1"
        vres = subprocess.run(
            [sys.executable, str(official_repo / "scripts" / "validate_current.py"), str(ent_path)],
            env=env, capture_output=True, text=True, encoding="utf-8", errors="replace",
        )
        v_errs = -1
        if vres.stdout.strip().startswith("{"):
            vj = json.loads(vres.stdout)
            v_errs = vj.get("structural_errors", 0)
        if vres.returncode != 0 or v_errs != 0:
            findings.append({
                "paper_id": pid, "check": "CHECK6_OFFICIAL_VALIDATOR", "severity": "ERROR",
                "target": "entities.json", "detail": f"validate_current.py failed: rc={vres.returncode}, structural_errors={v_errs}",
            })
        if md_file is not None and md_file.exists() and ev_path.exists():
            try:
                validate_te_fn = _load_official_text_evidence_validator(official_repo)
                ev_list = _load_ev_list(ev_path)
                source_evidence = {md_file.name: md_file.read_text(encoding="utf-8")}
                te_issues = validate_te_fn(ent, ev_list, source_evidence)
                te_errors = [x for x in te_issues if x.get("severity") == "error"]
                if te_errors:
                    code_counts = Counter(x.get("code", "UNKNOWN") for x in te_errors)
                    code_summary = ", ".join(f"{k}: {v}" for k, v in code_counts.most_common(5))
                    findings.append({
                        "paper_id": pid,
                        "check": "CHECK6_TEXT_EVIDENCE_VALIDATOR",
                        "severity": "ERROR",
                        "target": "evidence.jsonl",
                        "detail": f"validate_text_evidence failed: errors={len(te_errors)} ({code_summary})",
                    })
            except Exception as exc:
                findings.append({
                    "paper_id": pid,
                    "check": "CHECK6_TEXT_EVIDENCE_VALIDATOR",
                    "severity": "ERROR",
                    "target": "evidence.jsonl",
                    "detail": f"validate_text_evidence raised {type(exc).__name__}: {exc}",
                })

    return findings


def run_batch_gate(
    papers_root: Path,
    report_dir: Path,
    official_repo: Path | None = None,
    md_root: Path | None = None,
) -> dict[str, Any]:
    """Run read-only 6-check gate over a whole batch of paper directories and emit external reports."""
    paper_dirs = sorted([p for p in papers_root.iterdir() if p.is_dir() and (p / "entities.json").exists()])
    all_findings: list[dict[str, Any]] = []
    entity_totals: Counter = Counter()
    for pdir in paper_dirs:
        ent_obj = json.loads((pdir / "entities.json").read_text(encoding="utf-8"))
        ent_dict = _extract_entities_dict(ent_obj)
        for k in FIVE_ENTITY_KEYS:
            entity_totals[k] += len(ent_dict.get(k, []))
        md_file = None
        if md_root is not None:
            cands = list((md_root / pdir.name).glob("*.md"))
            if cands:
                md_file = cands[0]
        all_findings.extend(audit_single_paper_readonly(pdir, official_repo=official_repo, md_file=md_file))

    report_dir.mkdir(parents=True, exist_ok=True)
    by_check = Counter(f["check"] for f in all_findings)
    by_sev = Counter(f["severity"] for f in all_findings)

    # Write ONE_PAGE_OWNER_DECISION_QUEUE.csv (blank Owner_Decision for human sign-off)
    queue_rows = [
        {**f, "Owner_Decision": "", "Owner_Note": ""}
        for f in all_findings
    ]
    csv_path = report_dir / "ONE_PAGE_OWNER_DECISION_QUEUE.csv"
    fieldnames = ["paper_id", "check", "severity", "target", "detail", "Owner_Decision", "Owner_Note"]
    with csv_path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(queue_rows)

    entities_scanned = {k: int(entity_totals.get(k, 0)) for k in FIVE_ENTITY_KEYS}
    entities_scanned["total_entities"] = sum(entities_scanned.values())
    summary_obj = {
        "generated_at": datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds"),
        "readonly_guarantee": True,
        "papers_scanned": len(paper_dirs),
        "entities_scanned": entities_scanned,
        "total_findings": len(all_findings),
        "by_severity": dict(by_sev),
        "by_check": dict(by_check),
    }
    (report_dir / "GATE_FINDINGS_DETAIL.json").write_text(
        json.dumps({"summary": summary_obj, "findings": all_findings}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8", newline="\n",
    )

    rows_md = "\n".join(f"| `{k}` | {v} |" for k, v in sorted(by_check.items())) or "| *(none)* | 0 |"
    md_text = f"""# Anti-Contamination Quality Gate Report (Read-Only)

- **Generated At**: `{summary_obj['generated_at']}`
- **Read-Only Guarantee**: `True` (0 input files modified)
- **Papers Scanned**: **{len(paper_dirs)}**
- **Entities Scanned**: **{entities_scanned['total_entities']}** (`MC={entities_scanned['MaterialComposition']}`, `PC={entities_scanned['ProcessCondition']}`, `TP={entities_scanned['TestProtocol']}`, `PR={entities_scanned['PropertyRecord']}`, `ME={entities_scanned['MechanismEvidence']}`)
- **Total Findings**: **{len(all_findings)}** (`ERROR={by_sev.get('ERROR', 0)}`, `WARN={by_sev.get('WARN', 0)}`, `REVIEW={by_sev.get('REVIEW', 0)}`)

## Breakdown by Check

| Gate Check | Findings Count |
| :--- | ---: |
{rows_md}

## Next Step
Review `ONE_PAGE_OWNER_DECISION_QUEUE.csv`, fill `Owner_Decision` for approved fixes, and apply via `scripts/apply_owner_decisions.py` into a NEW output directory.
"""
    (report_dir / "GATE_SUMMARY.md").write_text(md_text, encoding="utf-8", newline="\n")
    return summary_obj


def main():
    ap = argparse.ArgumentParser(description="Gates 2 & 3: Strictly Read-Only 6-Check Quality Gate")
    ap.add_argument("--papers-root", type=Path, required=True, help="Directory containing <PaperID>/entities.json subdirs")
    ap.add_argument("--report-dir", type=Path, required=True, help="External directory for read-only gate reports")
    ap.add_argument("--official-repo", type=Path, default=None, help="Optional path to official PolyWiki-Extraction-Skill repo")
    ap.add_argument("--md-root", type=Path, default=None, help="Optional root of original Markdown files for validate_text_evidence.py")
    args = ap.parse_args()
    summary = run_batch_gate(args.papers_root, args.report_dir, official_repo=args.official_repo, md_root=args.md_root)
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
