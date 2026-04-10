from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src import EmbeddingStore, KnowledgeBaseAgent, OpenAIEmbedder, RecursiveChunker
from src.llm import DEFAULT_OPENAI_CHAT_MODEL, OPENAI_CHAT_MODEL_ENV, build_openai_chat_llm
from src.vinuni import RECOMMENDED_FILTERS, build_chunk_documents, dataset_inventory, load_benchmark_queries


def _make_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run the VinUni benchmark with RecursiveChunker + ChromaDB.")
    parser.add_argument("--dataset-dir", default="vinuni-md", help="Directory containing the VinUni markdown files.")
    parser.add_argument(
        "--benchmark-file",
        default="vinuni-md/benchmark_queries.json",
        help="Path to the benchmark query set.",
    )
    parser.add_argument("--chunk-size", type=int, default=1500, help="Recursive chunk size.")
    parser.add_argument("--top-k", type=int, default=3, help="Number of retrieved chunks per query.")
    parser.add_argument(
        "--collection-name",
        default="vinuni_recursive_personal",
        help="Chroma collection name for this benchmark run.",
    )
    parser.add_argument(
        "--persist-dir",
        default=os.getenv("CHROMA_PERSIST_DIR", "./chroma_data"),
        help="Directory used by ChromaDB PersistentClient.",
    )
    parser.add_argument(
        "--output-json",
        default="report/vinuni_recursive_benchmark.json",
        help="Path to the JSON benchmark report.",
    )
    parser.add_argument(
        "--output-md",
        default="report/vinuni_recursive_benchmark.md",
        help="Path to the markdown benchmark summary.",
    )
    return parser


