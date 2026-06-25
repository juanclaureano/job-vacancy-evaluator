#!/usr/bin/env python3
"""
Generic weighted scorer. Reads the USER's own rubric from a config JSON
(see references/config_template.json) — this script has no hardcoded
categories or point values of its own.

Bilingual output: use --lang en (default) or --lang es.

Usage:
    python3 score_vacante.py --config my_rubric.json --scores '{"Industry": 4, "Role": 3}' --lang en
    python3 score_vacante.py --config mi_rubrica.json --scores '{"Industria": 4, "Rol": 3}' --lang es
"""

import argparse
import json
import sys

TEXT = {
    "en": {
        "err_config": "ERROR: could not read config '{path}': {err}",
        "err_scores_json": "ERROR: --scores is not valid JSON: {err}",
        "err_no_dims": "ERROR: the config has no 'dimensions' defined. Run the setup interview first.",
        "err_missing": "Missing score for dimension '{name}' in --scores",
        "err_range": "'{name}': {given} is out of range (0-{max})",
        "err_extra": "--scores includes dimensions that don't exist in the config: {keys}",
        "header": "ERROR:",
        "bonus_line": "Bonus: +{bonus}",
        "total_line": "TOTAL SCORE: {total}/{scale}",
        "decision_line": "Decision: {label}",
        "no_bands": "(no decision bands configured)",
    },
    "es": {
        "err_config": "ERROR: no pude leer el config '{path}': {err}",
        "err_scores_json": "ERROR: --scores no es JSON válido: {err}",
        "err_no_dims": "ERROR: el config no tiene 'dimensions' definidas. Corre primero la entrevista de setup.",
        "err_missing": "Falta el score para la dimensión '{name}' en --scores",
        "err_range": "'{name}': {given} está fuera de rango (0-{max})",
        "err_extra": "--scores incluye dimensiones que no existen en el config: {keys}",
        "header": "ERROR:",
        "bonus_line": "Bono: +{bonus}",
        "total_line": "SCORE TOTAL: {total}/{scale}",
        "decision_line": "Decisión: {label}",
        "no_bands": "(sin bandas de decisión configuradas)",
    },
}


def decision_band(total: float, bands: list, t: dict) -> str:
    for band in sorted(bands, key=lambda b: -b["min"]):
        if total >= band["min"]:
            return band["label"]
    return t["no_bands"]


def main():
    p = argparse.ArgumentParser(description="Score a vacante/opportunity using a user-defined rubric")
    p.add_argument("--config", required=True, help="Path to the user's personal rubric config JSON")
    p.add_argument("--scores", required=True, help="JSON dict of dimension name -> points given")
    p.add_argument("--bonus", type=float, default=0, help="Bonus points to apply (capped at config's bonus_max)")
    p.add_argument("--lang", choices=["en", "es"], default="en", help="Output language: en or es")
    p.add_argument("--json", action="store_true", help="Output as JSON instead of plain text")
    args = p.parse_args()
    t = TEXT[args.lang]

    try:
        with open(args.config, "r", encoding="utf-8") as f:
            config = json.load(f)
    except Exception as e:
        print(t["err_config"].format(path=args.config, err=e))
        sys.exit(1)

    try:
        scores = json.loads(args.scores)
    except Exception as e:
        print(t["err_scores_json"].format(err=e))
        sys.exit(1)

    dimensions = config.get("dimensions", [])
    if not dimensions:
        print(t["err_no_dims"])
        sys.exit(1)

    errors = []
    max_total = 0
    given_total = 0.0
    breakdown = []
    for dim in dimensions:
        name = dim["name"]
        max_pts = dim["max_points"]
        max_total += max_pts
        given = scores.get(name)
        if given is None:
            errors.append(t["err_missing"].format(name=name))
            continue
        if not (0 <= given <= max_pts):
            errors.append(t["err_range"].format(name=name, given=given, max=max_pts))
            continue
        given_total += given
        breakdown.append((name, given, max_pts))

    extra_keys = set(scores.keys()) - {d["name"] for d in dimensions}
    if extra_keys:
        errors.append(t["err_extra"].format(keys=sorted(extra_keys)))

    if errors:
        print(t["header"])
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)

    scale_to = config.get("scale_to", 10)
    bonus_max = config.get("bonus_max", 0)
    bonus_applied = min(args.bonus, bonus_max) if args.bonus else 0

    if max_total != scale_to and max_total > 0:
        scaled_total = (given_total / max_total) * scale_to
    else:
        scaled_total = given_total

    total = round(scaled_total + bonus_applied, 2)

    bands = config.get("decision_bands", [])
    label = decision_band(total, bands, t) if bands else t["no_bands"]

    result = {
        "breakdown": [{"dimension": n, "given": g, "max": m} for n, g, m in breakdown],
        "subtotal_before_bonus": round(scaled_total, 2),
        "bonus_applied": bonus_applied,
        "score_total": total,
        "scale": scale_to,
        "decision": label,
    }

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        for n, g, m in breakdown:
            print(f"{n}: {g}/{m}")
        if bonus_applied:
            print(t["bonus_line"].format(bonus=bonus_applied))
        print(t["total_line"].format(total=total, scale=scale_to))
        print(t["decision_line"].format(label=label))


if __name__ == "__main__":
    main()
