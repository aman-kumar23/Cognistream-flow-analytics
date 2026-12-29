# CogniStream — Power BI Dashboard Notes

## Report Pages Plan
1. Executive Overview: KPI cards (Flow Rate %, Interruption Share %, Avg Cognitive Load, Avg Context Switches) + flow state distribution.
2. Team & Sprint Load: Avg cognitive load by team (Core-Platform, Analytics-UI,Data-Infra) and sprint comparison.
3. Interruption & Tooling: Context switches by source tool (Slack, Jira, IDE,GitHub,CI/CD) with team and sprint slicers.

## Data Check
- Source: data/cognistream_flow_clean.csv
- DAX Reference: PowerBI/dax_measures.md