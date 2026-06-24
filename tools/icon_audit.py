#!/usr/bin/env python3
"""Audita o uso de tokens de ícone (:material-...: e :fontawesome-...:) nos arquivos do projeto.

Uso:
  python tools/icon_audit.py --report icons_report.csv

O script busca em arquivos .md, .html, .yml e .yaml e gera um CSV com ocorrências.
"""
import re
import csv
import argparse
from pathlib import Path

ICON_PATTERNS = [r":material-[a-z0-9._-]+:", r":fontawesome-[a-z0-9._-]+:"]
EXTS = [".md", ".html", ".yml", ".yaml"]


def find_icons(root: Path):
    results = []
    regex = re.compile(r"(:(?:material|fontawesome)-[a-z0-9._-]+:)", re.IGNORECASE)
    for p in root.rglob("*"):
        if p.suffix.lower() in EXTS:
            try:
                text = p.read_text(encoding="utf-8")
            except Exception:
                continue
            for m in regex.finditer(text):
                results.append((str(p.relative_to(root)), m.group(1)))
    return results


def write_csv(rows, out_path: Path):
    with out_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["file","icon_token"])
        for r in rows:
            writer.writerow(r)


def main():
    parser = argparse.ArgumentParser(description="Audita tokens de ícone no projeto")
    parser.add_argument("--report", help="Caminho CSV para salvar relatório", default=None)
    parser.add_argument("--root", help="Pasta raiz do projeto", default=".")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    rows = find_icons(root)
    if not rows:
        print("Nenhum token de ícone encontrado.")
        return
    counts = {}
    for _, token in rows:
        counts[token] = counts.get(token, 0) + 1

    print("Resumo de tokens encontrados:")
    for token, cnt in sorted(counts.items(), key=lambda x: -x[1]):
        print(f"{token}: {cnt}")

    if args.report:
        write_csv(rows, Path(args.report))
        print(f"Relatório salvo em: {args.report}")


if __name__ == "__main__":
    main()
