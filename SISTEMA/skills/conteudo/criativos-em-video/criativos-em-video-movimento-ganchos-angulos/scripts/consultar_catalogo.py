#!/usr/bin/env python3
"""Busca local somente de leitura; não confunde resultado com leitura da fonte."""
import argparse
import json
import unicodedata
from pathlib import Path


def normalized(text):
    return unicodedata.normalize('NFKD', text).encode('ascii', 'ignore').decode().lower()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--catalogo', required=True, type=Path)
    parser.add_argument('--consulta', required=True)
    parser.add_argument('--limite', type=int, default=8)
    args = parser.parse_args()
    if not 1 <= args.limite <= 50:
        parser.error('--limite deve ficar entre 1 e 50')
    path = args.catalogo.expanduser()
    if path.is_symlink() or not path.is_file():
        parser.error('o catálogo deve ser um arquivo local regular, sem symlink')
    data = json.loads(path.read_text(encoding='utf-8'))
    records = data if isinstance(data, list) else data.get('records', [])
    terms = normalized(args.consulta).split()
    scored = []
    for record in records:
        text = normalized(json.dumps(record, ensure_ascii=False))
        score = sum(term in text for term in terms)
        if terms and score:
            scored.append((score, record))
    scored.sort(key=lambda value: (-value[0], value[1].get('id', '')))
    print(json.dumps({'consulta': args.consulta, 'catalogo': str(path.resolve()),
                      'total_resultados': len(scored),
                      'aviso': 'Busca no catálogo, não leitura da fonte. Abra a peça e respeite seu campo de cobertura.',
                      'resultados': [value[1] for value in scored[:args.limite]]},
                     ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
