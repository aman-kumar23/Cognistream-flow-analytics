from pathlib import Path
import pandas as pd

RAW_PATH = Path("data/cognistream_flow_events.csv")
CLEAN_PATH = Path("data/cognistream_flow_clean.csv")


def main():
    df = pd.read_csv(RAW_PATH)

    # 1. Remove exact duplicates if any
    before_rows = len(df)
    df = df.drop_duplicates(subset=["event_id"]).copy()

    # 2. Parse timestamp & extract time features for Power BI / EDA
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
    df = df.dropna(subset=["timestamp"])
    df["date"] = df["timestamp"].dt.date
    df["hour"] = df["timestamp"].dt.hour
    df["day_name"] = df["timestamp"].dt.day_name()

    # 3. Ensure consistent data types
    int_cols = ["duration_min", "is_interruption", "in_flow_state", "context_switches", "is_after_hours"]
    for col in int_cols:
        df[col] = df[col].astype(int)
    df["cognitive_load_score"] = df["cognitive_load_score"].astype(float).round(2)

    # 4. Integrity check
    assert (df["is_interruption"] + df["in_flow_state"] <= 1).all(), "Flow/Interruption overlap found!"

    # 5. Save cleaned dataset
    CLEAN_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(CLEAN_PATH, index=False, encoding="utf-8")

    print(f"Rows before: {before_rows} | Rows after cleaning: {len(df)}")
    print(f"Saved clean dataset to: {CLEAN_PATH}")
    print("\nFlow State Breakdown:")
    print(df["flow_state_label"].value_counts().to_string())
    print("\nAvg Cognitive Load by Team:")
    print(df.groupby("team_name")["cognitive_load_score"].mean().round(2).to_string())


if __name__ == "__main__":
    main()