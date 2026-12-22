from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

CLEAN_PATH = Path("data/cognistream_flow_clean.csv")
CHARTS_DIR = Path("outputs/charts")


def main():
    df = pd.read_csv(CLEAN_PATH)
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Avg Context Switches by Tool
    tool_switches = df.groupby("source_tool")["context_switches"].mean().sort_values(ascending=True)
    plt.figure(figsize=(7, 4))
    tool_switches.plot(kind="barh", color="#2b6cb0")
    plt.title("Avg Context Switches by Tool")
    plt.xlabel("Avg Context Switches")
    plt.ylabel("Source Tool")
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "context_switches_by_tool.png", dpi=150)
    plt.close()

    # 2. Flow State Distribution
    state_counts = df["flow_state_label"].value_counts()
    plt.figure(figsize=(6, 4))
    state_counts.plot(kind="bar", color=["#3182ce", "#38a169", "#e53e3e"])
    plt.title("Developer Flow State Breakdown")
    plt.xlabel("Flow State")
    plt.ylabel("Event Count")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "flow_state_breakdown.png", dpi=150)
    plt.close()

    # 3. Avg Cognitive Load by Team
    team_load = df.groupby("team_name")["cognitive_load_score"].mean().sort_values(ascending=False)
    plt.figure(figsize=(6, 4))
    team_load.plot(kind="bar", color="#805ad5")
    plt.title("Avg Cognitive Load by Team")
    plt.xlabel("Team")
    plt.ylabel("Avg Load Score (1-10)")
    plt.ylim(0, 10)
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "cognitive_load_by_team.png", dpi=150)
    plt.close()

    print(f"Saved 3 charts to {CHARTS_DIR}")


if __name__ == "__main__":
    main()