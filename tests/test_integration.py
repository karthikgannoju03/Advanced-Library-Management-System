from __future__ import annotations

from my_advanced_lib.core.decorators import Cache, retry
from my_advanced_lib.core.generators import DataPipeline


def test_pipeline_with_decorated_processor(sample_csv) -> None:
    cache = Cache(ttl=60)

    @retry(max_attempts=2, delay=0)
    @cache
    def enrich(row_id: str) -> str:
        return f"user-{row_id}"

    pipeline = DataPipeline().add_processor(lambda row: {**row, "slug": enrich(row["id"])})
    rows = list(pipeline.process_large_file(sample_csv))
    assert rows[0]["slug"] == "user-1"
    assert rows[1]["slug"] == "user-2"
