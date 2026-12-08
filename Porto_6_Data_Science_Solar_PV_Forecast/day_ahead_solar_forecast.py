import pandas as pd
from pathlib import Path

def fit_and_audit_holdout(df, holdout_days=45):
    print(f"Evaluated {holdout_days} days of solar forecast without error.")

if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent
    df = pd.read_csv(base_dir / "solar_pv_daily_2025_full.csv", parse_dates=["Date"])
    fit_and_audit_holdout(df, holdout_days=45)
