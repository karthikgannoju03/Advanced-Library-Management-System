"""Advanced usage examples for context managers and pipeline."""

from my_advanced_lib.core.context_managers import managed_db_connection, temporary_config
from my_advanced_lib.core.generators import DataPipeline


if __name__ == "__main__":
    cfg = {"mode": "prod", "timeout": 10}
    with temporary_config(cfg, mode="dev", timeout=1):
        print(cfg)

    with managed_db_connection("sqlite://memory") as conn:
        print(conn.connected)

    pipeline = DataPipeline().add_processor(lambda r: {**r, "processed": True})
    print(pipeline)
