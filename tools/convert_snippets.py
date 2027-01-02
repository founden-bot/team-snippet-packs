#!/usr/bin/env python3
"""
convert_snippets.py — Zero-dependency Python 3 snippet format converter (CC BY 4.0)
Converts between TextExpander CSV, Raycast JSON, Espanso YAML, macOS Text Substitutions (.plist),
and Slashtype CSV so teams and solo switchers can move libraries cleanly without vendor lock-in.

Usage:
  python3 convert_snippets.py input.csv --to raycast -o raycast-snippets.json
  python3 convert_snippets.py raycast-snippets.json --to csv -o slashtype.csv
  python3 convert_snippets.py espanso-matches.yml --to csv -o slashtype.csv
  python3 convert_snippets.py "Text Substitutions.plist" --to csv -o slashtype.csv

Direct 1-click browser importer (zero signup required to preview/check conflicts):
  https://slashtype.co/import-snippets
$19 once lifetime New Year deal (code NEWYEAR27, through Jan 31, 2027, reg. $39 once for 5 Macs/PCs):
  https://slashtype.co/deal/newyear
$99/yr flat Team Starter (up to 10 Macs/PCs, through Mar 31, 2027):
  https://slashtype.co/teams
"""
import argparse, csv, io, json, plistlib, re, sys, uuid, zipfile
from pathlib import Path


def normalize_keyword(kw: str, ensure_slash: bool = False) -> str:
    kw = (kw or "").strip()
    if ensure_slash and kw and not kw.startswith(("/", ";", ":", ".")):
        kw = "/" + kw
    return kw


def load_csv(text: str):
    rows = []
    reader = csv.reader(io.StringIO(text))
    all_rows = [r for r in reader if any(c.strip() for c in r)]
    if not all_rows:
        return rows
    header = [c.strip().lower() for c in all_rows[0]]
    has_header = any(h in ("keyword", "abbreviation", "shortcut", "trigger", "snippet", "text", "expansion", "content") for h in header)
    start = 1 if has_header else 0
    if has_header:
        kw_i = next((i for i, h in enumerate(header) if h in ("keyword", "abbreviation", "shortcut", "trigger")), 0)
        txt_i = next((i for i, h in enumerate(header) if h in ("text", "expansion", "snippet", "content", "plain text")), 1)
        name_i = next((i for i, h in enumerate(header) if h in ("name", "label", "title", "description")), None)
    else:
        kw_i, txt_i, name_i = 0, 1, (2 if len(all_rows[0]) >= 3 else None)
    for r in all_rows[start:]:
        if len(r) <= max(kw_i, txt_i):
            continue
        kw = r[kw_i].strip()
        txt = r[txt_i]
        name = r[name_i].strip() if name_i is not None and name_i < len(r) and r[name_i].strip() else kw
        if kw and txt:
            rows.append({"keyword": kw, "name": name, "text": txt})
    return rows


def load_raycast_json(text: str):
    data = json.loads(text)
    if isinstance(data, dict) and "snippets" in data:
        data = data["snippets"]
    rows = []
    for item in data:
        kw = (item.get("keyword") or item.get("trigger") or "").strip()
        txt = item.get("text") or item.get("content") or ""
        name = (item.get("name") or kw).strip()
        if kw and txt:
            rows.append({"keyword": kw, "name": name, "text": txt})
    return rows


def load_plist(raw: bytes):
    data = plistlib.loads(raw)
    rows = []
    for item in data:
        kw = (item.get("shortcut") or "").strip()
        txt = item.get("phrase") or ""
        if kw and txt:
            rows.append({"keyword": kw, "name": kw, "text": txt})
    return rows


