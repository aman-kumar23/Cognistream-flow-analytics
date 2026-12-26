# CogniStream — Core DAX Measures

1. Flow Rate %
Flow Rate % =
DIVIDE(
    COUNTROWS(FILTER(cognistream_flow_clean, cognistream_flow_clean[flow_state_label] = "Flow")),
    COUNTROWS(cognistream_flow_clean), 0
)

2. Interruption Share %
Interruption Share % =
DIVIDE(
    COUNTROWS(FILTER(cognistream_flow_clean, cognistream_flow_clean[flow_state_label] = "Interrupted")),
    COUNTROWS(cognistream_flow_clean),0
)

3. Avg Cognitive Load
Avg Cognitive Load =
AVERAGE(cognistream_flow_clean[cognitive_load_score])

4. Avg Context Switches
Avg Context Switches =
AVERAGE(cognistream_flow_clean[context_switches])



