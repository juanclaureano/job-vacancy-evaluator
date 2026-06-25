#!/usr/bin/env python3
"""
Generic pipeline appender (bilingual output via --lang en|es).

1) --xlsx given (existing file): auto-detects the header row, matches the
   provided row values to columns by header name, and copies formatting from
   the last filled data row.

2) --new given (no existing file): creates a brand-new workbook with the
   columns from --columns (comma-separated, in order).

Usage:
    python3 append_pipeline.py --xlsx my_pipeline.xlsx --output my_pipeline_updated.xlsx \\
        --sheet "Pipeline" --row-json '{"COMPANY": "Acme", "ROLE": "BA", "TOTAL SCORE": 8}' --lang en

    python3 append_pipeline.py --new --columns "EMPRESA,PUESTO,SCORE TOTAL,ESTADO,NOTAS" \\
        --output mi_pipeline.xlsx --sheet "Pipeline" \\
        --row-json '{"EMPRESA": "Acme", "PUESTO": "BA", "SCORE TOTAL": 8}' --lang es
"""

import argparse
import json
import re
import sys
from copy import copy

try:
    import openpyxl
    from openpyxl.styles import Font
except ImportError:
    print("ERROR: openpyxl is not installed. Run: pip install openpyxl --break-system-packages")
    sys.exit(1)

TEXT = {
    "en": {
        "err_row_json": "ERROR: --row-json is not valid JSON: {err}",
        "row_ready": "=== Row ready (text) ===\n",
        "dry_run": "(--dry-run: no file was written)",
        "err_new_columns": "ERROR: --new requires --columns",
        "new_created": "=== New pipeline created ===\nColumns: {cols}\nSaved to: {out}",
        "err_no_source": "ERROR: specify --xlsx (existing file) or --new (create one)",
        "sheet_fallback": "Note: sheet '{wanted}' not found, using '{used}' instead.",
        "unmatched": "Note: these fields didn't match any column and were ignored: {keys}",
        "updated": "=== Excel updated ===\nRow added at position {new_row} (after row {last_row}, headers in row {header_row}).\nSaved to: {out}",
    },
    "es": {
        "err_row_json": "ERROR: --row-json no es JSON válido: {err}",
        "row_ready": "=== Fila lista (texto) ===\n",
        "dry_run": "(--dry-run: no se escribió ningún archivo)",
        "err_new_columns": "ERROR: --new requiere --columns",
        "new_created": "=== Pipeline nuevo creado ===\nColumnas: {cols}\nGuardado en: {out}",
        "err_no_source": "ERROR: especifica --xlsx (archivo existente) o --new (crear uno)",
        "sheet_fallback": "Aviso: no encontré la hoja '{wanted}', usando '{used}' en su lugar.",
        "unmatched": "Aviso: estos campos no coincidieron con ninguna columna y se ignoraron: {keys}",
        "updated": "=== Excel actualizado ===\nFila agregada en la posición {new_row} (después de la fila {last_row}, encabezados en fila {header_row}).\nGuardado en: {out}",
    },
}


def normalize(text: str) -> str:
    if text is None:
        return ""
    text = str(text).lower()
    text = re.sub(r"[^\w\s]", "", text, flags=re.UNICODE)
    return text.strip()


def find_header_row(ws, max_scan=10) -> int:
    best_row, best_count = 1, -1
    for r in range(1, min(max_scan, ws.max_row) + 1):
        count = sum(1 for c in range(1, ws.max_column + 1) if ws.cell(row=r, column=c).value not in (None, ""))
        if count > best_count:
            best_row, best_count = r, count
    return best_row


def find_last_filled_row(ws, header_row: int) -> int:
    last = header_row
    for r in range(header_row + 1, ws.max_row + 1):
        if any(ws.cell(row=r, column=c).value not in (None, "") for c in range(1, ws.max_column + 1)):
            last = r
    return last


