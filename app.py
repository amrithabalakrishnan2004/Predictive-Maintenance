import streamlit as st
import pandas as pd


# Page configuration
st.set_page_config(
    page_title="Predictive Maintenance",
    page_icon="🏭",
    layout="wide"
)


# Load project data
try:
    df = pd.read_csv("predictive_maintenance_results.csv")
    healthy_ranges = pd.read_csv("healthy_ranges.csv")

except FileNotFoundError as e:
    st.error(
        f"Required project file not found: {e.filename}. "
        "Make sure the CSV files are in the same folder as app.py."
    )
    st.stop()


# Sensor definitions
SENSOR_COLUMNS = [
    "Torque [Nm]",
    "Rotational speed [rpm]",
    "Tool wear [min]",
    "Air temperature [K]",
    "Process temperature [K]"
]


# Title
st.title("Predictive Maintenance")

st.subheader(
    "AI-Powered Predictive Maintenance Decision Support System"
)

st.divider()


# Maintenance overview
st.header("Maintenance Overview")

priority_counts = {
    "P1 - Immediate": (df["Priority"] == "P1 - Immediate").sum(),
    "P2 - Urgent": (df["Priority"] == "P2 - Urgent").sum(),
    "P3 - Scheduled": (df["Priority"] == "P3 - Scheduled").sum(),
    "P4 - Monitor": (df["Priority"] == "P4 - Monitor").sum()
}

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Immediate",
    priority_counts["P1 - Immediate"]
)

col2.metric(
    "Urgent",
    priority_counts["P2 - Urgent"]
)

col3.metric(
    "Scheduled",
    priority_counts["P3 - Scheduled"]
)

col4.metric(
    "Monitor",
    priority_counts["P4 - Monitor"]
)


# Machines requiring attention
st.divider()

st.header("Machines Requiring Attention")

priority_df = df[
    df["Priority"].isin(
        ["P1 - Immediate", "P2 - Urgent"]
    )
]

st.dataframe(
    priority_df,
    use_container_width=True,
    hide_index=True
)


# Top maintenance priorities
st.divider()

st.header("Top Maintenance Priorities")

priority_rank = {
    "P1 - Immediate": 1,
    "P2 - Urgent": 2,
    "P3 - Scheduled": 3,
    "P4 - Monitor": 4
}

ranking_df = df.copy()

ranking_df["Priority Rank"] = (
    ranking_df["Priority"].map(priority_rank)
)

top_priority = (
    ranking_df
    .sort_values(
        ["Priority Rank", "Health Score"],
        ascending=[True, True]
    )
    .head(10)
)

st.dataframe(
    top_priority[
        [
            "Machine",
            "Failure Probability (%)",
            "Sensor Health",
            "Health Score",
            "Status",
            "Priority",
            "Abnormal Sensors",
            "Recommendation"
        ]
    ],
    use_container_width=True,
    hide_index=True
)


# Machine health overview
st.divider()

st.header("Machine Health Overview")

health_chart = (
    df[["Machine", "Health Score"]]
    .sort_values("Health Score")
    .head(20)
)

st.bar_chart(
    health_chart.set_index("Machine")
)


# Machine inspector
st.divider()

st.header("Machine Inspector")

machine_id = st.selectbox(
    "Select a machine to investigate",
    df["Machine"].tolist()
)

machine = (
    df[df["Machine"] == machine_id]
    .iloc[0]
)


# Machine summary
col1, col2, col3 = st.columns(3)

col1.metric(
    "Failure Risk",
    f"{machine['Failure Probability (%)']:.2f}%"
)

col2.metric(
    "Sensor Health",
    f"{machine['Sensor Health']:.2f}/100"
)

col3.metric(
    "Machine Health",
    f"{machine['Health Score']:.2f}/100"
)


# Status and priority
col1, col2 = st.columns(2)

with col1:
    st.write("Status")
    st.write(machine["Status"])

with col2:
    st.write("Priority")
    st.write(machine["Priority"])


# Abnormal sensors
st.write("Abnormal Sensors")

abnormal_sensors = str(
    machine["Abnormal Sensors"]
).strip()

if (
    abnormal_sensors
    and abnormal_sensors.lower() not in ["none", "nan"]
):
    st.warning(abnormal_sensors)
else:
    st.success(
        "No significant sensor abnormalities detected."
    )


# Sensor analysis
st.write("Sensor Analysis")

sensor_display = []

for sensor in SENSOR_COLUMNS:

    current_value = machine[sensor]

    healthy_row = healthy_ranges[
        healthy_ranges["Sensor"] == sensor
    ]

    if healthy_row.empty:
        continue

    healthy_min = healthy_row.iloc[0]["Healthy Min"]
    healthy_max = healthy_row.iloc[0]["Healthy Max"]

    if current_value < healthy_min:
        status = "Low"

    elif current_value > healthy_max:
        status = "High"

    else:
        status = "Normal"

    sensor_display.append(
        {
            "Sensor": sensor,
            "Current Value": round(
                current_value, 2
            ),
            "Healthy Min": round(
                healthy_min, 2
            ),
            "Healthy Max": round(
                healthy_max, 2
            ),
            "Status": status
        }
    )

sensor_display = pd.DataFrame(
    sensor_display
)

st.dataframe(
    sensor_display,
    use_container_width=True,
    hide_index=True
)


# Maintenance recommendation
st.write("Recommended Action")

st.info(
    machine["Recommendation"]
)


# Footer
st.divider()

st.caption(
    "MaintAI combines machine-learning failure prediction, "
    "sensor abnormality analysis, machine health scoring, "
    "maintenance priority classification, and "
    "maintenance recommendations."
)