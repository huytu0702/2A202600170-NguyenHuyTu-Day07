from __future__ import annotations

import json
import re
from pathlib import Path

from .chunking import RecursiveChunker
from .models import Document

SOURCE_PATTERN = re.compile(r"\*\*Source:\*\*\s*(https?://\S+)")

VINUNI_METADATA: dict[str, dict[str, str]] = {
    "vinuni_01": {"site": "vinuni", "topic": "overview", "audience": "general"},
    "vinuni_02": {"site": "vinuni", "topic": "academics", "audience": "general"},
    "vinuni_03": {"site": "admissions", "topic": "admission_faq", "audience": "prospective_student"},
    "vinuni_04": {"site": "admissions", "topic": "tuition_scholarship", "audience": "prospective_student"},
    "vinuni_05": {"site": "admissions", "topic": "programs", "audience": "prospective_student"},
    "vinuni_06": {"site": "vinuni", "topic": "campus_services", "audience": "current_student"},
    "vinuni_07": {"site": "registrar", "topic": "graduation", "audience": "current_student"},
    "vinuni_08": {"site": "vinuni", "topic": "student_portal", "audience": "current_student"},
}

RECOMMENDED_FILTERS: dict[str, dict[str, str]] = {
    "q1": {"site": "admissions"},
    "q2": {"topic": "tuition_scholarship"},
    "q3": {"topic": "programs"},
    "q4": {"site": "registrar"},
    "q5": {"topic": "campus_services"},
}


def extract_source_url(text: str) -> str:
    match = SOURCE_PATTERN.search(text)
    return match.group(1) if match else ""


def _base_doc_id(path: Path) -> str:
    parts = path.stem.split("_")
    if len(parts) >= 2:
        return "_".join(parts[:2])
    return path.stem


def build_chunk_documents(
    dataset_dir: str | Path,
    chunker: RecursiveChunker,
) -> list[Document]:
    dataset_path = Path(dataset_dir)
    documents: list[Document] = []

    for path in sorted(dataset_path.glob("*.md")):
        if path.name == "benchmark_queries.json":
            continue

        doc_id = _base_doc_id(path)
        raw_text = path.read_text(encoding="utf-8")
        source_url = extract_source_url(raw_text)
        chunk_texts = chunker.chunk(raw_text)
        metadata_template = {
            "source_url": source_url,
            "language": "vi",
            "source_file": path.name,
            "chunking_strategy": "recursive",
            **VINUNI_METADATA.get(doc_id, {}),
        }

        for chunk_index, chunk_text in enumerate(chunk_texts):
            documents.append(
                Document(
                    id=doc_id,
                    content=chunk_text,
                    metadata={
                        **metadata_template,
                        "chunk_index": chunk_index,
                        "total_chunks": len(chunk_texts),
                    },
                )
            )

    return documents


def dataset_inventory(dataset_dir: str | Path) -> list[dict[str, str | int]]:
    dataset_path = Path(dataset_dir)
    inventory: list[dict[str, str | int]] = []

    for path in sorted(dataset_path.glob("*.md")):
        if path.name == "benchmark_queries.json":
            continue

        raw_text = path.read_text(encoding="utf-8")
        doc_id = _base_doc_id(path)
        inventory.append(
            {
                "doc_id": doc_id,
                "source_file": path.name,
                "char_count": len(raw_text),
                "source_url": extract_source_url(raw_text),
                **VINUNI_METADATA.get(doc_id, {}),
            }
        )

    return inventory


def load_benchmark_queries(benchmark_path: str | Path) -> list[dict]:
    return json.loads(Path(benchmark_path).read_text(encoding="utf-8"))
