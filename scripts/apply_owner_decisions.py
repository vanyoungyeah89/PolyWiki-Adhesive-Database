"""
Gate 4: Controlled Owner-Decision Applier.

Hard Safety Guarantees:
1. REFUSES in-place overwrite: `--output-dir` must NEVER equal or overlap `--input-dir` (always writes to a new version dir).
2. NEVER invents or guesses fixes: ONLY applies actions explicitly approved by the Owner in `decisions.json`
   (records with empty/unapproved `owner_decision` are strictly skipped).
3. Records every applied action into append-only `review.json["remediation_history"]` with old_value, new_value,
   reason, owner_decision, approved_by, and timestamp.
"""

from __future__ import annotations

import argparse
import json
import shutil
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Any

SUPPORTED_ACTIONS = {
    "UPDATE_PC_STAGE",
    "SET_PR_QUALIFIER",
    "QUARANTINE_PR",
    "PRUNE_ME_SUPPORT_LINK",
    "RESTORE_EV_EXCERPT",
}


def apply_owner_decisions(
    input_papers_dir: Path,
    output_papers_dir: Path,
    decisions: list[dict[str, Any]],
    approved_by: str,
    version_label: str,
) -> dict[str, Any]:
    in_res = input_papers_dir.resolve()
    out_res = output_papers_dir.resolve()
    if in_res == out_res or str(out_res).startswith(str(in_res) + "\\") or str(out_res).startswith(str(in_res) + "/"):
        raise ValueError("REFUSED: In-place modification is forbidden. --output-dir must be a new separate directory.")

    if out_res.exists():
        raise FileExistsError(f"REFUSED: Output directory already exists ({out_res}). Never overwrite existing snapshots.")

    shutil.copytree(in_res, out_res)
    now_iso = datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds")

    applied = 0
    skipped = 0

    for dec in decisions:
        owner_dec = str(dec.get("owner_decision", "")).strip().upper()
        action = str(dec.get("action", "")).strip().upper()
        if owner_dec not in ("APPROVE", "APPROVED", "YES") or action not in SUPPORTED_ACTIONS:
            skipped += 1
            continue

        pid = dec["paper_id"]
        pdir = out_res / pid
        ent_p = pdir / "entities.json"
        rev_p = pdir / "review.json"
        ev_p = pdir / "evidence.jsonl"
        ent = json.loads(ent_p.read_text(encoding="utf-8"))
        rev = json.loads(rev_p.read_text(encoding="utf-8")) if rev_p.exists() else {}
        hist = rev.setdefault("remediation_history", [])

        if action == "UPDATE_PC_STAGE":
            pc_id = dec["target_id"]
            new_stage = dec["new_value"]
            for pc in ent["entities"].get("ProcessCondition", []):
                if pc["id"] == pc_id:
                    old_stage = pc.get("stage")
                    pc["stage"] = new_stage
                    hist.append({
                        "version": version_label, "action": action, "target": f"ProcessCondition::{pc_id}.stage",
                        "old_value": old_stage, "new_value": new_stage, "reason": dec.get("reason", ""),
                        "owner_decision": owner_dec, "approved_by": approved_by, "timestamp": now_iso,
                    })
                    applied += 1
                    break

        elif action == "SET_PR_QUALIFIER":
            pr_id = dec["target_id"]
            qual = dec["new_value"]
            for pr in ent["entities"].get("PropertyRecord", []):
                if pr["id"] == pr_id:
                    cond = dict(pr.get("conditions")) if isinstance(pr.get("conditions"), dict) else {}
                    old_q = cond.get("value_qualifier")
                    cond["value_qualifier"] = qual
                    pr["conditions"] = cond
                    hist.append({
                        "version": version_label, "action": action, "target": f"PropertyRecord::{pr_id}.conditions.value_qualifier",
                        "old_value": old_q, "new_value": qual, "reason": dec.get("reason", ""),
                        "owner_decision": owner_dec, "approved_by": approved_by, "timestamp": now_iso,
                    })
                    applied += 1
                    break

        elif action == "QUARANTINE_PR":
            pr_id = dec["target_id"]
            kept = []
            removed = None
            for pr in ent["entities"].get("PropertyRecord", []):
                if pr["id"] == pr_id:
                    removed = pr
                else:
                    kept.append(pr)
            if removed is not None:
                ent["entities"]["PropertyRecord"] = kept
                for me in ent["entities"].get("MechanismEvidence", []):
                    for lf in ("support_list", "contradict_list"):
                        if isinstance(me.get(lf), list):
                            me[lf] = [x for x in me[lf] if x != pr_id]
                rev.setdefault("quarantined_by_owner", []).append(removed)
                hist.append({
                    "version": version_label, "action": action, "target": f"PropertyRecord::{pr_id}",
                    "old_value": "ACTIVE_IN_ENTITIES_JSON", "new_value": "QUARANTINED_IN_REVIEW_JSON",
                    "reason": dec.get("reason", ""), "owner_decision": owner_dec, "approved_by": approved_by, "timestamp": now_iso,
                })
                applied += 1

        elif action == "PRUNE_ME_SUPPORT_LINK":
            me_id = dec["target_id"]
            pr_id = dec["remove_pr_id"]
            for me in ent["entities"].get("MechanismEvidence", []):
                if me["id"] == me_id and isinstance(me.get("support_list"), list) and pr_id in me["support_list"]:
                    old_sl = list(me["support_list"])
                    me["support_list"] = [x for x in old_sl if x != pr_id]
                    hist.append({
                        "version": version_label, "action": action, "target": f"MechanismEvidence::{me_id}.support_list",
                        "old_value": old_sl, "new_value": me["support_list"], "removed": pr_id,
                        "reason": dec.get("reason", ""), "owner_decision": owner_dec, "approved_by": approved_by, "timestamp": now_iso,
                    })
                    applied += 1
                    break

        elif action == "RESTORE_EV_EXCERPT":
            ev_id = dec["target_id"]
            new_ex = dec["new_value"]
            evs = [json.loads(l) for l in ev_p.read_text(encoding="utf-8").splitlines() if l.strip()]
            for ev in evs:
                if ev.get("evidence_id") == ev_id:
                    old_ex = ev.get("source_excerpt")
                    ev["source_excerpt"] = new_ex
                    hist.append({
                        "version": version_label, "action": action, "target": f"Evidence::{ev_id}.source_excerpt",
                        "old_value": old_ex, "new_value": new_ex, "reason": dec.get("reason", ""),
                        "owner_decision": owner_dec, "approved_by": approved_by, "timestamp": now_iso,
                    })
                    applied += 1
                    break
            ev_p.write_text("\n".join(json.dumps(e, ensure_ascii=False) for e in evs) + "\n", encoding="utf-8", newline="\n")

        ent_p.write_text(json.dumps(ent, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
        rev_p.write_text(json.dumps(rev, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    return {"applied": applied, "skipped": skipped, "output_dir": str(out_res)}


def main():
    ap = argparse.ArgumentParser(description="Gate 4: Controlled Owner-Decision Applier")
    ap.add_argument("--input-dir", type=Path, required=True)
    ap.add_argument("--output-dir", type=Path, required=True)
    ap.add_argument("--decisions-json", type=Path, required=True)
    ap.add_argument("--approved-by", type=str, required=True)
    ap.add_argument("--version-label", type=str, required=True)
    args = ap.parse_args()
    decisions = json.loads(args.decisions_json.read_text(encoding="utf-8"))
    res = apply_owner_decisions(args.input_dir, args.output_dir, decisions, args.approved_by, args.version_label)
    print(json.dumps(res, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
