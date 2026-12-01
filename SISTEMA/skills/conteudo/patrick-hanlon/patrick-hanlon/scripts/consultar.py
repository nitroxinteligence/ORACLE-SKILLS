from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys
import unicodedata
from typing import Any


def normalize(text: str) -> str:
    decomposed = unicodedata.normalize("NFKD", text.lower())
    ascii_text = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9]+", " ", ascii_text).strip()


def tokens(text: str) -> list[str]:
    return [token for token in normalize(text).split() if len(token) > 1]


def read_frontmatter_value(text: str, key: str) -> str | None:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end < 0:
        return None
    for line in text[4:end].splitlines():
        if line.startswith(key + ":"):
            value = line.split(":", 1)[1].strip()
            if value.startswith('"') and value.endswith('"'):
                try:
                    decoded = json.loads(value)
                    return decoded if isinstance(decoded, str) else str(decoded)
                except json.JSONDecodeError:
                    return value[1:-1]
            if value == "null":
                return None
            return value.strip("'")
    return None


def strip_frontmatter(text: str) -> str:
    if not text.startswith("---\n"):
        return text
    end = text.find("\n---\n", 4)
    if end < 0:
        return text
    return text[end + len("\n---\n"):]


def parse_source_lines(block: str) -> list[dict[str, Any]]:
    lines = block.splitlines()
    refs = []
    source_re = re.compile(
        r"^- Fonte: \[\[([^|\]]+)\|([^\]]+)\]\] "
        r"\(ID: ([A-Z]+\d+)(?: \(alias de ([A-Z]+\d+)\))?; papel: ([^)]+)\)$"
    )
    current = None
    for line in lines:
        match = source_re.match(line)
        if match:
            current = {
                "wikilink_path": match.group(1),
                "label": match.group(2),
                "id": match.group(3),
                "canonical_id": match.group(4) or match.group(3),
                "role": match.group(5),
                "locator": "",
                "attribution": "",
            }
            refs.append(current)
            continue
        if current and line.startswith("  Localizador: "):
            current["locator"] = line[len("  Localizador: "):].strip()
        elif current and line.startswith("  Atribuição: "):
            current["attribution"] = line[len("  Atribuição: "):].strip()
    return refs


def parse_qna_file(path: Path) -> list[dict[str, Any]]:
    text = path.read_text(encoding="utf-8")
    theme = read_frontmatter_value(text, "theme") or path.stem
    body = strip_frontmatter(text)
    title_match = re.search(r"(?m)^# (.+)$", body)
    theme_label = title_match.group(1).strip() if title_match else theme
    header_re = re.compile(r"(?m)^## (PH-QA-\d{3,}): (.+)$")
    matches = list(header_re.finditer(body))
    items = []
    for index, match in enumerate(matches):
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(body)
        block = body[start:end].strip()
        answer_match = re.search(
            r"(?ms)^### Resposta\s*\n(.*?)\n### Fontes e localizadores(?:\s*\n|$)",
            block,
        )
        answer = answer_match.group(1).strip() if answer_match else ""
        level_match = re.search(r"(?m)^\*\*Tipo:\*\*\s*(.+?)\s{2,}$", block)
        confidence_match = re.search(r"(?m)^\*\*Confiança:\*\*\s*(.+)$", block)
        refs = parse_source_lines(block)
        qa_id = match.group(1)
        question = match.group(2).strip()
        if not answer:
            continue
        items.append({
            "id": qa_id,
            "theme": theme,
            "theme_label": theme_label,
            "question": question,
            "answer": answer,
            "level": level_match.group(1).strip() if level_match else "",
            "confidence": confidence_match.group(1).strip() if confidence_match else "",
            "sources": refs,
            "note_path": str(path),
        })
    return items


def load_aliases(package_root: Path) -> dict[str, str]:
    registry_path = package_root / "etl" / "registro-fontes.json"
    if not registry_path.exists():
        return {}
    registry = json.loads(registry_path.read_text(encoding="utf-8"))
    return {
        item["id"]: item["alias_of"]
        for item in registry.get("aliases", [])
        if item.get("id") and item.get("alias_of")
    }


def load_items(package_root: Path) -> list[dict[str, Any]]:
    qa_dir = package_root / "qa"
    items = []
    for path in sorted(qa_dir.glob("*.md")):
        if path.name == "indice.md":
            continue
        items.extend(parse_qna_file(path))
    return items


def item_search_text(item: dict[str, Any]) -> str:
    source_text = " ".join(
        " ".join([
            str(ref.get("id", "")),
            str(ref.get("canonical_id", "")),
            str(ref.get("locator", "")),
            str(ref.get("attribution", "")),
            str(ref.get("label", "")),
        ])
        for ref in item.get("sources", [])
    )
    return " ".join([
        str(item.get("question", "")),
        str(item.get("answer", "")),
        str(item.get("theme", "")),
        str(item.get("theme_label", "")),
        source_text,
    ])


