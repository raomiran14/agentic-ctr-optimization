"""EDA runner: quality checks + CTR summary for a sampled CSV.

Usage: python scripts/run_eda.py data/avazu_sample.csv
"""
import sys

sys.path.insert(0, "src")
from ctr_system.data.pipeline import load_csv, quality_checks, time_split  # noqa: E402


def main(path: str) -> None:
    df = load_csv(path)
    report = quality_checks(df)
    print(f"Rows: {report.rows}  Columns: {report.columns}")
    print(f"Click rate (CTR): {report.click_rate:.4%}")
    print(f"Duplicate rows: {report.duplicate_rows}")
    print("Missing by column:", {k: v for k, v in report.missing_by_column.items() if v})
    if report.problems:
        print("PROBLEMS:", report.problems)
        return
    train, val, test = time_split(df)
    print(f"Time split -> train {len(train)}, validation {len(val)}, test {len(test)}")
    print(f"CTR by split: train {train['click'].mean():.4%}, "
          f"val {val['click'].mean():.4%}, test {test['click'].mean():.4%}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "data/avazu_sample.csv")
