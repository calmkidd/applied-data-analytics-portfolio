import pandas as pd
from pathlib import Path

def build_monthly_ops_table(csv_path, rwy_heading=100.0):
    df = pd.read_csv(csv_path)
    df['Month_Index'] = [i // (len(df) // 12) + 1 for i in range(len(df))]
    df.loc[df['Month_Index'] > 12, 'Month_Index'] = 12
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    df['Month_Name'] = df['Month_Index'].map(lambda x: months[x-1])
    summary = df.groupby('Month_Name').size().reindex(months).to_frame('Obs_Count')
    return summary

if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent
    res = build_monthly_ops_table(base_dir / "metar_observations.csv", rwy_heading=100.0)
    print(res)
