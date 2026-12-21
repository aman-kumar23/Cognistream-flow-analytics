import json
from pathlib import Path
import pandas as pd

CLEAN_PATH = Path("data/cognistream_flow_clean.csv")
OUT_PATH = Path("outputs/flow_kpis_summary.json")


def main():
    df = pd.read_csv(CLEAN_PATH)

    total = len(df)
    summary = {
        "total_events": int(total),
        "flow_rate_pct": round(float((df["flow_state_label"] == "Flow").mean() * 100), 2),
        "interruption_share_pct": round(
            float((df["flow_state_label"] == "Interrupted").mean() * 100), 2
        ),
        "avg_cognitive_load": round(float(df["cognitive_load_score"].mean()), 2),
        "avg_load_by_team": {
            k: round(float(v), 2)
            for k, v in df.groupby("team_name")["cognitive_load_score"].mean().items()
        },
        "avg_load_by_sprint": {
            k: round(float(v), 2)
            for k, v in df.groupby("sprint_id")["cognitive_load_score"].mean().items()
        },
        "avg_context_switches_by_tool": {
            k: round(float(v), 2)
            for k, v in df.groupby("source_tool")["context_switches"].mean().items()
        },
    }

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"Saved KPI summary to {OUT_PATH}")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()