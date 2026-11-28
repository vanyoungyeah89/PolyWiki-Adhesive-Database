"""
Gate 1: Clean PMC JATS XML -> Text-Only Markdown Converter & License Extractor.

Strictly enforces SUPPLIED-CORPUS TEXT ONLY (PolyWiki v1.0-rc2):
- Extracts visible body text, text tables, and written figure captions only.
- Ignores all embedded images, graphics, SVGs, and external media links (NO OCR / NO image reading).
- Prevents XML inline-tag glued-token contamination (e.g., '<italic>and</italic>22 ± 10 MPa' -> 'and 22 ± 10 MPa').
- Automatically extracts exact <license> URL, license-type, license text, DOI, PMCID, journal, year, and title
  into a sidecar JSON metadata file for source_manifest.json provenance.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

# Common English function words that occasionally glue onto a following number across XML tag boundaries
_GLUED_CONJ_RE = re.compile(
    r"\b(and|or|to|of|at|by|in|as|from|with|about|around|over|under|than|between|for|was|were|is|are)(\d+(?:\.\d+)?)\b",
    re.I,
)


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _clean_whitespace(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"[ \t\u00a0\u2009]+", " ", text)
    # Fix XML-glued function-word + digit (e.g., "and22 ± 10 MPa" -> "and 22 ± 10 MPa")
    text = _GLUED_CONJ_RE.sub(r"\1 \2", text)
    return text.strip()


def _inline_text(el: ET.Element) -> str:
    """Recursively render JATS inline elements to clean Markdown text, skipping graphics/media."""
    parts: list[str] = []
    if el.text:
        parts.append(el.text)
    for child in el:
        tag = child.tag.split("}")[-1].lower()
        if tag in ("graphic", "inline-graphic", "media", "alternatives", "tex-math"):
            # Skip raw images; for alternatives, only keep textual fallback if non-LaTeX
            if tag == "alternatives":
                for sub in child:
                    st = sub.tag.split("}")[-1].lower()
                    if st not in ("graphic", "inline-graphic", "media", "tex-math", "mml:math", "math"):
                        parts.append(_inline_text(sub))
            if child.tail:
                parts.append(child.tail)
            continue
        inner = _inline_text(child)
        if tag == "sup" and inner.strip():
            rendered = f"^{inner.strip()}"
        elif tag == "sub" and inner.strip():
            rendered = f"_{inner.strip()}"
        else:
            rendered = inner
        # Prevent word+digit gluing across closing inline tag boundary
        if parts and rendered and parts[-1] and parts[-1][-1].isalpha() and rendered[0].isdigit():
            parts.append(" ")
        parts.append(rendered)
        if child.tail:
            tail = child.tail
            if parts and parts[-1] and parts[-1][-1].isalpha() and tail and tail[0].isdigit():
                parts.append(" ")
            parts.append(tail)
    return "".join(parts)


def _render_table(tw: ET.Element) -> str:
    lines: list[str] = []
    lbl = tw.find("label")
    cap = tw.find("caption")
    header_parts = []
    if lbl is not None and _clean_whitespace(_inline_text(lbl)):
        header_parts.append(_clean_whitespace(_inline_text(lbl)))
    if cap is not None and _clean_whitespace(_inline_text(cap)):
        header_parts.append(_clean_whitespace(_inline_text(cap)))
    if header_parts:
        lines.append(f"**{' — '.join(header_parts)}**")
    table_el = tw.find(".//table")
    if table_el is not None:
        rows = []
        for tr in table_el.findall(".//tr"):
            cells = [_clean_whitespace(_inline_text(c)).replace("|", "/") for c in list(tr)]
            if cells:
                rows.append(cells)
        if rows:
            max_cols = max(len(r) for r in rows)
            norm_rows = [r + [""] * (max_cols - len(r)) for r in rows]
            lines.append("| " + " | ".join(norm_rows[0]) + " |")
            lines.append("| " + " | ".join(["---"] * max_cols) + " |")
            for r in norm_rows[1:]:
                lines.append("| " + " | ".join(r) + " |")
    foot = tw.find("table-wrap-foot")
    if foot is not None:
        ft = _clean_whitespace(_inline_text(foot))
        if ft:
            lines.append(f"*Table note:* {ft}")
    return "\n".join(lines)


def extract_metadata_from_xml(root: ET.Element, xml_bytes: bytes | None = None) -> dict[str, Any]:
    """Extract DOI, PMCID, journal, year, title, and verified <license> metadata from JATS XML."""
    doi_el = root.find(".//article-id[@pub-id-type='doi']")
    pmc_el = root.find(".//article-id[@pub-id-type='pmc']")
    j_el = root.find(".//journal-title")
    title_el = root.find(".//title-group/article-title")
    year_el = root.find(".//pub-date/year")
    lic_el = root.find(".//license")

    lic_type = lic_el.attrib.get("license-type", "") if lic_el is not None else ""
    lic_href = ""
    if lic_el is not None:
        for k, v in lic_el.attrib.items():
            if "href" in k:
                lic_href = v
        if not lic_href:
            for ext in lic_el.findall(".//ext-link"):
                for k, v in ext.attrib.items():
                    if "href" in k:
                        lic_href = v
                        break
    lic_text = _clean_whitespace(_inline_text(lic_el)) if lic_el is not None else ""

    meta = {
        "doi": doi_el.text.strip() if doi_el is not None and doi_el.text else "",
        "pmcid": ("PMC" + pmc_el.text.strip()) if pmc_el is not None and pmc_el.text else "",
        "journal": _clean_whitespace(_inline_text(j_el)) if j_el is not None else "",
        "year": year_el.text.strip() if year_el is not None and year_el.text else "",
        "title": _clean_whitespace(_inline_text(title_el)) if title_el is not None else "",
        "license_type": lic_type,
        "license_url": lic_href,
        "license_text": lic_text[:400],
        "is_cc_by_open": bool(re.search(r"creativecommons\.org/licenses/by/\d|cc-by|authorchoice_ccby", (lic_href + " " + lic_text).lower())),
        "source_policy": "SUPPLIED-CORPUS TEXT ONLY (text, text tables, written figure captions; NO images/OCR/unprovided SI)",
    }
    if xml_bytes is not None:
        meta["xml_sha256"] = _sha256_bytes(xml_bytes)
    return meta


def convert_jats_xml_to_markdown(xml_text: str) -> tuple[str, dict[str, Any]]:
    """Convert JATS XML string into clean text-only Markdown + verified metadata dict."""
    root = ET.fromstring(xml_text)
    meta = extract_metadata_from_xml(root, xml_text.encode("utf-8"))

    out: list[str] = [
        f"# {meta['title'] or 'Untitled Article'}",
        "",
        f"- **DOI**: {meta['doi']}",
        f"- **PMCID**: {meta['pmcid']}",
        f"- **Journal**: {meta['journal']} ({meta['year']})",
        f"- **License**: {meta['license_url'] or meta['license_type'] or 'NOT_DECLARED_IN_XML'}",
        f"- **Source Policy**: {meta['source_policy']}",
        "",
    ]

    # Abstract
    abs_el = root.find(".//abstract")
    if abs_el is not None:
        out.append("## Abstract")
        out.append("")
        for p in abs_el.findall(".//p"):
            t = _clean_whitespace(_inline_text(p))
            if t:
                out.append(t)
                out.append("")

    # Body sections
    body = root.find(".//body")
    if body is not None:
        def walk_sec(sec: ET.Element, depth: int = 2):
            title_el = sec.find("title")
            if title_el is not None:
                st = _clean_whitespace(_inline_text(title_el))
                if st:
                    out.append(f"{'#' * min(depth, 5)} {st}")
                    out.append("")
            for child in sec:
                tag = child.tag.split("}")[-1].lower()
                if tag == "p":
                    t = _clean_whitespace(_inline_text(child))
                    if t:
                        out.append(t)
                        out.append("")
                elif tag == "table-wrap":
                    tb = _render_table(child)
                    if tb:
                        out.append(tb)
                        out.append("")
                elif tag == "fig":
                    lbl = child.find("label")
                    cap = child.find("caption")
                    lt = _clean_whitespace(_inline_text(lbl)) if lbl is not None else "Figure"
                    ct = _clean_whitespace(_inline_text(cap)) if cap is not None else ""
                    if ct:
                        out.append(f"**{lt} (Caption Text):** {ct}")
                        out.append("")
                elif tag == "sec":
                    walk_sec(child, depth + 1)

        for child in body:
            tag = child.tag.split("}")[-1].lower()
            if tag == "sec":
                walk_sec(child, 2)
            elif tag == "p":
                t = _clean_whitespace(_inline_text(child))
                if t:
                    out.append(t)
                    out.append("")
            elif tag == "table-wrap":
                tb = _render_table(child)
                if tb:
                    out.append(tb)
                    out.append("")

    md_text = "\n".join(out).strip() + "\n"
    meta["markdown_chars"] = len(md_text)
    meta["markdown_sha256"] = _sha256_bytes(md_text.encode("utf-8"))
    return md_text, meta


def convert_file(xml_path: Path, out_md_path: Path, out_meta_path: Path | None = None) -> dict[str, Any]:
    xml_text = xml_path.read_text(encoding="utf-8")
    md_text, meta = convert_jats_xml_to_markdown(xml_text)
    out_md_path.parent.mkdir(parents=True, exist_ok=True)
    out_md_path.write_text(md_text, encoding="utf-8", newline="\n")
    if out_meta_path is not None:
        out_meta_path.parent.mkdir(parents=True, exist_ok=True)
        out_meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    return meta


def main():
    ap = argparse.ArgumentParser(description="Gate 1: Clean PMC JATS XML -> Text-Only Markdown Converter")
    ap.add_argument("xml_file", type=Path, help="Input PMC JATS XML file")
    ap.add_argument("--out-md", type=Path, required=True, help="Output Markdown path")
    ap.add_argument("--out-meta", type=Path, default=None, help="Optional sidecar source metadata JSON path")
    args = ap.parse_args()
    meta = convert_file(args.xml_file, args.out_md, args.out_meta)
    print(json.dumps({"doi": meta["doi"], "pmcid": meta["pmcid"], "license_url": meta["license_url"], "markdown_chars": meta["markdown_chars"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
