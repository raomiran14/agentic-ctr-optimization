"""Data loading, quality checks and time-based splitting.

Industry rules enforced here:
- Uploaded data is untrusted: validate schema, cap size, never execute content.
- Time-based split for ad data (train < validation < test); random splits leak.
- Encoders are fit inside folds only (see ml module); never on full data.
"""
from dataclasses import dataclass, field

import pandas as pd

REQUIRED_COLUMNS = {"hour", "click"}
MAX_ROWS = 2_000_000
MAX_COLUMNS = 100


@dataclass
class QualityReport:
    rows: int
    columns: int
    missing_by_column: dict = field(default_factory=dict)
    duplicate_rows: int = 0
    click_rate: float = 0.0
    problems: list = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.problems


def load_csv(path: str) -> pd.DataFrame:
    df = pd.read_csv(path, nrows=MAX_ROWS + 1)
    if len(df) > MAX_ROWS:
        raise ValueError(f"Dataset exceeds {MAX_ROWS} rows; sample it first.")
    if df.shape[1] > MAX_COLUMNS:
        raise ValueError(f"Dataset exceeds {MAX_COLUMNS} columns.")
    return df


def quality_checks(df: pd.DataFrame) -> QualityReport:
    problems = []
    missing_cols = REQUIRED_COLUMNS - set(df.columns)
    if missing_cols:
        problems.append(f"Missing required columns: {sorted(missing_cols)}")
    report = QualityReport(
        rows=len(df),
        columns=df.shape[1],
        missing_by_column={c: int(df[c].isna().sum()) for c in df.columns},
        duplicate_rows=int(df.duplicated().sum()),
        click_rate=float(df["click"].mean()) if "click" in df.columns else 0.0,
        problems=problems,
    )
    if "click" in df.columns and not set(df["click"].dropna().unique()) <= {0, 1}:
        report.problems.append("click column must contain only 0/1 labels.")
    return report


def time_split(df: pd.DataFrame, time_col: str = "hour",
               train_frac: float = 0.7, val_frac: float = 0.15):
    """Chronological train/validation/test split. No shuffling, ever."""
    ordered = df.sort_values(time_col).reset_index(drop=True)
    n = len(ordered)
    train_end = int(n * train_frac)
    val_end = int(n * (train_frac + val_frac))
    return ordered.iloc[:train_end], ordered.iloc[train_end:val_end], ordered.iloc[val_end:]
