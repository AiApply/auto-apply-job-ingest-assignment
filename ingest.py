"""Load the job postings into Meilisearch.

Starting point only — `python ingest.py` has to work, the rest is up to you.
"""

import argparse
import gzip
import json
from collections.abc import Iterator
from pathlib import Path

DATA_DIR: Path = Path(__file__).parent / "data"
JOBS_PATH: Path = DATA_DIR / "jobs.jsonl.gz"
MEILI_URL: str = "http://localhost:7700"
MEILI_KEY: str = "assignment"


def iter_jobs(path: Path = JOBS_PATH) -> Iterator[dict]:
    """Stream postings one at a time. The file is large enough that you may not want it all in memory."""
    with gzip.open(path, "rt", encoding="utf-8") as handle:
        for line in handle:
            if line.strip():
                yield json.loads(line)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--jobs", type=Path, default=JOBS_PATH)
    args = parser.parse_args()

    # What goes into a document and how the index is configured is up to you.
    for job in iter_jobs(args.jobs):
        raise NotImplementedError(f"Ingest not implemented (first posting: {job['id']})")


if __name__ == "__main__":
    main()