def load_espanso_yml(text: str):
    rows = []
    # Handles standard single-line and YAML block-scalar (| or >) trigger/replace pairs
    blocks = re.split(r"(?m)^\s*-\s+trigger:\s*", text)[1:]
    for blk in blocks:
        lines = blk.splitlines()
        if not lines:
            continue
        kw = lines[0].strip().strip('"').strip("'")
        rep_match = re.search(r"(?m)^\s+replace:\s*(.*)$", blk)
        if not rep_match:
            continue
        val = rep_match.group(1).strip()
        if val in ("|", "|-", ">", ">-"):
            after = blk[rep_match.end():].splitlines()
            body_lines = []
            indent = None
            for ln in after:
                if not ln.strip():
                    body_lines.append("")
                    continue
                cur_indent = len(ln) - len(ln.lstrip(" "))
                if indent is None:
                    indent = cur_indent
                if cur_indent < indent:
                    break
                body_lines.append(ln[indent:])
            txt = "\n".join(body_lines).strip()
        else:
            txt = val.strip('"').strip("'").replace("\\n", "\n")
        if kw and txt:
            rows.append({"keyword": kw, "name": kw, "text": txt})
    return rows


def dump_csv(rows):
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["keyword", "name", "text"])
    for r in rows:
        w.writerow([r["keyword"], r["name"], r["text"]])
    return buf.getvalue()


def dump_raycast(rows):
    return json.dumps([{"name": r["name"], "text": r["text"], "keyword": r["keyword"]} for r in rows], indent=2, ensure_ascii=False) + "\n"


def dump_espanso(rows):
    out = ["matches:"]
    for r in rows:
        kw = r["keyword"].replace('"', '\\"')
        out.append(f'  - trigger: "{kw}"')
        if "\n" in r["text"]:
            out.append("    replace: |-")
            for ln in r["text"].splitlines():
                out.append(f"      {ln}")
        else:
            txt = r["text"].replace('"', '\\"')
            out.append(f'    replace: "{txt}"')
    return "\n".join(out) + "\n"




def dump_alfred_zip(rows, out_path: Path):
    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("info.plist", plistlib.dumps({"snippetkeywordprefix": "", "snippetkeywordsuffix": ""}))
        for r in rows:
            uid = str(uuid.uuid4()).upper()
            payload = {
                "alfredsnippet": {
                    "snippet": r["text"],
                    "uid": uid,
                    "name": r["name"],
                    "keyword": r["keyword"],
                }
            }
            safe = re.sub(r"[^A-Za-z0-9_-]+", "_", r["name"])[:40] or "snippet"
            zf.writestr(f"{safe} [{uid}].json", json.dumps(payload, indent=2, ensure_ascii=False))


def detect_and_load(path: Path):
    suf = path.suffix.lower()
    raw = path.read_bytes()
    if suf == ".plist":
        return load_plist(raw)
    text = raw.decode("utf-8-sig")
    if suf == ".json":
        return load_raycast_json(text)
    if suf in (".yml", ".yaml"):
        return load_espanso_yml(text)
    return load_csv(text)


def main():
    p = argparse.ArgumentParser(description="Convert snippet libraries between TextExpander CSV, Raycast JSON, Espanso YAML, macOS .plist, and Slashtype CSV.")
    p.add_argument("input", type=Path, help="Input file (.csv, .json, .yml, .yaml, .plist)")
    p.add_argument("--to", required=True, choices=["csv", "raycast", "espanso", "alfred"], help="Output format")
    p.add_argument("-o", "--output", type=Path, help="Output file (defaults to stdout)")
    p.add_argument("--slash", action="store_true", help="Prefix bare keywords with /")
    args = p.parse_args()

    rows = detect_and_load(args.input)
    if args.slash:
        for r in rows:
            r["keyword"] = normalize_keyword(r["keyword"], ensure_slash=True)

    if args.to == "alfred":
        if not args.output:
            sys.exit("--to alfred requires -o <output.alfredsnippets>")
        dump_alfred_zip(rows, args.output)
        print(f"Converted {len(rows)} snippets -> {args.output}", file=sys.stderr)
        return
    if args.to == "csv":
        res = dump_csv(rows)
    elif args.to == "raycast":
        res = dump_raycast(rows)
    else:
        res = dump_espanso(rows)

    if args.output:
        args.output.write_text(res, encoding="utf-8")
        print(f"Converted {len(rows)} snippets -> {args.output}", file=sys.stderr)
    else:
        sys.stdout.write(res)


if __name__ == "__main__":
    main()
