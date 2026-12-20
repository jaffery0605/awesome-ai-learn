"""Optional supplied deterministic generator for larger local experiments."""
import argparse
import json
from pathlib import Path
import random

CATEGORIES = ("access", "payment", "application", "general")
TEXTS = (
    "Check identity sign-in and device compliance before escalating access requests. ",
    "Verify the claim reference and payment processing status. ",
    "Inspect application status and recent incident diagnostics. ",
    "Use the documented support process and record the ticket identifier. ",
)


def generate(output_dir: Path, records: int, queries: int) -> None:
    if not 1 <= records <= 100_000:
        raise ValueError("records must be in 1..100000")
    if not 1 <= queries <= 2_000:
        raise ValueError("queries must be in 1..2000")

    output_dir.mkdir(parents=True, exist_ok=True)
    documents_path = output_dir / "documents.jsonl"
    queries_path = output_dir / "queries.json"
    if documents_path.exists() or queries_path.exists():
        raise FileExistsError("Choose a new output directory; existing data is not overwritten.")

    rng = random.Random(42)
    with documents_path.open("w", encoding="utf-8") as file:
        for n in range(1, records + 1):
            category_index = (n - 1) % len(CATEGORIES)
            doc_id = f"KB{n:06d}"
            record = {
                "document_id": doc_id,
                "category": CATEGORIES[category_index],
                "content": f"{doc_id}: " + TEXTS[category_index] * 3,
            }
            file.write(json.dumps(record) + "\n")

    lookup_ids = [
        f"KB{records + 1:06d}" if i % 10 == 0 else f"KB{rng.randint(1, records):06d}"
        for i in range(queries)
    ]
    cache_requests = [
        [f"v{1 + i % 2}", f"support question {i % 24}"] for i in range(240)
    ]
    queries_path.write_text(
        json.dumps({"lookup_ids": lookup_ids, "cache_requests": cache_requests}, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Generated {records} records and {queries} lookups in {output_dir}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--records", type=int, default=20000)
    parser.add_argument("--queries", type=int, default=500)
    parser.add_argument("--output-dir", type=Path, default=Path("generated"))
    args = parser.parse_args()
    generate(args.output_dir, args.records, args.queries)


if __name__ == "__main__":
    main()
