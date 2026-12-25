"""Entry point: uv run python run_pipeline.py config.json"""

import json
import logging
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))
from project import clean, extract, features, load, validate  # noqa: E402

logger = logging.getLogger("pipeline")


def main() -> int:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)-7s %(name)s: %(message)s")
    config = json.loads(Path(sys.argv[1] if len(sys.argv) > 1 else "config.json").read_text())
    raw = extract.read_all(config)
    problems = validate.check(raw)
    if problems:
        for p in problems:
            logger.error(p)
        return 1
    tidy = clean.clean_all(raw)
    table = features.build_feature_table(tidy)
    for name, df in [("clean", tidy), ("features", table)]:
        path = load.save(df, Path(config["output_dir"]) / f"{name}.parquet")
        logger.info("saved %s (%d rows)", path, len(df))
    return 0


if __name__ == "__main__":
    sys.exit(main())
