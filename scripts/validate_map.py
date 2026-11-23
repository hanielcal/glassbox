#!/usr/bin/env python3
"""
Glassbox System Atlas Validator
Copyright (c) 2026 Haniel Cal (https://hanielcal.com) — MIT License

Validates a canonical atlas.json file for schema completeness, graph integrity,
trust-boundary / systems-thinking tagging, and dual-audience writing quality.
Pure Python 3 standard library — zero external dependencies.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple

VALID_TINTS = {"neutral", "blue", "green", "amber", "violet", "rose", "external"}
VALID_STATUSES = {"built", "wip", "planned"}
VALID_TB = {"local", "gate", "ext"}
VALID_SF = {"stock", "flow"}
ID_RE = re.compile(r"^[a-z0-9][a-z0-9_-]*$")


def validate_atlas(data: Any) -> Tuple[List[str], List[str], Dict[str, Any]]:
    errors: List[str] = []
    warnings: List[str] = []

    if not isinstance(data, dict):
        return ["Top-level JSON must be an object."], warnings, {}

    # 1. Meta & Intro
    meta = data.get("meta")
    if not isinstance(meta, dict):
        errors.append("Missing required object: 'meta'.")
    else:
        for k in ("title", "subtitle"):
            if not isinstance(meta.get(k), str) or not meta[k].strip():
                errors.append(f"meta.{k} must be a non-empty string.")
        if not isinstance(meta.get("footnote"), str) or not meta["footnote"].strip():
            warnings.append("meta.footnote is empty; add source/date context for readers.")

    intro = data.get("intro")
    if not isinstance(intro, dict):
        warnings.append("Missing 'intro' object; overview panel will use minimal fallback.")
    else:
        ideas = intro.get("ideas", [])
        if not isinstance(ideas, list) or len(ideas) < 2:
            warnings.append("intro.ideas should list 2-4 core mental models of the system.")
        else:
            for idx, it in enumerate(ideas):
                if not isinstance(it, dict) or not it.get("lead") or not it.get("body"):
                    errors.append(f"intro.ideas[{idx}] must have non-empty 'lead' and 'body'.")

    # 2. Families
    families = data.get("families")
    fam_ids: Set[str] = set()
    if not isinstance(families, list) or len(families) < 2:
        errors.append("'families' must be a list of at least 2 domain family definitions.")
    else:
        if len(families) > 7:
            warnings.append(f"'families' has {len(families)} entries; 3-7 keeps visual tints calm.")
        for idx, fam in enumerate(families):
            if not isinstance(fam, dict):
                errors.append(f"families[{idx}] must be an object.")
                continue
            fid = fam.get("id")
            if not isinstance(fid, str) or not ID_RE.match(fid):
                errors.append(f"families[{idx}].id '{fid}' must match ^[a-z0-9][a-z0-9_-]*$.")
            elif fid in fam_ids:
                errors.append(f"Duplicate family id '{fid}'.")
            else:
                fam_ids.add(fid)
            if not isinstance(fam.get("label"), str) or not fam["label"].strip():
                errors.append(f"families[{idx}].label must be a non-empty string.")
            tint = fam.get("tint")
            if tint not in VALID_TINTS:
                errors.append(
                    f"families[{idx}].tint '{tint}' invalid; choose one of {sorted(VALID_TINTS)}."
                )

    # 3. Nodes
    nodes = data.get("nodes")
    node_ids: Set[str] = set()
    status_counts = {"built": 0, "wip": 0, "planned": 0}
    hub_count = 0
    stock_count = 0
    gate_count = 0

    if not isinstance(nodes, dict) or len(nodes) < 3:
        errors.append("'nodes' must be an object mapping at least 3 node IDs.")
    else:
        for nid, node in nodes.items():
            if not ID_RE.match(nid):
                errors.append(f"Node ID '{nid}' must match ^[a-z0-9][a-z0-9_-]*$.")
            node_ids.add(nid)
            if not isinstance(node, dict):
                errors.append(f"nodes.{nid} must be an object.")
                continue

            for req_str in ("name", "tag", "role", "why", "pattern", "tradeoff", "failure", "tech"):
                val = node.get(req_str)
                if not isinstance(val, str) or not val.strip():
                    errors.append(f"nodes.{nid}.{req_str} must be a non-empty string.")

            if isinstance(node.get("tradeoff"), str) and len(node["tradeoff"].strip()) < 20:
                warnings.append(
                    f"nodes.{nid}.tradeoff is very short; state what was chosen over what."
                )

            what = node.get("what")
            if not isinstance(what, list) or not what or not all(isinstance(p, str) and p.strip() for p in what):
                errors.append(f"nodes.{nid}.what must be a non-empty list of strings.")

            fam = node.get("fam")
            if fam_ids and fam not in fam_ids:
                errors.append(f"nodes.{nid}.fam '{fam}' is not declared in 'families'.")

            if not isinstance(node.get("hub"), bool):
                errors.append(f"nodes.{nid}.hub must be boolean (true/false).")
            elif node["hub"]:
                hub_count += 1

            st = node.get("status")
            if st not in VALID_STATUSES:
                errors.append(f"nodes.{nid}.status '{st}' must be one of {sorted(VALID_STATUSES)}.")
            else:
                status_counts[st] += 1

            tb = node.get("tb")
            if tb not in VALID_TB:
                errors.append(f"nodes.{nid}.tb '{tb}' must be one of {sorted(VALID_TB)}.")
            elif tb == "gate":
                gate_count += 1

            sf = node.get("sf")
            if sf not in VALID_SF:
                errors.append(f"nodes.{nid}.sf '{sf}' must be one of {sorted(VALID_SF)}.")
            elif sf == "stock":
                stock_count += 1

            if "chips" in node:
                if not isinstance(node["chips"], list) or not all(isinstance(c, str) for c in node["chips"]):
                    errors.append(f"nodes.{nid}.chips must be a list of strings.")
            if "code" in node and not isinstance(node["code"], str):
                errors.append(f"nodes.{nid}.code must be a string.")

        if hub_count < 2:
            warnings.append(f"Only {hub_count} Core Hubs marked (hub: true); aim for 25-40% of nodes.")
        elif len(nodes) >= 8 and hub_count > len(nodes) * 0.65:
            warnings.append(f"{hub_count}/{len(nodes)} nodes are Core Hubs; reduce so Core Hubs zoom stays high-level.")
        if stock_count == 0:
            warnings.append("No nodes marked sf='stock'; identify persistent state/files/databases/budgets.")
        if gate_count == 0:
            warnings.append("No nodes marked tb='gate'; identify auth/policy/validation boundary checkpoints.")

    # 4. Zones & Bands placement check
    zones = data.get("zones")
    placed: Set[str] = set()
    band_count = 0
    if not isinstance(zones, list) or not zones:
        errors.append("'zones' must be a non-empty list.")
    else:
        for zi, z in enumerate(zones):
            if not isinstance(z, dict):
                errors.append(f"zones[{zi}] must be an object.")
                continue
            if not z.get("title"):
                errors.append(f"zones[{zi}].title is required.")
            bands = z.get("bands")
            if not isinstance(bands, list) or not bands:
                errors.append(f"zones[{zi}].bands must be a non-empty list.")
                continue
            for bi, b in enumerate(bands):
                band_count += 1
                if not isinstance(b, dict):
                    errors.append(f"zones[{zi}].bands[{bi}] must be an object.")
                    continue
                if not b.get("title"):
                    errors.append(f"zones[{zi}].bands[{bi}].title is required.")
                bnodes = b.get("nodes")
                if not isinstance(bnodes, list) or not bnodes:
                    errors.append(f"zones[{zi}].bands[{bi}].nodes must be a non-empty list.")
                    continue
                for nid in bnodes:
                    if nid not in node_ids:
                        errors.append(f"zones[{zi}].bands[{bi}] references unknown node '{nid}'.")
                    elif nid in placed:
                        errors.append(f"Node '{nid}' is placed in more than one band.")
                    else:
                        placed.add(nid)

    unplaced = sorted(node_ids - placed)
    if unplaced:
        errors.append(f"Unplaced nodes not assigned to any zone band: {unplaced}")

    # 5. Edges
    edges = data.get("edges")
    degree: Dict[str, int] = {nid: 0 for nid in node_ids}
    seen_edges: Set[Tuple[str, str]] = set()
    if not isinstance(edges, list) or not edges:
        errors.append("'edges' must be a non-empty list of [from, to, description, protocol].")
    else:
        for ei, e in enumerate(edges):
            if not isinstance(e, list) or len(e) < 3 or len(e) > 4:
                errors.append(f"edges[{ei}] must be [from, to, description, protocol].")
                continue
            a, b, desc = e[0], e[1], e[2]
            if a not in node_ids:
                errors.append(f"edges[{ei}] unknown source node '{a}'.")
            if b not in node_ids:
                errors.append(f"edges[{ei}] unknown target node '{b}'.")
            if a == b:
                errors.append(f"edges[{ei}] self-loop on '{a}' is not allowed.")
            if not isinstance(desc, str) or not desc.strip():
                errors.append(f"edges[{ei}] description must be a non-empty string.")
            if len(e) == 4 and (not isinstance(e[3], str) or not e[3].strip()):
                warnings.append(f"edges[{ei}] has an empty protocol tag.")
            if (a, b) in seen_edges:
                warnings.append(f"Duplicate directed edge ({a} -> {b}).")
            seen_edges.add((a, b))
            if a in degree:
                degree[a] += 1
            if b in degree:
                degree[b] += 1

    isolated = sorted(nid for nid, d in degree.items() if d == 0)
    if isolated:
        warnings.append(f"Isolated nodes with 0 edges: {isolated}")

    # 6. Core Pillars
    pillars = data.get("pillars", [])
    if not isinstance(pillars, list) or not pillars:
        errors.append("'pillars' must be a non-empty list of Core Pillars.")
    else:
        if len(pillars) < 3:
            warnings.append(f"Only {len(pillars)} Core Pillars defined; 4-6 is ideal.")
        for pi, p in enumerate(pillars):
            if not isinstance(p, dict):
                errors.append(f"pillars[{pi}] must be an object.")
                continue
            if not p.get("title") or not p.get("blurb"):
                errors.append(f"pillars[{pi}] requires non-empty 'title' and 'blurb'.")
            pnodes = p.get("nodes")
            if not isinstance(pnodes, list) or len(pnodes) < 2:
                errors.append(f"pillars[{pi}].nodes must list at least 2 valid node IDs.")
            else:
                for nid in pnodes:
                    if nid not in node_ids:
                        errors.append(f"pillars[{pi}] references unknown node '{nid}'.")

    # 7. Workflows
    workflows = data.get("workflows", [])
    if not isinstance(workflows, list) or not workflows:
        errors.append("'workflows' must be a non-empty list of Workflows.")
    else:
        if len(workflows) < 2:
            warnings.append(f"Only {len(workflows)} Workflow defined; 3-6 is ideal.")
        for wi, w in enumerate(workflows):
            if not isinstance(w, dict) or not w.get("title"):
                errors.append(f"workflows[{wi}] must have a non-empty 'title'.")
                continue
            steps = w.get("steps")
            if not isinstance(steps, list) or len(steps) < 3:
                errors.append(f"workflows[{wi}].steps must have at least 3 [node_id, narration] steps.")
                continue
            for si, st in enumerate(steps):
                if not isinstance(st, list) or len(st) != 2:
                    errors.append(f"workflows[{wi}].steps[{si}] must be [node_id, narration].")
                    continue
                if st[0] not in node_ids:
                    errors.append(f"workflows[{wi}].steps[{si}] unknown node '{st[0]}'.")
                if not isinstance(st[1], str) or not st[1].strip():
                    errors.append(f"workflows[{wi}].steps[{si}] narration must be non-empty.")

    # 8. Feedback Loops
    loops = data.get("loops", [])
    if not isinstance(loops, list):
        errors.append("'loops' must be a list.")
    else:
        if len(loops) < 2:
            warnings.append("Define at least 2 real Feedback Loops (Reinforcing R and/or Balancing B).")
        for li, lp in enumerate(loops):
            if not isinstance(lp, dict):
                errors.append(f"loops[{li}] must be an object.")
                continue
            for req in ("code", "title", "plain", "design"):
                if not isinstance(lp.get(req), str) or not lp[req].strip():
                    errors.append(f"loops[{li}].{req} must be a non-empty string.")
            if lp.get("kind") not in {"R", "B"}:
                errors.append(f"loops[{li}].kind must be 'R' (Reinforcing) or 'B' (Balancing).")
            lnodes = lp.get("nodes")
            if not isinstance(lnodes, list) or len(lnodes) < 2:
                errors.append(f"loops[{li}].nodes must contain at least 2 node IDs.")
            else:
                for nid in lnodes:
                    if nid not in node_ids:
                        errors.append(f"loops[{li}] unknown node '{nid}'.")
            ledges = lp.get("edges", [])
            if not isinstance(ledges, list) or not ledges:
                errors.append(f"loops[{li}].edges must list at least 1 [from, to] pair.")
            else:
                for ei, ed in enumerate(ledges):
                    if not isinstance(ed, list) or len(ed) != 2 or ed[0] not in node_ids or ed[1] not in node_ids:
                        errors.append(f"loops[{li}].edges[{ei}] invalid edge {ed}.")

    # 9. Failure Modes
    failures = data.get("failures", [])
    if not isinstance(failures, list):
        errors.append("'failures' must be a list.")
    else:
        if len(failures) < 2:
            warnings.append("Define at least 2 realistic Failure Mode stress-test scenarios.")
        for fi, fl in enumerate(failures):
            if not isinstance(fl, dict):
                errors.append(f"failures[{fi}] must be an object.")
                continue
            for req in ("id", "title", "plain", "design"):
                if not isinstance(fl.get(req), str) or not fl[req].strip():
                    errors.append(f"failures[{fi}].{req} must be a non-empty string.")
            for grp in ("down", "guard"):
                arr = fl.get(grp)
                if not isinstance(arr, list) or not arr:
                    errors.append(f"failures[{fi}].{grp} must be a non-empty list of node IDs.")
                else:
                    for nid in arr:
                        if nid not in node_ids:
                            errors.append(f"failures[{fi}].{grp} unknown node '{nid}'.")

    stats = {
        "nodes": len(node_ids),
        "hubs": hub_count,
        "status": status_counts,
        "zones": len(zones) if isinstance(zones, list) else 0,
        "bands": band_count,
        "edges": len(edges) if isinstance(edges, list) else 0,
        "pillars": len(pillars) if isinstance(pillars, list) else 0,
        "workflows": len(workflows) if isinstance(workflows, list) else 0,
        "loops": len(loops) if isinstance(loops, list) else 0,
        "failures": len(failures) if isinstance(failures, list) else 0,
    }
    return errors, warnings, stats


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a Glassbox atlas.json file.")
    parser.add_argument("input", type=Path, help="Path to atlas.json")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as errors")
    args = parser.parse_args()

    if not args.input.is_file():
        print(f"ERROR: File not found: {args.input}", file=sys.stderr)
        return 1

    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"ERROR: Invalid JSON in {args.input}: {exc}", file=sys.stderr)
        return 1

    errors, warnings, stats = validate_atlas(data)

    for w in warnings:
        print(f"WARN:  {w}")
    for e in errors:
        print(f"ERROR: {e}", file=sys.stderr)

    if errors or (args.strict and warnings):
        print(
            f"\nValidation FAILED ({len(errors)} error(s), {len(warnings)} warning(s)).",
            file=sys.stderr,
        )
        return 1

    st = stats["status"]
    print(
        f"Validation PASSED: {stats['nodes']} nodes ({stats['hubs']} hubs | "
        f"{st['built']} built, {st['wip']} partial, {st['planned']} planned), "
        f"{stats['edges']} edges, {stats['pillars']} pillars, "
        f"{stats['workflows']} workflows, {stats['loops']} loops, "
        f"{stats['failures']} failure modes."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