def _write_markdown_summary(output_path: Path, payload: dict) -> None:
    lines = [
        "# VinUni Recursive Benchmark",
        "",
        f"- Collection: `{payload['config']['collection_name']}`",
        f"- Chunk size: `{payload['config']['chunk_size']}`",
        f"- Top-k: `{payload['config']['top_k']}`",
        f"- Embedding model: `{payload['config']['embedding_model']}`",
        f"- Chat model: `{payload['config']['chat_model']}`",
        f"- Chroma persist dir: `{payload['config']['persist_dir']}`",
        f"- Indexed chunks: `{payload['dataset']['chunk_count']}`",
        "",
        "## Queries",
        "",
    ]

    for result in payload["results"]:
        lines.extend(
            [
                f"### {result['id']}: {result['query']}",
                "",
                f"- Expected sources: {', '.join(result['expected_sources']) if result['expected_sources'] else 'N/A'}",
                f"- Relevant source in top-{payload['config']['top_k']}: `{result['has_expected_source_in_top_k']}`",
                f"- Top-1 source: `{result['top_1'].get('source_url', '')}`",
                f"- Top-1 neg_distance (`=-distance`): `{result['top_1'].get('score', 0.0):.4f}`",
                f"- Agent answer: {result['agent_answer']}",
                "",
                "**Top-3 retrieved chunks**",
                "",
            ]
        )
        for index, chunk in enumerate(result["retrieval"], start=1):
            lines.extend(
                [
                    f"{index}. neg_distance={chunk['score']:.4f} source={chunk['metadata'].get('source_url', '')}",
                    "",
                    "```text",
                    chunk["content"],
                    "```",
                    "",
                ]
            )
        lines.append("")

    if payload["filtered_examples"]:
        lines.extend(["## Filtered Retrieval Examples", ""])
        for filtered in payload["filtered_examples"]:
            lines.extend(
                [
                    f"### {filtered['id']} with filter `{json.dumps(filtered['metadata_filter'], ensure_ascii=False)}`",
                    "",
                    f"- Agent answer: {filtered['agent_answer']}",
                    "",
                ]
            )
            for index, chunk in enumerate(filtered["retrieval"], start=1):
                lines.extend(
                    [
                        f"{index}. neg_distance={chunk['score']:.4f} source={chunk['metadata'].get('source_url', '')}",
                        "",
                        "```text",
                        chunk["content"],
                        "```",
                        "",
                    ]
                )
            lines.append("")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    parser = _make_arg_parser()
    args = parser.parse_args()

    load_dotenv(override=False)

    embedding_model = os.getenv("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small")
    chat_model = os.getenv(OPENAI_CHAT_MODEL_ENV, DEFAULT_OPENAI_CHAT_MODEL)

    chunker = RecursiveChunker(chunk_size=args.chunk_size)
    chunk_documents = build_chunk_documents(args.dataset_dir, chunker)
    inventory = dataset_inventory(args.dataset_dir)

    embedder = OpenAIEmbedder(model_name=embedding_model)
    llm = build_openai_chat_llm(model_name=chat_model)

    store = EmbeddingStore(
        collection_name=args.collection_name,
        embedding_fn=embedder,
        persist_directory=args.persist_dir,
        require_chroma=True,
        reset_collection=True,
    )
    store.add_documents(chunk_documents)

    agent = KnowledgeBaseAgent(store=store, llm_fn=llm)
    benchmark_queries = load_benchmark_queries(args.benchmark_file)

    results: list[dict] = []
    filtered_examples: list[dict] = []

    for query_spec in benchmark_queries:
        query = query_spec["query"]
        retrieval = store.search(query, top_k=args.top_k)
        retrieval_payload = [
            {
                "id": item["id"],
                "score": item["score"],
                "metadata": item["metadata"],
                "content": item["content"],
            }
            for item in retrieval
        ]
        answer = agent.answer(query, top_k=args.top_k)
        expected_sources = query_spec.get("expected_sources", [])
        has_expected = any(
            item["metadata"].get("source_url") in expected_sources
            for item in retrieval_payload
        )
        top_1 = retrieval_payload[0] if retrieval_payload else {"score": 0.0}

        results.append(
            {
                "id": query_spec["id"],
                "query": query,
                "gold_answer": query_spec.get("gold_answer", ""),
                "expected_sources": expected_sources,
                "retrieval": retrieval_payload,
                "top_1": {
                    "score": top_1.get("score", 0.0),
                    "source_url": top_1.get("metadata", {}).get("source_url", ""),
                    "topic": top_1.get("metadata", {}).get("topic", ""),
                    "site": top_1.get("metadata", {}).get("site", ""),
                    "content": top_1.get("content", ""),
                },
                "has_expected_source_in_top_k": has_expected,
                "agent_answer": answer,
            }
        )

        metadata_filter = RECOMMENDED_FILTERS.get(query_spec["id"])
        if metadata_filter:
            filtered_retrieval = store.search_with_filter(query, top_k=args.top_k, metadata_filter=metadata_filter)
            filtered_examples.append(
                {
                    "id": query_spec["id"],
                    "query": query,
                    "metadata_filter": metadata_filter,
                    "retrieval": [
                        {
                            "id": item["id"],
                            "score": item["score"],
                            "metadata": item["metadata"],
                            "content": item["content"],
                        }
                        for item in filtered_retrieval
                    ],
                    "agent_answer": agent.answer(query, top_k=args.top_k, metadata_filter=metadata_filter),
                }
            )

    payload = {
        "config": {
            "collection_name": args.collection_name,
            "chunk_size": args.chunk_size,
            "top_k": args.top_k,
            "embedding_model": embedding_model,
            "chat_model": chat_model,
            "persist_dir": args.persist_dir,
        },
        "dataset": {
            "inventory": inventory,
            "chunk_count": store.get_collection_size(),
        },
        "results": results,
        "filtered_examples": filtered_examples,
    }

    output_json = Path(args.output_json)
    output_json.parent.mkdir(parents=True, exist_ok=True)
    output_json.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    _write_markdown_summary(Path(args.output_md), payload)

    print(f"Wrote JSON benchmark report to {output_json}")
    print(f"Wrote markdown summary to {args.output_md}")
    print(f"Indexed {payload['dataset']['chunk_count']} chunks into collection {args.collection_name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
