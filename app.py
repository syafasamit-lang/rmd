import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ---------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------
st.set_page_config(
    page_title="Standard Deviation Calculator",
    layout="wide"
)

# ---------------------------------------------------
# TITLE
# ---------------------------------------------------
st.title("📊 Standard Deviation Analysis Tool")
st.write(
    "This tool calculates the standard deviation ranges based on the "
    "average monthly increment and standard deviation value entered by the user."
)

# ---------------------------------------------------
# USER INPUT SECTION
# ---------------------------------------------------
st.subheader("1. Input Calculated Values")

col1, col2, col3 = st.columns(3)

with col1:
    mean_increment = st.number_input(
        "Average Monthly Increment (%)",
        min_value=-100.0,
        value=1.00,
        step=0.01
    )

with col2:
    std_dev = st.number_input(
        "Standard Deviation (%)",
        min_value=0.00,
        value=1.56,
        step=0.01
    )

with col3:
    months_data = st.number_input(
        "Historical Data Period (Months)",
        min_value=1,
        value=24,
        step=1
    )

# ---------------------------------------------------
# CALCULATIONS
# ---------------------------------------------------
minus_1sd = mean_increment - std_dev
plus_1sd = mean_increment + std_dev

minus_2sd = mean_increment - (2 * std_dev)
plus_2sd = mean_increment + (2 * std_dev)

minus_3sd = mean_increment - (3 * std_dev)
plus_3sd = mean_increment + (3 * std_dev)

# ---------------------------------------------------
# SUMMARY METRICS
# ---------------------------------------------------
st.subheader("2. Key Statistical Summary")

metric1, metric2, metric3 = st.columns(3)

metric1.metric("Average Monthly Increment", f"{mean_increment:.2f}%")
metric2.metric("Standard Deviation", f"{std_dev:.2f}%")
metric3.metric("Historical Data", f"{months_data} Months")

# ---------------------------------------------------
# STANDARD DEVIATION TABLE
# ---------------------------------------------------
st.subheader("3. Standard Deviation Range Table")

sd_table = pd.DataFrame({
    "Range": [
        "Mean",
        "-1 Standard Deviation",
        "+1 Standard Deviation",
        "-2 Standard Deviations",
        "+2 Standard Deviations",
        "-3 Standard Deviations",
        "+3 Standard Deviations"
    ],
    "Formula": [
        "Mean",
        "Mean - 1(SD)",
        "Mean + 1(SD)",
        "Mean - 2(SD)",
        "Mean + 2(SD)",
        "Mean - 3(SD)",
        "Mean + 3(SD)"
    ],
    "Calculated Value (%)": [
        mean_increment,
        minus_1sd,
        plus_1sd,
        minus_2sd,
        plus_2sd,
        minus_3sd,
        plus_3sd
    ]
})

sd_table["Calculated Value (%)"] = sd_table["Calculated Value (%)"].map(
    lambda x: f"{x:.2f}%"
)

st.dataframe(sd_table, use_container_width=True)

# ---------------------------------------------------
# STANDARD DEVIATION GRAPH
# ---------------------------------------------------
st.subheader("4. Standard Deviation Distribution Graph")

# Avoid division by zero
if std_dev > 0:
    x = np.linspace(
        mean_increment - 4 * std_dev,
        mean_increment + 4 * std_dev,
        500
    )

    y = (1 / (std_dev * np.sqrt(2 * np.pi))) * np.exp(
        -0.5 * ((x - mean_increment) / std_dev) ** 2
    )

    fig, ax = plt.subplots(figsize=(12, 6))

    # Fixed axis limits for comparison and movement study
    ax.set_xlim(-10, 10)
    ax.set_ylim(0, 0.6)

    ax.plot(x, y, linewidth=2, label="Distribution Curve")

    # Shade ±1 SD
    ax.fill_between(
        x, y,
        where=(x >= minus_1sd) & (x <= plus_1sd),
        alpha=0.35,
        label="±1 Standard Deviation"
    )

    # Shade ±2 SD
    ax.fill_between(
        x, y,
        where=((x >= minus_2sd) & (x < minus_1sd)) |
              ((x > plus_1sd) & (x <= plus_2sd)),
        alpha=0.20,
        label="±2 Standard Deviations"
    )

    # Mean and SD lines
    ax.axvline(mean_increment, linestyle="--", linewidth=2,
               label=f"Mean = {mean_increment:.2f}%")

    ax.axvline(minus_1sd, linestyle="--", linewidth=1.5,
               label=f"-1 SD = {minus_1sd:.2f}%")
    ax.axvline(plus_1sd, linestyle="--", linewidth=1.5,
               label=f"+1 SD = {plus_1sd:.2f}%")

    ax.axvline(minus_2sd, linestyle=":", linewidth=1.5,
               label=f"-2 SD = {minus_2sd:.2f}%")
    ax.axvline(plus_2sd, linestyle=":", linewidth=1.5,
               label=f"+2 SD = {plus_2sd:.2f}%")

    ax.set_title(
        f"Standard Deviation Distribution of Monthly Progress Increment\n"
        f"Based on {months_data} Months Historical Data"
    )
    ax.set_xlabel("Monthly Progress Increment (%)")
    ax.set_ylabel("Probability Density")
    ax.grid(alpha=0.3)
    ax.legend(fontsize=9)

    st.pyplot(fig)

else:
    st.warning("Standard deviation must be greater than 0 to generate the distribution graph.")

# ---------------------------------------------------
# AUTO-GENERATED INTERPRETATION
# ---------------------------------------------------
st.subheader("5. Suggested Interpretation")

interpretation = f"""
Based on the {months_data}-month historical data, the average monthly increment is 
**{mean_increment:.2f}%**, with a standard deviation of **{std_dev:.2f}%**. 

The ±1 standard deviation range falls between **{minus_1sd:.2f}%** and 
**{plus_1sd:.2f}%**, indicating the typical variation of monthly progress around the average. 
A wider standard deviation reflects greater fluctuation in monthly progress performance, 
which should be considered when forecasting project completion and conducting 
quantitative risk assessment.
"""

st.info(interpretation)