def score_item(item: dict[str, Any], query_terms: list[str]) -> int:
    question = normalize(item.get("question", ""))
    answer = normalize(item.get("answer", ""))
    theme = normalize(item.get("theme", ""))
    theme_label = normalize(item.get("theme_label", ""))
    sources = normalize(" ".join(
        " ".join([
            str(ref.get("id", "")),
            str(ref.get("canonical_id", "")),
            str(ref.get("locator", "")),
            str(ref.get("attribution", "")),
        ])
        for ref in item.get("sources", [])
    ))
    score = 0
    for term in set(query_terms):
        if term in question:
            score += 4
        if term in theme:
            score += 3
        if term in theme_label:
            score += 3
        if term in answer:
            score += 2
        if term in sources:
            score += 1
    return score


def search_items(
    items: list[dict[str, Any]],
    query: str,
    theme_filter: str | None,
    source_filter: str | None,
    aliases: dict[str, str],
    limit: int,
) -> list[dict[str, Any]]:
    query_terms = tokens(query)
    normalized_theme = normalize(theme_filter or "")
    canonical_filter = aliases.get((source_filter or "").upper(), (source_filter or "").upper())
    selected = []
    for item in items:
        if normalized_theme:
            item_theme = normalize(item.get("theme", ""))
            theme_label = normalize(item.get("theme_label", ""))
            if normalized_theme not in item_theme and normalized_theme not in theme_label:
                if not item_theme.startswith(normalized_theme):
                    continue
        if source_filter:
            ids = {
                str(ref.get("id", "")).upper() for ref in item.get("sources", [])
            }
            canonical_ids = {
                str(ref.get("canonical_id", "")).upper() for ref in item.get("sources", [])
            }
            if source_filter.upper() not in ids and canonical_filter.upper() not in canonical_ids:
                continue
        score = score_item(item, query_terms) if query_terms else 0
        if query_terms and score == 0:
            continue
        selected.append((score, item))
    selected.sort(key=lambda pair: (-pair[0], pair[1]["id"]))
    return [item for _, item in selected[:limit]]


def format_result(item: dict[str, Any]) -> dict[str, Any]:
    return {
        "id": item["id"],
        "theme": item["theme"],
        "theme_label": item.get("theme_label", ""),
        "question": item["question"],
        "answer": item["answer"],
        "level": item.get("level", ""),
        "confidence": item.get("confidence", ""),
        "sources": [
            {
                "id": ref.get("id"),
                "canonical_id": ref.get("canonical_id"),
                "role": ref.get("role"),
                "locator": ref.get("locator"),
                "attribution": ref.get("attribution"),
                "wikilink_path": ref.get("wikilink_path"),
            }
            for ref in item.get("sources", [])
        ],
        "note_path": item.get("note_path"),
    }


def print_text(results: list[dict[str, Any]]) -> None:
    if not results:
        print("Nenhuma resposta encontrada. A busca é lexical e um resultado vazio não prova ausência do tema.")
        return
    for item in results:
        print(f"{item['id']} | {item['question']}")
        print(f"Tema: {item['theme']}")
        print(f"Tipo: {item.get('level', '')} | Confiança: {item.get('confidence', '')}")
        print("Resposta:")
        print(item["answer"])
        print("Fontes e localizadores:")
        for ref in item.get("sources", []):
            source_id = ref.get("id") or ""
            canonical_id = ref.get("canonical_id") or source_id
            if source_id != canonical_id:
                label = f"{source_id} alias de {canonical_id}"
            else:
                label = source_id
            print(f"- {label} [{ref.get('role', '')}]: {ref.get('locator', '')}")
            if ref.get("attribution"):
                print(f"  Atribuição: {ref['attribution']}")
        print(f"Nota: {item.get('note_path', '')}")
        print("")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Busca lexical nas Q&As locais do acervo Patrick Hanlon."
    )
    parser.add_argument("consulta", nargs="*", help="Termos em português ou inglês.")
    parser.add_argument("--tema", "--theme", dest="theme", help="ID de tema ou parte dele.")
    parser.add_argument("--fonte", "--source", dest="source", help="ID da fonte, como B018 ou W001.")
    parser.add_argument("--limit", "--limite", dest="limit", type=int, default=8)
    parser.add_argument(
        "--format",
        "--formato",
        dest="output_format",
        choices=("text", "texto", "json"),
        default="text",
    )
    args = parser.parse_args()
    if args.limit < 1 or args.limit > 100:
        parser.error("--limit deve ficar entre 1 e 100.")

    package_root = Path(__file__).resolve().parents[1]
    if not (package_root / "qa").is_dir():
        print(f"Acervo Q&A não encontrado: {package_root / 'qa'}", file=sys.stderr)
        return 2
    items = load_items(package_root)
    aliases = load_aliases(package_root)
    query = " ".join(args.consulta)
    results = search_items(
        items,
        query,
        args.theme,
        args.source,
        aliases,
        args.limit,
    )
    formatted = [format_result(item) for item in results]
    if args.output_format == "json":
        print(json.dumps({
            "count": len(formatted),
            "results": formatted,
        }, ensure_ascii=False, indent=2))
    else:
        print_text(formatted)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