def copy_row_style(ws, source_row: int, target_row: int, num_cols: int):
    for c in range(1, num_cols + 1):
        src = ws.cell(row=source_row, column=c)
        dst = ws.cell(row=target_row, column=c)
        dst.font = copy(src.font)
        dst.fill = copy(src.fill)
        dst.border = copy(src.border)
        dst.alignment = copy(src.alignment)
        dst.number_format = src.number_format
    src_dim = ws.row_dimensions.get(source_row)
    if src_dim is not None and src_dim.height:
        ws.row_dimensions[target_row].height = src_dim.height


def main():
    p = argparse.ArgumentParser(description="Append a row to a personal vacante/opportunity pipeline")
    p.add_argument("--xlsx", help="Path to an EXISTING writable copy of the pipeline workbook")
    p.add_argument("--new", action="store_true", help="Create a brand-new pipeline file instead of using --xlsx")
    p.add_argument("--columns", help="Comma-separated column headers, required when using --new")
    p.add_argument("--output", required=True, help="Path to write the resulting workbook")
    p.add_argument("--sheet", default="Pipeline")
    p.add_argument("--row-json", required=True, dest="row_json", help="JSON dict of {header_name: value}")
    p.add_argument("--dry-run", action="store_true", help="Only print the row, don't write the xlsx")
    p.add_argument("--lang", choices=["en", "es"], default="en", help="Output language: en or es")
    args = p.parse_args()
    t = TEXT[args.lang]

    try:
        row_data = json.loads(args.row_json)
    except Exception as e:
        print(t["err_row_json"].format(err=e))
        sys.exit(1)

    print(t["row_ready"])
    for k, v in row_data.items():
        print(f"{k}: {v}")
    print()

    if args.dry_run:
        print(t["dry_run"])
        return

    if args.new:
        if not args.columns:
            print(t["err_new_columns"])
            sys.exit(1)
        columns = [c.strip() for c in args.columns.split(",")]
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = args.sheet
        for idx, col in enumerate(columns, start=1):
            cell = ws.cell(row=1, column=idx, value=col)
            cell.font = Font(bold=True)
        new_row = 2
        for idx, col in enumerate(columns, start=1):
            value = row_data.get(col)
            if value is None:
                for k, v in row_data.items():
                    if normalize(k) == normalize(col):
                        value = v
                        break
            ws.cell(row=new_row, column=idx, value=value)
        wb.save(args.output)
        print(t["new_created"].format(cols=columns, out=args.output))
        return

    if not args.xlsx:
        print(t["err_no_source"])
        sys.exit(1)

    wb = openpyxl.load_workbook(args.xlsx)
    if args.sheet in wb.sheetnames:
        ws = wb[args.sheet]
    else:
        ws = wb[wb.sheetnames[0]]
        print(t["sheet_fallback"].format(wanted=args.sheet, used=ws.title))

    header_row = find_header_row(ws)
    num_cols = ws.max_column
    headers = {c: ws.cell(row=header_row, column=c).value for c in range(1, num_cols + 1)}

    last_row = find_last_filled_row(ws, header_row)
    new_row = last_row + 1

    if last_row > header_row:
        copy_row_style(ws, last_row, new_row, num_cols)

    for col_idx, header_text in headers.items():
        if not header_text:
            continue
        value = row_data.get(header_text)
        if value is None:
            for k, v in row_data.items():
                if normalize(k) == normalize(header_text):
                    value = v
                    break
        if value is not None:
            ws.cell(row=new_row, column=col_idx, value=value)

    matched_keys = set()
    for header_text in headers.values():
        for k in row_data:
            if header_text and normalize(k) == normalize(header_text):
                matched_keys.add(k)
    unmatched = set(row_data.keys()) - matched_keys
    if unmatched:
        print(t["unmatched"].format(keys=sorted(unmatched)))

    wb.save(args.output)
    print(t["updated"].format(new_row=new_row, last_row=last_row, header_row=header_row, out=args.output))


if __name__ == "__main__":
    main()
