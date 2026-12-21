
import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from sklearn.ensemble import IsolationForest
from pathlib import Path


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="SolarWatch | Space Weather Research",
    page_icon="☀️",
    layout="wide"
)

# ==================================================
# SOLARWATCH GLOBAL PLOTLY THEME
# ==================================================

def apply_solarwatch_theme(fig, height=None):

    # Overall chart appearance
    fig.update_layout(

        template="plotly_dark",

        paper_bgcolor="#071426",
        plot_bgcolor="#0B1C33",

        font=dict(
            family="Arial, sans-serif",
            size=13,
            color="#E8EDF5"
        ),

        title=dict(
            font=dict(
                family="Arial, sans-serif",
                size=21,
                color="#F5C451"
            ),
            x=0.02,
            xanchor="left"
        ),

        legend=dict(
            font=dict(
                color="#E8EDF5",
                size=12
            ),
            bgcolor="rgba(11,28,51,0.85)",
            bordercolor="#456080",
            borderwidth=1
        ),

        hoverlabel=dict(
            bgcolor="#132A46",
            font=dict(
                color="#FFFFFF",
                size=13
            ),
            bordercolor="#F5C451"
        ),

        margin=dict(
            l=75,
            r=35,
            t=75,
            b=65
        ),

        autosize=True
    )

    # X-axis formatting
    fig.update_xaxes(

        color="#DCE6F2",

        tickfont=dict(
            color="#DCE6F2",
            size=12
        ),

        title_font=dict(
            color="#F5C451",
            size=14
        ),

        gridcolor="#263D5C",
        linecolor="#7890AA",
        zerolinecolor="#456080",

        showline=True,
        showgrid=True
    )

    # Y-axis formatting
    fig.update_yaxes(

        color="#DCE6F2",

        tickfont=dict(
            color="#DCE6F2",
            size=12
        ),

        title_font=dict(
            color="#F5C451",
            size=14
        ),

        gridcolor="#263D5C",
        linecolor="#7890AA",
        zerolinecolor="#456080",

        showline=True,
        showgrid=True
    )

    if height is not None:
        fig.update_layout(height=height)

    return fig

# ==================================================
# SOLARWATCH PREMIUM VISUAL THEME
# ==================================================

st.markdown("""
<style>

/* =====================================
   SOLARWATCH — GLOBAL DARK THEME
===================================== */

/* Main application */

.stApp,
section[data-testid="stMain"] {
    background-color: #071426 !important;
    color: #E8EDF5 !important;
}

/* Sidebar */

section[data-testid="stSidebar"] {
    background-color: #0B1C33 !important;
    border-right: 1px solid #263D5C;
}

section[data-testid="stSidebar"] * {
    color: #E2E8F0;
}

/* Headings */

h1, h2, h3 {
    color: #F5C451 !important;
    font-weight: 700 !important;
}

h4, h5, h6 {
    color: #E8EDF5 !important;
}

/* General text */

p, label, li, span {
    color: #E2E8F0;
}

/* Metric cards */

div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #132A46, #0B1C33);
    border: 1px solid #365171;
    padding: 20px;
    border-radius: 14px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.25);
}

div[data-testid="stMetricLabel"] {
    color: #C5D2E3 !important;
}

div[data-testid="stMetricValue"] {
    color: #F5C451 !important;
    font-weight: 700 !important;
}

/* Information, warning, success and error boxes */

div[data-testid="stAlert"] {
    background-color: #132A46 !important;
    border: 1px solid #365171 !important;
    border-radius: 10px !important;
    color: #E8EDF5 !important;
}

div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span,
div[data-testid="stAlert"] li {
    color: #E8EDF5 !important;
}

/* Tables */

div[data-testid="stTable"] {
    background-color: #0B1C33 !important;
    border: 1px solid #365171 !important;
    border-radius: 10px !important;
    overflow: hidden;
}

div[data-testid="stTable"] table {
    background-color: #0B1C33 !important;
    color: #E8EDF5 !important;
}

div[data-testid="stTable"] th {
    background-color: #132A46 !important;
    color: #F5C451 !important;
    border-color: #365171 !important;
}

div[data-testid="stTable"] td {
    background-color: #0B1C33 !important;
    color: #E8EDF5 !important;
    border-color: #263D5C !important;
}

/* Interactive dataframes */

div[data-testid="stDataFrame"] {
    background-color: #0B1C33 !important;
    border: 1px solid #365171 !important;
    border-radius: 10px !important;
    overflow: hidden;
}

/* Buttons */

.stButton > button,
.stDownloadButton > button {
    background-color: #D99B24 !important;
    color: #071426 !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 700 !important;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background-color: #F5C451 !important;
    color: #071426 !important;
}

/* Text inputs and text areas */

.stTextInput input,
.stTextArea textarea,
.stNumberInput input {
    background-color: #132A46 !important;
    color: #F3F5FA !important;
    border: 1px solid #365171 !important;
    border-radius: 8px !important;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #A9B8CB !important;
}

/* Dropdowns and multiselects */

div[data-baseweb="select"] > div {
    background-color: #132A46 !important;
    border-color: #365171 !important;
    color: #F3F5FA !important;
}

div[data-baseweb="select"] span {
    color: #F3F5FA !important;
}

/* Dropdown menu */

ul[data-testid="stSelectboxVirtualDropdown"] {
    background-color: #132A46 !important;
}

/* Checkboxes and radio buttons */

div[data-testid="stCheckbox"],
div[data-testid="stRadio"] {
    color: #E8EDF5 !important;
}

/* Date inputs */

div[data-testid="stDateInput"] input {
    background-color: #132A46 !important;
    color: #F3F5FA !important;
    border-color: #365171 !important;
}

/* Dividers */

hr {
    border-color: #365171 !important;
}

/* Sidebar headings */

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2 {
    color: #F5C451 !important;
}

/* Footer */

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

# ==================================================
# FEATURE DEFINITIONS
# ==================================================

features = [
    "Vsw_km_s",
    "Np_cm3",
    "Tp_K",
    "B_nT",
    "Bz_GSM_nT"
]

parameter_labels = {
    "Vsw_km_s": "Solar Wind Velocity (km/s)",
    "Np_cm3": "Proton Number Density (particles/cm³)",
    "Tp_K": "Proton Temperature (K)",
    "B_nT": "Magnetic Field Strength (nT)",
    "Bz_GSM_nT": "GSM Bz (nT)"
}

method_columns = {
    "Z-score": "Z_Anomaly",
    "Robust MAD": "MAD_Anomaly",
    "Isolation Forest": "IF_Anomaly"
}


# ==================================================
# LOAD DATA
# ==================================================

@st.cache_data
def load_data():

    data_path = Path(__file__).parent / "solar_wind_cleaned.csv"

    data = pd.read_csv(data_path)

    data["Timestamp"] = pd.to_datetime(
        data["Timestamp"],
        errors="coerce"
    )

    data = data.dropna(
        subset=["Timestamp"]
    )

    return data.sort_values(
        "Timestamp"
    ).reset_index(drop=True)


df = load_data()


# ==================================================
# ANOMALY DETECTION ENGINE
# ==================================================

@st.cache_data
def run_detection(data):

    results = data.dropna(
        subset=features
    ).copy()

    results = results.sort_values(
        "Timestamp"
    ).reset_index(drop=True)

    # ------------------------------
    # Z-SCORE
    # ------------------------------

    for feature in features:

        mean_value = results[feature].mean()
        std_value = results[feature].std()

        z = (
            results[feature] - mean_value
        ) / std_value

        results[f"Z_{feature}"] = z

        results[f"ZFlag_{feature}"] = (
            z.abs() > 3.0
        )

    results["Z_Anomaly"] = results[
        [f"ZFlag_{f}" for f in features]
    ].any(axis=1)

    # ------------------------------
    # ROBUST MAD
    # ------------------------------

    for feature in features:

        median_value = results[feature].median()

        mad_value = (
            results[feature] - median_value
        ).abs().median()

        if mad_value == 0:

            robust_z = pd.Series(
                0.0,
                index=results.index
            )

        else:

            robust_z = (
                0.6745
                * (results[feature] - median_value)
                / mad_value
            )

        results[f"MAD_{feature}"] = robust_z

        results[f"MADFlag_{feature}"] = (
            robust_z.abs() > 3.5
        )

    results["MAD_Anomaly"] = results[
        [f"MADFlag_{f}" for f in features]
    ].any(axis=1)

    # ------------------------------
    # ISOLATION FOREST
    # ------------------------------

    model = IsolationForest(
        n_estimators=200,
        contamination=0.02,
        random_state=42
    )

    labels = model.fit_predict(
        results[features]
    )

    results["IF_Label"] = labels

    results["IF_Anomaly"] = (
        labels == -1
    )

    results["IF_Score"] = (
        model.decision_function(
            results[features]
        )
    )

    return results


results = run_detection(df)


# ==================================================
# INTERVAL EXTRACTION
# ==================================================

def extract_intervals(data, anomaly_column):

    anomalous = data.loc[
        data[anomaly_column]
    ].sort_values("Timestamp").copy()

    if anomalous.empty:
        return pd.DataFrame()

    gap = anomalous["Timestamp"].diff()

    anomalous["Interval_ID"] = (
        gap.isna()
        | (gap != pd.Timedelta(hours=1))
    ).cumsum()

    intervals = []

    for interval_id, group in anomalous.groupby(
        "Interval_ID"
    ):

        start = group["Timestamp"].min()
        end = group["Timestamp"].max()

        intervals.append({
            "Start": start,
            "End": end,
            "Observations": len(group),
            "Duration (hours)": (
                end - start
            ).total_seconds() / 3600
        })

    return pd.DataFrame(intervals)


# ==================================================
# SIDEBAR NAVIGATION
# ==================================================

st.sidebar.title("☀️ SolarWatch")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Solar Wind Explorer",
        "Anomaly Detection",
        "Event Catalogue",
        "Geomagnetic Analysis",
        "Method Comparison",
        "Data Quality"
    ]
)


# ==================================================
# GLOBAL FILTERS
# ==================================================

st.sidebar.divider()

st.sidebar.subheader("Analysis Filters")

parameter = st.sidebar.selectbox(
    "Select Solar Wind Parameter",
    features,
    format_func=lambda x: parameter_labels[x]
)

method = st.sidebar.selectbox(
    "Select Detection Method",
    list(method_columns.keys())
)

start_date = st.sidebar.date_input(
    "Start Date",
    value=df["Timestamp"].min().date(),
    min_value=df["Timestamp"].min().date(),
    max_value=df["Timestamp"].max().date()
)

end_date = st.sidebar.date_input(
    "End Date",
    value=df["Timestamp"].max().date(),
    min_value=df["Timestamp"].min().date(),
    max_value=df["Timestamp"].max().date()
)

if start_date > end_date:

    st.error("Start date must be before end date.")
    st.stop()


# Filter original and complete datasets

filtered_df = df.loc[
    (df["Timestamp"].dt.date >= start_date)
    & (df["Timestamp"].dt.date <= end_date)
].copy()

filtered_results = results.loc[
    (results["Timestamp"].dt.date >= start_date)
    & (results["Timestamp"].dt.date <= end_date)
].copy()


# ==================================================
# PREMIUM SOLARWATCH DASHBOARD
# ==================================================

if page == "Dashboard":

    # ----------------------------------------------
    # HERO SECTION
    # ----------------------------------------------


    st.html("""
    <div style="
        background: linear-gradient(120deg, #102541, #071426);
        padding: 30px;
        border-radius: 18px;
        border: 1px solid #365171;
        margin-bottom: 25px;
    ">
    
        <h1 style="
            font-size: 48px;
            color: #F5C451;
            margin-bottom: 5px;
        ">
            ☀️ SolarWatch
        </h1>
    
        <h3 style="
            color: #E6B94E;
            font-size: 19px;
            font-weight: 400;
        ">
            Solar Wind Anomaly Detection and
            Physical Event Investigation
        </h3>
    
        <p style="
            color: #D5E0EE;
            font-size: 16px;
            line-height: 1.7;
            margin-top: 20px;
        ">
            An interactive scientific research platform
            for exploring solar-wind observations,
            identifying unusual variations using
            statistical and machine-learning techniques,
            and investigating their relationship with
            geomagnetic activity.
        </p>
    
    </div>
    """)



    # ----------------------------------------------
    # KEY RESEARCH METRICS
    # ----------------------------------------------

    st.subheader("Research at a Glance")

    total_observations = len(df)

    complete_observations = len(results)

    incomplete_observations = (
        total_observations - complete_observations
    )

    completeness = (
        complete_observations / total_observations * 100
        if total_observations > 0 else 0
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Observations",
        f"{total_observations:,}"
    )

    c2.metric(
        "Complete Observations",
        f"{complete_observations:,}"
    )

    c3.metric(
        "Incomplete Observations",
        f"{incomplete_observations:,}"
    )

    c4.metric(
        "Data Completeness",
        f"{completeness:.2f}%"
    )

    st.divider()


    # ----------------------------------------------
    # SOLAR WIND VELOCITY OVERVIEW
    # ----------------------------------------------

    st.subheader(
        "Solar Wind Velocity — 2020 to 2021"
    )

    velocity_data = df.dropna(
        subset=["Timestamp", "Vsw_km_s"]
    ).sort_values("Timestamp")

    fig_velocity = go.Figure()

    fig_velocity.add_trace(
        go.Scatter(
            x=velocity_data["Timestamp"],
            y=velocity_data["Vsw_km_s"],
            mode="lines",
            name="Solar Wind Velocity",
            line=dict(
                color="#F5B82E",
                width=1.5
            ),
            fill="tozeroy",
            fillcolor="rgba(245,184,46,0.10)"
        )
    )

    fig_velocity.update_layout(
        template="plotly_dark",
        title="Hourly Solar Wind Velocity",
        xaxis_title="Time (UTC)",
        yaxis_title="Velocity (km/s)",
        height=430,
        paper_bgcolor="#071426",
        plot_bgcolor="#0B1C33",
        font=dict(
            color="#E8EDF5"
        ),
        hovermode="x unified",
        margin=dict(
            l=30,
            r=30,
            t=60,
            b=30
        )
    )
    apply_solarwatch_theme(fig_velocity)

    st.plotly_chart(
        fig_velocity,
        use_container_width=True
    )

    st.divider()


    # ----------------------------------------------
    # ANOMALY DETECTION SUMMARY
    # ----------------------------------------------

    st.subheader(
        "Comparative Anomaly Detection Results"
    )

    summary = []

    for name, column in method_columns.items():

        count = int(results[column].sum())

        percentage = (
            count / len(results) * 100
            if len(results) > 0 else 0
        )

        intervals = extract_intervals(
            results,
            column
        )

        summary.append({

            "Detection Method": name,

            "Anomalous Observations": count,

            "Anomaly Percentage": round(
                percentage, 3
            ),

            "Continuous Intervals": len(intervals)

        })

    summary_df = pd.DataFrame(summary)

    st.dataframe(
        summary_df,
        use_container_width=True,
        hide_index=True
    )

    st.divider()


    # ----------------------------------------------
    # RESEARCH MODULES
    # ----------------------------------------------

    st.subheader("Explore the Research")

    research_modules = [

        (
            "Solar Wind Explorer",
            "Explore variations in solar-wind parameters."
        ),

        (
            "Anomaly Detection",
            "Identify unusual observations and intervals."
        ),

        (
            "Event Catalogue",
            "Investigate possible physical origins."
        ),

        (
            "Geomagnetic Analysis",
            "Study solar-wind and geomagnetic coupling."
        ),

        (
            "Method Comparison",
            "Compare statistical and ML approaches."
        ),

        (
            "Data Quality",
            "Assess missing observations and completeness."
        )

    ]

    module_columns = st.columns(3)

    for i, (title, description) in enumerate(
        research_modules
    ):

        with module_columns[i % 3]:

                        
            st.html(f"""
            <div style="
                background: linear-gradient(145deg, #132A46, #0B1C33);
                padding: 20px;
                border-radius: 12px;
                border: 1px solid #365171;
                min-height: 125px;
                margin-bottom: 12px;
            ">
            
                <h4 style="
                    color: #F5C451;
                    margin-bottom: 10px;
                ">
                    {title}
                </h4>
            
                <p style="
                    color: #D5E0EE;
                    font-size: 14px;
                ">
                    {description}
                </p>
            
            </div>
            """)



    # ----------------------------------------------
    # SCIENTIFIC NOTE
    # ----------------------------------------------

    st.info(
        "SolarWatch is a retrospective research and "
        "visualisation application. Detected anomalies "
        "require physical investigation and external "
        "validation before assigning an event classification."
    )


# ==================================================
# SOLAR WIND EXPLORER
# ==================================================

elif page == "Solar Wind Explorer":

    st.header("Solar Wind Explorer")

    st.markdown(
        """
        Explore the temporal behaviour of solar-wind
        parameters and investigate variations in the
        interplanetary plasma and magnetic field.
        """
    )

    # ----------------------------------------------
    # SELECTED PARAMETER INFORMATION
    # ----------------------------------------------

    st.subheader(
        f"Parameter: {parameter_labels[parameter]}"
    )

    chart_data = filtered_df.dropna(
        subset=["Timestamp", parameter]
    ).sort_values("Timestamp")

    if chart_data.empty:

        st.warning(
            "No valid observations are available "
            "for the selected parameter and period."
        )

    else:

        # ------------------------------------------
        # SUMMARY STATISTICS
        # ------------------------------------------

        values = chart_data[parameter]

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Observations",
            f"{len(values):,}"
        )

        c2.metric(
            "Mean",
            f"{values.mean():,.2f}"
        )

        c3.metric(
            "Minimum",
            f"{values.min():,.2f}"
        )

        c4.metric(
            "Maximum",
            f"{values.max():,.2f}"
        )

        st.divider()

        # ------------------------------------------
        # TIME SERIES CHART
        # ------------------------------------------

        st.subheader("Temporal Variation")

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=chart_data["Timestamp"],
                y=chart_data[parameter],

                mode="lines",

                name="Solar Wind Observations",

                line=dict(
                    color="#F5C451",
                    width=1.8
                ),

                hovertemplate=(
                    "Time: %{x|%d %b %Y %H:%M} UTC"
                    "<br>Value: %{y:,.2f}"
                    "<extra></extra>"
                )
            )
        )

        fig.update_layout(

            title=dict(
                text=parameter_labels[parameter],
                x=0.02
            ),

            xaxis_title="Time (UTC)",

            yaxis_title=parameter_labels[parameter],

            height=550,

            hovermode="x unified"

        )

        # Apply the global SolarWatch theme
        apply_solarwatch_theme(fig)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # ------------------------------------------
        # SCIENTIFIC INTERPRETATION
        # ------------------------------------------

        st.info(
            "Interpret unusual peaks and sudden changes "
            "in the context of other solar-wind parameters. "
            "An extreme value in one parameter alone does "
            "not establish the physical origin of an event."
        )


# ==================================================
# PREMIUM ANOMALY DETECTION EXPLORER
# ==================================================

elif page == "Anomaly Detection":

    st.header("Anomaly Detection Explorer")

    st.markdown(
        """
        Identify unusual variations in solar-wind
        observations using statistical and machine-learning
        approaches. Examine individual detections and
        continuous anomalous intervals.
        """
    )

    # ----------------------------------------------
    # SELECTED DETECTION METHOD
    # ----------------------------------------------

    anomaly_column = method_columns[method]

    anomaly_data = filtered_results.loc[
        filtered_results[anomaly_column]
    ].copy()

    total = len(filtered_results)
    count = len(anomaly_data)

    percentage = (
        count / total * 100
        if total > 0 else 0
    )

    # ----------------------------------------------
    # SUMMARY METRICS
    # ----------------------------------------------

    st.subheader("Detection Summary")

    intervals = extract_intervals(
        filtered_results,
        anomaly_column
    )

    number_of_intervals = len(intervals)

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Detection Method",
        method
    )

    c2.metric(
        "Anomalous Observations",
        f"{count:,}"
    )

    c3.metric(
        "Anomaly Percentage",
        f"{percentage:.2f}%"
    )

    c4.metric(
        "Continuous Intervals",
        f"{number_of_intervals:,}"
    )

    st.divider()

    # ----------------------------------------------
    # TIME SERIES ANOMALY VISUALISATION
    # ----------------------------------------------

    st.subheader(
        f"Detected Anomalies — {parameter_labels[parameter]}"
    )

    fig = go.Figure()

    # Original solar-wind observations
    fig.add_trace(
        go.Scatter(
            x=filtered_results["Timestamp"],
            y=filtered_results[parameter],

            mode="lines",

            name="Solar Wind Observations",

            line=dict(
                color="#D5E0EE",
                width=1.3
            ),

            hovertemplate=(
                "Time: %{x|%d %b %Y %H:%M} UTC"
                "<br>Value: %{y:,.2f}"
                "<extra>Normal/Observed Data</extra>"
            )
        )
    )

    # Detected anomalies
    fig.add_trace(
        go.Scatter(
            x=anomaly_data["Timestamp"],
            y=anomaly_data[parameter],

            mode="markers",

            name="Detected Anomalies",

            marker=dict(
                color="#FF5B5B",
                size=8,
                symbol="circle",
                line=dict(
                    color="#FFFFFF",
                    width=0.7
                )
            ),

            hovertemplate=(
                "Anomaly: %{x|%d %b %Y %H:%M} UTC"
                "<br>Value: %{y:,.2f}"
                "<extra>Detected Anomaly</extra>"
            )
        )
    )

    fig.update_layout(
        title=f"{method} — Anomaly Identification",

        xaxis_title="Time (UTC)",

        yaxis_title=parameter_labels[parameter],

        height=560,

        hovermode="closest",

        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )

    apply_solarwatch_theme(fig)

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.caption(
        "Gold/grey line: observed solar-wind measurements. "
        "Red markers: observations classified as anomalous "
        "by the selected detection method."
    )

    st.divider()

    # ----------------------------------------------
    # CONTINUOUS ANOMALY INTERVALS
    # ----------------------------------------------

    st.subheader("Continuous Anomaly Intervals")

    st.markdown(
        """
        Consecutive anomalous hourly observations are
        grouped into intervals. A gap greater than one
        hour separates two intervals.
        """
    )

    if not intervals.empty:

        # Format the interval table for presentation
        display_intervals = intervals.copy()

        display_intervals.insert(
            0,
            "Interval",
            range(1, len(display_intervals) + 1)
        )

        display_intervals["Start"] = (
            display_intervals["Start"]
            .dt.strftime("%d %b %Y, %H:%M UTC")
        )

        display_intervals["End"] = (
            display_intervals["End"]
            .dt.strftime("%d %b %Y, %H:%M UTC")
        )

        display_intervals["Duration (hours)"] = (
            display_intervals["Duration (hours)"]
            .round(1)
        )

        st.dataframe(
            display_intervals,
            use_container_width=True,
            hide_index=True
        )

        # Download interval catalogue
        interval_csv = intervals.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="Download Anomaly Interval Catalogue",
            data=interval_csv,
            file_name=(
                method.lower().replace(" ", "_")
                + "_anomaly_intervals.csv"
            ),
            mime="text/csv"
        )

    else:

        st.info(
            "No continuous anomaly intervals were found "
            "for the selected method and observation period."
        )

    st.divider()

    # ----------------------------------------------
    # SCIENTIFIC INTERPRETATION
    # ----------------------------------------------

    st.subheader("Scientific Interpretation")

    st.markdown(
        """
        An anomaly indicates an observation that is unusual
        according to the selected detection algorithm.
        It does not automatically establish the occurrence
        of a CME, high-speed stream, shock or geomagnetic storm.

        Physical classification requires examination of
        multiple solar-wind parameters, temporal evolution,
        geomagnetic response and supporting event catalogues.
        """
    )

    st.info(
        "The detection methods identify statistical or "
        "multivariate unusualness. Physical interpretation "
        "is performed separately using event evidence."
    )

# ==================================================
# EVENT CATALOGUE
# ==================================================

elif page == "Event Catalogue":

    st.header("Physical Event Catalogue")

    st.markdown(
        "Investigated solar-wind anomaly candidates and "
        "their independently assessed physical interpretations."
    )

    events = [
        {
            "Date": "2020-09-29",
            "Event": "29 September 2020",
            "Interval": "01:00–04:00 UTC",
            "Classification": "Coronal-hole HSS",
            "Evidence": "Strongly supported",
            "Dst": "Broader event: G2 storm context",
            "Details": (
                "A high-speed stream associated with a northern "
                "polar coronal-hole extension. Solar-wind speed "
                "reached approximately 675 km/s on 29 September. "
                "The investigated interval had a mean speed of "
                "648.5 km/s. The precise SIR/CIR boundary is not "
                "established."
            )
        },
        {
            "Date": "2021-01-11",
            "Event": "11 January 2021",
            "Interval": "10:00–20:00 UTC",
            "Classification": "Slow shock-associated density enhancement",
            "Evidence": "Supported; source uncertain",
            "Dst": "Minimum approximately -44 nT",
            "Details": (
                "A slow interplanetary shock was independently "
                "reported near DSCOVR and ACE. OMNI observations "
                "showed a strong density enhancement, reaching "
                "60.4 particles/cm³. A possible filament-eruption "
                "source was suggested, but is not confirmed. "
                "No conventional Dst storm threshold was reached."
            )
        },
        {
            "Date": "2021-02-20",
            "Event": "20 February 2021",
            "Interval": "04:00–05:00 UTC",
            "Classification": "Coronal-hole HSS with leading compression",
            "Evidence": "Supported",
            "Dst": "Broader window minimum approximately -36 nT",
            "Details": (
                "Associated with recurrent southern coronal hole "
                "CH995. A preceding density enhancement and "
                "subsequent fast, hot plasma support a stream "
                "interaction interpretation. The candidate "
                "occurred before a later possible CME encounter."
            )
        },
        {
            "Date": "2021-03-01",
            "Event": "1 March 2021",
            "Interval": "01:00 and 09:00 UTC",
            "Classification": "CH996 HSS and preceding compression",
            "Evidence": "Supported",
            "Dst": "G2 storm; Dst reached approximately -58 nT",
            "Details": (
                "A density-enhanced compressed region preceded "
                "a developing high-speed stream associated with "
                "coronal hole CH996. The two candidate timestamps "
                "represent different stages of one broader event, "
                "not two independent disturbances."
            )
        },
        {
            "Date": "2021-03-03",
            "Event": "3 March 2021",
            "Interval": "01:00–02:00 UTC",
            "Classification": "Developed CH996 high-speed stream",
            "Evidence": "Supported",
            "Dst": "2–4 March window minimum approximately -39 nT",
            "Details": (
                "Fast, hot plasma followed the earlier compression "
                "associated with CH996. Solar-wind speed reached "
                "approximately 690 km/s. The candidate lies inside "
                "the developed stream, not at a confirmed CIR boundary."
            )
        },
        {
            "Date": "2021-03-13",
            "Event": "13 March 2021",
            "Interval": "03:00–04:00 UTC",
            "Classification": "Dense plasma; possible compression",
            "Evidence": "Provisional",
            "Dst": "Minimum approximately -9 nT",
            "Details": (
                "A short density-enhanced interval with elevated "
                "magnetic field strength. Broader CH998 high-speed "
                "stream activity was reported, but a direct "
                "SIR/CIR classification for this interval is "
                "not established."
            )
        },
        {
            "Date": "2021-03-21",
            "Event": "21 March 2021",
            "Interval": "17:00–18:00 UTC",
            "Classification": "CH1000 high-speed stream",
            "Evidence": "Supported",
            "Dst": "Broader window minimum approximately -36 nT",
            "Details": (
                "The candidate occurred inside a developed "
                "high-speed stream associated with CH1000. "
                "A preceding compressed region was observed, "
                "but the exact CIR boundary is uncertain."
            )
        },
        {
            "Date": "2021-04-16",
            "Event": "16–17 April 2021",
            "Interval": "16 Apr 22:00; 17 Apr 01:00 and 03:00 UTC",
            "Classification": "Successive CH1006/CH1007 HSS influences",
            "Evidence": "Supported; boundaries uncertain",
            "Dst": "Geomagnetic activity reached approximately -54 nT",
            "Details": (
                "Successive high-speed stream influences associated "
                "with CH1006 and CH1007. Earlier CME-related "
                "geomagnetic effects around 15 April should not "
                "be conflated with these later stream influences."
            )
        },
        {
            "Date": "2021-06-15",
            "Event": "15 June 2021",
            "Interval": "21:00–22:00 UTC",
            "Classification": "CH1016 high-speed stream",
            "Evidence": "Supported",
            "Dst": "Broader period included unsettled to G1 conditions",
            "Details": (
                "A dense, compressed region preceded a transition "
                "to fast, hot, low-density plasma associated with "
                "CH1016. The candidate itself lies inside the "
                "developed high-speed stream."
            )
        },
        {
            "Date": "2021-08-06",
            "Event": "6 August 2021",
            "Interval": "19:00–20:00 UTC",
            "Classification": "CIR-associated compression candidate",
            "Evidence": "Broader CIR supported; exact interval provisional",
            "Dst": "Minimum approximately -20 nT",
            "Details": (
                "A dense, relatively slow solar-wind interval "
                "consistent with compression preceding a weak "
                "positive-polarity coronal-hole stream. Independent "
                "records support broader CIR activity, but the "
                "exact interface is not confirmed."
            )
        },
        {
            "Date": "2021-08-27",
            "Event": "27 August 2021",
            "Interval": "11:00 UTC candidate",
            "Classification": "CME-associated shock/compression",
            "Evidence": "Strongly supported",
            "Dst": "G1 storm; later Dst minimum approximately -82 nT",
            "Details": (
                "An interplanetary shock associated with a CME "
                "observed on 24 August was independently reported. "
                "The candidate showed compression, while a later "
                "sustained southward-Bz interval produced a stronger "
                "geomagnetic response. Bz was northward at the "
                "candidate timestamp itself."
            )
        },
        {
            "Date": "2021-10-06",
            "Event": "6 October 2021",
            "Interval": "14:00–15:00 UTC",
            "Classification": "Density-enhanced compressed disturbance",
            "Evidence": "Provisional",
            "Dst": "Post-event minimum approximately -32 nT",
            "Details": (
                "Elevated proton density and magnetic-field strength "
                "suggest a compressed solar-wind structure. A "
                "stream interaction is possible, but a specific "
                "CIR or CME association is not confirmed."
            )
        },
        {
            "Date": "2021-11-03",
            "Event": "3–5 November 2021",
            "Interval": "3 Nov 20:00 to 5 Nov 04:00 UTC; method-dependent",
            "Classification": "Interacting CME-driven shock",
            "Evidence": "Strongly supported",
            "Dst": "G3 storm; Dst minimum approximately -105 nT",
            "Details": (
                "The combined arrival of interacting CMEs was "
                "independently documented. A sharp solar-wind "
                "transition was followed by enhanced magnetic "
                "field strength and prolonged southward Bz. "
                "NOAA reported G1–G3 storm conditions."
            )
        },
        {
            "Date": "2021-11-17",
            "Event": "17 November 2021",
            "Interval": "02:00–03:00 UTC",
            "Classification": "CH1041 high-speed stream",
            "Evidence": "Supported",
            "Dst": "Candidate-period Dst approximately +2 to +6 nT",
            "Details": (
                "Associated with the CH1041 high-speed stream. "
                "The candidate occurred in developed fast, hot "
                "plasma. CH1042 was a separate, later stream "
                "influencing the 21 November event."
            )
        },
        {
            "Date": "2021-11-21",
            "Event": "21 November 2021",
            "Interval": "12:00–14:00 UTC",
            "Classification": "CH1042 high-speed stream",
            "Evidence": "Supported",
            "Dst": "Broader window minimum approximately -19 nT",
            "Details": (
                "A fast, hot, relatively low-density solar-wind "
                "stream associated with CH1042. The candidate "
                "lies inside developed high-speed flow and shows "
                "no strong geomagnetic response."
            )
        },
        {
            "Date": "2021-12-28",
            "Event": "28 December 2021",
            "Interval": "08:00–09:00 UTC",
            "Classification": "CH1050 high-speed stream",
            "Evidence": "Supported; candidate boundary uncertain",
            "Dst": "Candidate-period minimum approximately -22 nT",
            "Details": (
                "A dense compressed region preceded hot, low-density "
                "plasma associated with CH1050. NOAA reported a "
                "higher daily maximum solar-wind speed than the "
                "OMNI candidate values; the products have different "
                "cadence and processing."
            )
        }
    ]

    
    # ==============================================
    # PREPARE EVENT DATA
    # ==============================================

    event_df = pd.DataFrame(events)

    event_df["Date"] = pd.to_datetime(
        event_df["Date"]
    )

    # Broad physical categories for filtering
    def classify_event_category(classification):

        text = classification.lower()

        if "cme" in text or "shock" in text:
            return "CME / Shock"

        elif "hss" in text or "coronal-hole" in text:
            return "High-Speed Stream"

        elif "cir" in text or "compression" in text:
            return "SIR / CIR / Compression"

        else:
            return "Other / Uncertain"

    event_df["Physical Category"] = (
        event_df["Classification"]
        .apply(classify_event_category)
    )

    # ==============================================
    # INTRODUCTION
    # ==============================================

    st.markdown(
        """
        This catalogue presents independently investigated
        solar-wind anomaly candidates. Each event is assessed
        using solar-wind signatures, external event reports
        and geomagnetic observations.
        """
    )

    st.divider()

    # ==============================================
    # SEARCH AND FILTERS
    # ==============================================

    st.subheader("Explore Investigated Events")

    col_search, col_category, col_evidence = st.columns(
        [2, 1.5, 1.5]
    )

    with col_search:

        search_text = st.text_input(
            "Search events",
            placeholder="Search date, event or classification..."
        )

    with col_category:

        categories = sorted(
            event_df["Physical Category"].unique()
        )

        selected_categories = st.multiselect(
            "Physical event category",
            categories,
            default=categories
        )

    with col_evidence:

        evidence_options = sorted(
            event_df["Evidence"].unique()
        )

        selected_evidence = st.multiselect(
            "Evidence strength",
            evidence_options,
            default=evidence_options
        )

    filtered_events = event_df[
        event_df["Physical Category"].isin(
            selected_categories
        )
        &
        event_df["Evidence"].isin(
            selected_evidence
        )
    ].copy()

    if search_text.strip():

        search_mask = filtered_events.apply(
            lambda row: search_text.lower() in
            " ".join(row.astype(str)).lower(),
            axis=1
        )

        filtered_events = filtered_events[
            search_mask
        ]

    # ==============================================
    # SUMMARY METRICS
    # ==============================================

    st.subheader("Catalogue Overview")

    total_events = len(filtered_events)

    strong_events = int(
        filtered_events["Evidence"]
        .str.startswith("Strongly supported")
        .sum()
    )

    provisional_events = int(
        filtered_events["Evidence"]
        .str.startswith("Provisional")
        .sum()
    )

    supported_events = (
        total_events
        - strong_events
        - provisional_events
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Investigated Events",
        f"{total_events}"
    )

    c2.metric(
        "Strongly Supported",
        f"{strong_events}"
    )

    c3.metric(
        "Supported",
        f"{supported_events}"
    )

    c4.metric(
        "Provisional",
        f"{provisional_events}"
    )

    st.divider()

    # ==============================================
    # CLASSIFICATION DISTRIBUTION
    # ==============================================

    st.subheader("Physical Classification Distribution")

    if not filtered_events.empty:

        category_counts = (
            filtered_events["Physical Category"]
            .value_counts()
            .reset_index()
        )

        category_counts.columns = [
            "Category",
            "Number of Events"
        ]

        fig_category = go.Figure(
            data=[
                go.Bar(
                    x=category_counts["Category"],
                    y=category_counts["Number of Events"],
                    text=category_counts["Number of Events"],
                    textposition="outside",
                    marker_color="#F5C451"
                )
            ]
        )

        fig_category.update_layout(
            title="Investigated Events by Physical Category",
            xaxis_title="Physical Category",
            yaxis_title="Number of Investigated Events",
            height=430
        )

        apply_solarwatch_theme(fig_category)

        st.plotly_chart(
            fig_category,
            use_container_width=True
        )

    else:

        st.info(
            "No events match the selected filters."
        )

    st.divider()

    # ==============================================
    # EVENT TABLE
    # ==============================================

    st.subheader("Investigated Event Records")

    if not filtered_events.empty:

        display_events = filtered_events[
            [
                "Date",
                "Event",
                "Interval",
                "Classification",
                "Evidence",
                "Dst"
            ]
        ].copy()

        display_events["Date"] = (
            display_events["Date"]
            .dt.strftime("%d %b %Y")
        )

        st.dataframe(
            display_events,
            use_container_width=True,
            hide_index=True
        )

        # Download complete filtered catalogue
        download_df = filtered_events.drop(
            columns=["Date"]
        ).copy()

        download_df.insert(
            0,
            "Date",
            filtered_events["Date"].dt.strftime("%Y-%m-%d")
        )

        event_csv = download_df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="Download Investigated Event Catalogue",
            data=event_csv,
            file_name="SolarWatch_Investigated_Events.csv",
            mime="text/csv"
        )

    else:

        st.info(
            "No event records are available for the current filters."
        )

    st.divider()

    # ==============================================
    # EXPANDABLE SCIENTIFIC INVESTIGATIONS
    # ==============================================

    st.subheader("Detailed Physical Investigations")

    st.caption(
        "Expand an event to examine its candidate interval, "
        "evidence strength, geomagnetic response and physical interpretation."
    )

    if not filtered_events.empty:

        for _, event in filtered_events.iterrows():

            with st.expander(
                f"{event['Event']}  |  {event['Classification']}"
            ):

                col1, col2 = st.columns(2)

                with col1:

                    st.markdown("**Candidate interval**")
                    st.write(event["Interval"])

                    st.markdown("**Physical classification**")
                    st.write(event["Classification"])

                with col2:

                    st.markdown("**Evidence assessment**")
                    st.write(event["Evidence"])

                    st.markdown("**Geomagnetic response**")
                    st.write(event["Dst"])

                st.divider()

                st.markdown(
                    "**Scientific interpretation**"
                )

                st.write(event["Details"])

    # ==============================================
    # SCIENTIFIC CAUTION
    # ==============================================

    st.divider()

    st.subheader("Scientific Interpretation and Limitations")

    st.info(
        """
        Anomaly detection identifies unusual solar-wind
        measurements; it does not independently identify
        their physical origin.

        Event classifications in this catalogue are based
        on external evidence and the observed evolution of
        multiple solar-wind parameters. Some associations
        remain provisional, particularly where hourly
        observations cannot resolve an exact shock or
        stream-interaction boundary.
        """
    )
# ==================================================
# PREMIUM GEOMAGNETIC ANALYSIS
# ==================================================

elif page == "Geomagnetic Analysis":

    st.header("Geomagnetic Coupling Analysis")

    st.markdown(
        """
        Investigate the interaction between the solar wind
        and Earth's magnetosphere through southward
        interplanetary magnetic field, solar-wind coupling,
        dynamic pressure and geomagnetic disturbance.
        """
    )

    # ==============================================
    # DERIVED PHYSICAL PARAMETERS
    # ==============================================

    geo = filtered_df.copy()

    geo["Bz_south_nT"] = (
        -geo["Bz_GSM_nT"]
    ).clip(lower=0)

    geo["VBs_mV_m"] = (
        1e-3
        * geo["Vsw_km_s"]
        * geo["Bz_south_nT"]
    )

    geo["Pdyn_nPa"] = (
        1.6726e-6
        * geo["Np_cm3"]
        * geo["Vsw_km_s"] ** 2
    )

    st.divider()

    # ==============================================
    # OVERVIEW METRICS
    # ==============================================

    st.subheader("Geomagnetic Activity Overview")

    c1, c2, c3, c4 = st.columns(4)

    mean_southward = geo["Bz_south_nT"].mean()
    max_vbs = geo["VBs_mV_m"].max()
    max_pressure = geo["Pdyn_nPa"].max()
    minimum_dst = geo["Dst_nT"].min()

    c1.metric(
        "Mean Southward Bz",
        f"{mean_southward:.2f} nT"
        if pd.notna(mean_southward) else "N/A"
    )

    c2.metric(
        "Maximum VBs",
        f"{max_vbs:.2f} mV/m"
        if pd.notna(max_vbs) else "N/A"
    )

    c3.metric(
        "Maximum Dynamic Pressure",
        f"{max_pressure:.2f} nPa"
        if pd.notna(max_pressure) else "N/A"
    )

    c4.metric(
        "Minimum Dst",
        f"{minimum_dst:.1f} nT"
        if pd.notna(minimum_dst) else "N/A"
    )

    st.caption(
        "Metrics are calculated over the currently selected "
        "observation period."
    )

    st.divider()

    # ==============================================
    # 1. SOUTHWARD IMF
    # ==============================================

    st.subheader("1. Southward Interplanetary Magnetic Field")

    st.markdown(
        """
        The GSM Bz component indicates the north-south
        orientation of the interplanetary magnetic field.
        Negative Bz represents southward IMF, which can
        promote magnetic reconnection at Earth's
        magnetopause.
        """
    )

    fig_bz = go.Figure()

    fig_bz.add_trace(
        go.Scatter(
            x=geo["Timestamp"],
            y=geo["Bz_GSM_nT"],
            mode="lines",
            name="GSM Bz",
            line=dict(
                color="#F5C451",
                width=1.6
            )
        )
    )

    fig_bz.add_hline(
        y=0,
        line_dash="dash",
        line_color="#E8EDF5",
        annotation_text="Northward / Southward boundary",
        annotation_font_color="#F5C451"
    )

    fig_bz.update_layout(
        title="North-South IMF Variation",
        xaxis_title="Time (UTC)",
        yaxis_title="Bz (nT)",
        height=430
    )

    apply_solarwatch_theme(fig_bz)

    st.plotly_chart(
        fig_bz,
        use_container_width=True
    )

    st.info(
        "Sustained southward Bz is generally more favourable "
        "for solar-wind energy transfer into the magnetosphere "
        "than northward Bz."
    )

    st.divider()

    # ==============================================
    # 2. VBs COUPLING
    # ==============================================

    st.subheader("2. Solar-Wind–Magnetosphere Coupling")

    st.markdown(
        """
        The VBs parameter is a simplified solar-wind coupling
        proxy. It combines solar-wind velocity with the
        southward magnetic-field component.
        """
    )

    st.latex(
        r"VB_s = 10^{-3} V_{sw}\\max(-B_z,0)"
    )

    fig_vbs = go.Figure()

    fig_vbs.add_trace(
        go.Scatter(
            x=geo["Timestamp"],
            y=geo["VBs_mV_m"],
            mode="lines",
            name="VBs",
            line=dict(
                color="#F5C451",
                width=1.7
            ),
            fill="tozeroy",
            fillcolor="rgba(245,196,81,0.10)"
        )
    )

    fig_vbs.update_layout(
        title="Solar-Wind Coupling Proxy",
        xaxis_title="Time (UTC)",
        yaxis_title="VBs (mV/m)",
        height=430
    )

    apply_solarwatch_theme(fig_vbs)

    st.plotly_chart(
        fig_vbs,
        use_container_width=True
    )

    st.info(
        "Higher VBs values indicate stronger southward-field "
        "coupling potential under this simplified proxy. "
        "This quantity is not a direct measurement of "
        "magnetospheric energy input."
    )

    st.divider()

    # ==============================================
    # 3. DYNAMIC PRESSURE
    # ==============================================

    st.subheader("3. Solar-Wind Dynamic Pressure")

    st.markdown(
        """
        Solar-wind dynamic pressure depends on proton density
        and the square of solar-wind velocity. An increase
        can compress the magnetosphere.
        """
    )

    st.latex(
        r"P_{dyn} \\approx 1.6726\\times10^{-6} N_p V_{sw}^{2}"
    )

    fig_pressure = go.Figure()

    fig_pressure.add_trace(
        go.Scatter(
            x=geo["Timestamp"],
            y=geo["Pdyn_nPa"],
            mode="lines",
            name="Dynamic Pressure",
            line=dict(
                color="#E6A34A",
                width=1.7
            ),
            fill="tozeroy",
            fillcolor="rgba(230,163,74,0.10)"
        )
    )

    fig_pressure.update_layout(
        title="Solar-Wind Dynamic Pressure",
        xaxis_title="Time (UTC)",
        yaxis_title="Dynamic Pressure (nPa)",
        height=430
    )

    apply_solarwatch_theme(fig_pressure)

    st.plotly_chart(
        fig_pressure,
        use_container_width=True
    )

    st.info(
        "Dynamic pressure describes the mechanical pressure "
        "exerted by the solar wind. It is distinct from the "
        "southward-Bz reconnection coupling mechanism."
    )

    st.divider()

    # ==============================================
    # 4. Dst INDEX
    # ==============================================

    st.subheader("4. Geomagnetic Disturbance Index")

    st.markdown(
        """
        The Dst index measures the disturbance in Earth's
        low-latitude horizontal magnetic field and is commonly
        used to assess geomagnetic storm intensity.
        """
    )

    fig_dst = go.Figure()

    fig_dst.add_trace(
        go.Scatter(
            x=geo["Timestamp"],
            y=geo["Dst_nT"],
            mode="lines",
            name="Dst Index",
            line=dict(
                color="#F5C451",
                width=1.7
            )
        )
    )

    fig_dst.add_hline(
        y=-50,
        line_dash="dash",
        line_color="#FF7777",
        annotation_text="Approximate disturbance threshold",
        annotation_font_color="#FF9999"
    )

    fig_dst.update_layout(
        title="Geomagnetic Disturbance (Dst)",
        xaxis_title="Time (UTC)",
        yaxis_title="Dst (nT)",
        height=430
    )

    apply_solarwatch_theme(fig_dst)

    st.plotly_chart(
        fig_dst,
        use_container_width=True
    )

    st.caption(
        "The -50 nT reference is an approximate disturbance "
        "threshold, not a universal storm classification boundary."
    )

    st.divider()

    # ==============================================
    # 5. CORRELATION ANALYSIS
    # ==============================================

    st.subheader("5. Solar-Wind and Geomagnetic Correlations")

    st.markdown(
        """
        Pearson correlation coefficients describe the
        strength and direction of linear relationships
        between solar-wind parameters and geomagnetic
        response variables.
        """
    )

    correlation_columns = [
        "Vsw_km_s",
        "Np_cm3",
        "Bz_GSM_nT",
        "Bz_south_nT",
        "VBs_mV_m",
        "Pdyn_nPa",
        "Dst_nT"
    ]

    corr = geo[correlation_columns].corr()

    fig_corr = go.Figure(
        data=go.Heatmap(
            z=corr.values,
            x=corr.columns,
            y=corr.index,
            zmin=-1,
            zmax=1,
            colorscale="RdBu",
            reversescale=True,
            text=np.round(corr.values, 2),
            texttemplate="%{text}",
            textfont=dict(
                color="#FFFFFF",
                size=12
            ),
            colorbar=dict(
                title=dict(
                    text="Pearson r",
                    font=dict(color="#E8EDF5")
                ),
                tickfont=dict(color="#E8EDF5")
            )
        )
    )

    fig_corr.update_layout(
        title="Pearson Correlation Matrix",
        height=620
    )

    apply_solarwatch_theme(fig_corr)

    st.plotly_chart(
        fig_corr,
        use_container_width=True
    )

    st.warning(
        "Correlation does not establish causation. In particular, "
        "Bz_south and VBs are mathematically related by construction, "
        "as are proton density and dynamic pressure."
    )

    st.divider()

    # ==============================================
    # 6. LAGGED CORRELATION
    # ==============================================

    st.subheader("6. Lagged VBs–Dst Correlation")

    st.markdown(
        """
        Geomagnetic response may develop after solar-wind
        conditions change. This analysis compares VBs at
        time t with Dst at subsequent hourly lags.
        """
    )

    lag_data = geo[
        ["Timestamp", "VBs_mV_m", "Dst_nT"]
    ].dropna().sort_values("Timestamp")

    # Ensure lagging respects the hourly time sequence
    lag_data = lag_data.set_index("Timestamp")

    lag_data = lag_data.asfreq("h")

    lag_results = []

    for lag in range(13):

        future_dst = lag_data["Dst_nT"].shift(-lag)

        paired = pd.concat(
            [
                lag_data["VBs_mV_m"],
                future_dst
            ],
            axis=1
        ).dropna()

        if len(paired) >= 3:

            correlation = paired.iloc[:, 0].corr(
                paired.iloc[:, 1]
            )

        else:

            correlation = np.nan

        lag_results.append({
            "Lag (hours)": lag,
            "Correlation": correlation,
            "Observations": len(paired)
        })

    lag_df = pd.DataFrame(lag_results)

    fig_lag = go.Figure()

    fig_lag.add_trace(
        go.Scatter(
            x=lag_df["Lag (hours)"],
            y=lag_df["Correlation"],
            mode="lines+markers",
            name="Lagged correlation",
            line=dict(
                color="#F5C451",
                width=2
            ),
            marker=dict(
                size=8,
                color="#F5C451"
            )
        )
    )

    fig_lag.add_hline(
        y=0,
        line_dash="dash",
        line_color="#7890AA"
    )

    fig_lag.update_layout(
        title="VBs at time t versus Dst at time t + lag",
        xaxis_title="Lag (hours)",
        yaxis_title="Pearson correlation",
        height=430
    )

    apply_solarwatch_theme(fig_lag)

    st.plotly_chart(
        fig_lag,
        use_container_width=True
    )

    st.dataframe(
        lag_df.round(3),
        use_container_width=True,
        hide_index=True
    )

    lag_csv = lag_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="Download Lagged Correlation Results",
        data=lag_csv,
        file_name="SolarWatch_Lagged_Correlation.csv",
        mime="text/csv"
    )

    if not lag_df.empty and lag_df["Correlation"].notna().any():

        strongest_lag = lag_df.loc[
            lag_df["Correlation"].idxmin()
        ]

        st.success(
            f"The most negative correlation in the tested "
            f"0–12 hour range occurs at a lag of "
            f"{int(strongest_lag['Lag (hours)'])} hours "
            f"(r = {strongest_lag['Correlation']:.3f})."
        )

    st.info(
        "Lagged correlation identifies temporal association, "
        "not a direct causal delay. The result can also be "
        "influenced by solar-wind autocorrelation, Dst persistence "
        "and other geomagnetic processes."
    )

# ==================================================
# METHOD COMPARISON
# ==================================================


elif page == "Method Comparison":

    st.header("Comparative Evaluation of Detection Methods")

    st.markdown("""
    Evaluate the statistical and machine-learning approaches through
    anomaly frequency, detection agreement, similarity and model
    sensitivity. The comparison helps identify how methodological
    choices influence the detection of unusual solar-wind conditions.
    """)

    st.divider()

    # =========================================
    # 1. DETECTION SUMMARY
    # =========================================

    st.subheader("1. Detection Summary")

    comparison = []

    for name, column in method_columns.items():

        count = int(filtered_results[column].sum())

        intervals = extract_intervals(
            filtered_results,
            column
        )

        comparison.append({
            "Method": name,
            "Anomalous Observations": count,
            "Anomaly Percentage": (
                count / len(filtered_results) * 100
                if len(filtered_results) else 0
            ),
            "Continuous Intervals": len(intervals)
        })

    comparison_df = pd.DataFrame(comparison)

    # Summary metrics

    col1, col2, col3 = st.columns(3)

    for col, row in zip(
        [col1, col2, col3],
        comparison
    ):

        with col:
            st.metric(
                label=row["Method"],
                value=f'{row["Anomalous Observations"]:,}',
                delta=f'{row["Anomaly Percentage"]:.2f}% anomalous'
            )

            st.caption(
                f'{row["Continuous Intervals"]} continuous intervals'
            )

    st.markdown("#### Detailed Method Comparison")

    st.dataframe(
        comparison_df.round(3),
        use_container_width=True,
        hide_index=True
    )

    fig_counts = go.Figure()

    fig_counts.add_trace(
        go.Bar(
            x=comparison_df["Method"],
            y=comparison_df["Anomalous Observations"],
            text=comparison_df["Anomalous Observations"],
            textposition="outside",
            marker_color=["#F5C451", "#E69A45", "#43B8D1"],
            hovertemplate=(
                "<b>%{x}</b><br>"
                "Anomalous observations: %{y:,}"
                "<extra></extra>"
            )
        )
    )

    fig_counts.update_layout(
        title="Anomalous Observations by Detection Method",
        xaxis_title="Detection Method",
        yaxis_title="Number of Anomalous Observations",
        height=430,
        showlegend=False
    )

    apply_solarwatch_theme(fig_counts)

    st.plotly_chart(
        fig_counts,
        use_container_width=True
    )

    st.caption(
        "Counts and percentages above refer to the currently selected "
        "date range. A larger count indicates broader detection, not "
        "necessarily greater physical accuracy."
    )

    st.divider()

    # =========================================
    # 2. DETECTION OVERLAP
    # =========================================

    st.subheader("2. Detection Overlap")

    st.markdown("""
    This section examines whether the three methods identify the
    same unusual observations or detect different subsets of the data.
    """)

    overlap_data = filtered_results[
        [
            "Timestamp",
            "Z_Anomaly",
            "MAD_Anomaly",
            "IF_Anomaly"
        ]
    ].copy()

    z = overlap_data["Z_Anomaly"].astype(bool)
    mad = overlap_data["MAD_Anomaly"].astype(bool)
    isolation = overlap_data["IF_Anomaly"].astype(bool)

    overlap_groups = {
        "Detected by all three": z & mad & isolation,
        "Z-score and MAD only": z & mad & ~isolation,
        "Z-score and Isolation Forest only": z & ~mad & isolation,
        "MAD and Isolation Forest only": ~z & mad & isolation,
        "Z-score only": z & ~mad & ~isolation,
        "MAD only": ~z & mad & ~isolation,
        "Isolation Forest only": ~z & ~mad & isolation,
        "Normal by all three": ~z & ~mad & ~isolation
    }

    overlap_summary = pd.DataFrame([
        {
            "Detection Combination": label,
            "Observations": int(mask.sum()),
            "Percentage": (
                mask.mean() * 100 if len(mask) else 0
            )
        }
        for label, mask in overlap_groups.items()
    ])

    # Agreement metrics

    common_count = int(
        (z & mad & isolation).sum()
    )

    normal_count = int(
        (~z & ~mad & ~isolation).sum()
    )

    overlap_col1, overlap_col2 = st.columns(2)

    with overlap_col1:
        st.metric(
            "Detected by all three methods",
            f"{common_count:,}"
        )

    with overlap_col2:
        st.metric(
            "Normal by all three methods",
            f"{normal_count:,}"
        )

    st.markdown("#### Detection Combination Table")

    st.dataframe(
        overlap_summary.round(3),
        use_container_width=True,
        hide_index=True
    )

    fig_overlap = go.Figure()

    fig_overlap.add_trace(
        go.Bar(
            x=overlap_summary["Detection Combination"],
            y=overlap_summary["Observations"],
            text=overlap_summary["Observations"],
            textposition="outside",
            marker_color="#43B8D1",
            hovertemplate=(
                "<b>%{x}</b><br>"
                "Observations: %{y:,}"
                "<extra></extra>"
            )
        )
    )

    fig_overlap.update_layout(
        title="Observation-Level Detection Agreement",
        xaxis_title="Detection Combination",
        yaxis_title="Number of Observations",
        height=520,
        showlegend=False,
        xaxis_tickangle=-35
    )

    apply_solarwatch_theme(fig_overlap)

    st.plotly_chart(
        fig_overlap,
        use_container_width=True
    )

    st.info(
        "Observations detected by only one method represent "
        "method-specific detections. These are useful candidates "
        "for further physical investigation, not automatically "
        "false positives or confirmed physical events."
    )

    st.divider()

    # =========================================
    # 3. JACCARD SIMILARITY
    # =========================================

    st.subheader("3. Jaccard Similarity")

    st.markdown("""
    Jaccard similarity quantifies the agreement between two methods
    based on the intersection and union of their detected anomalies.
    """)

    def jaccard(a, b):

        union = (a | b).sum()

        if union == 0:
            return np.nan

        intersection = (a & b).sum()

        return intersection / union

    method_masks = {
        "Z-score": z,
        "Robust MAD": mad,
        "Isolation Forest": isolation
    }

    method_names = list(method_masks.keys())

    jaccard_matrix = pd.DataFrame(
        index=method_names,
        columns=method_names,
        dtype=float
    )

    for first in method_names:

        for second in method_names:

            jaccard_matrix.loc[first, second] = jaccard(
                method_masks[first],
                method_masks[second]
            )

    st.latex(
        r"J(A,B)=\frac{|A\cap B|}{|A\cup B|}"
    )

    st.caption(
        "A value of 1 indicates identical anomaly sets, while "
        "a value of 0 indicates no shared detected anomalies."
    )

    fig_jaccard = go.Figure(
        data=go.Heatmap(
            z=jaccard_matrix.values,
            x=jaccard_matrix.columns,
            y=jaccard_matrix.index,
            zmin=0,
            zmax=1,
            colorscale=[
                [0, "#10243E"],
                [0.5, "#267A9D"],
                [1, "#F5C451"]
            ],
            text=np.round(jaccard_matrix.values, 3),
            texttemplate="%{text}",
            textfont=dict(
                color="#FFFFFF",
                size=17
            ),
            colorbar=dict(
                title=dict(
                    text="Jaccard",
                    font=dict(color="#E8EDF5")
                ),
                tickfont=dict(color="#E8EDF5")
            ),
            hovertemplate=(
                "Method 1: %{y}<br>"
                "Method 2: %{x}<br>"
                "Similarity: %{z:.3f}"
                "<extra></extra>"
            )
        )
    )

    fig_jaccard.update_layout(
        title="Pairwise Detection Similarity",
        height=450,
        xaxis_title="Detection Method",
        yaxis_title="Detection Method"
    )

    apply_solarwatch_theme(fig_jaccard)

    st.plotly_chart(
        fig_jaccard,
        use_container_width=True
    )

    st.markdown("#### Numerical Similarity Matrix")

    st.dataframe(
        jaccard_matrix.round(3),
        use_container_width=True
    )

    st.info(
        "Jaccard similarity measures agreement in detected labels. "
        "It does not establish that either method is physically correct."
    )

    st.divider()

    # =========================================
    # 4. ISOLATION FOREST SENSITIVITY
    # =========================================

    st.subheader("4. Isolation Forest Contamination Sensitivity")

    st.markdown("""
    The contamination parameter controls the expected proportion
    of observations classified as anomalies by Isolation Forest.

    The following sensitivity experiment uses five input features,
    200 estimators and a fixed random seed. It is performed on the
    full dataset rather than the currently selected date range.
    """)

    @st.cache_data
    def calculate_if_sensitivity(data):

        sensitivity_features = data[
            features
        ].dropna().copy()

        sensitivity_features = (
            sensitivity_features.sort_index()
        )

        contamination_values = [
            0.005,
            0.01,
            0.02,
            0.03,
            0.05
        ]

        sensitivity_results = []

        for contamination in contamination_values:

            model = IsolationForest(
                n_estimators=200,
                contamination=contamination,
                random_state=42
            )

            labels = model.fit_predict(
                sensitivity_features
            )

            anomaly_mask = labels == -1

            temp = pd.DataFrame({
                "Timestamp": data.loc[
                    sensitivity_features.index,
                    "Timestamp"
                ].values,
                "Anomaly": anomaly_mask
            })

            intervals = extract_intervals(
                temp,
                "Anomaly"
            )

            sensitivity_results.append({
                "Contamination (%)": contamination * 100,
                "Anomalous Observations": int(
                    anomaly_mask.sum()
                ),
                "Anomaly Percentage (%)": (
                    anomaly_mask.mean() * 100
                ),
                "Continuous Intervals": len(intervals)
            })

        return pd.DataFrame(sensitivity_results)

    with st.spinner(
        "Calculating Isolation Forest sensitivity..."
    ):

        sensitivity_df = calculate_if_sensitivity(df)

    st.markdown("#### Sensitivity Results")

    st.dataframe(
        sensitivity_df.round(3),
        use_container_width=True,
        hide_index=True
    )

    fig_sensitivity = go.Figure()

    fig_sensitivity.add_trace(
        go.Scatter(
            x=sensitivity_df["Contamination (%)"],
            y=sensitivity_df["Anomalous Observations"],
            mode="lines+markers+text",
            text=sensitivity_df["Anomalous Observations"],
            textposition="top center",
            name="Anomalous observations",
            line=dict(
                color="#F5C451",
                width=3
            ),
            marker=dict(
                size=10,
                color="#43B8D1",
                line=dict(
                    color="#FFFFFF",
                    width=1
                )
            ),
            hovertemplate=(
                "Contamination: %{x:.1f}%<br>"
                "Anomalous observations: %{y:,}"
                "<extra></extra>"
            )
        )
    )

    fig_sensitivity.update_layout(
        title="Effect of Contamination on Anomaly Detection",
        xaxis_title="Contamination (%)",
        yaxis_title="Anomalous Observations",
        height=440,
        showlegend=False
    )

    apply_solarwatch_theme(fig_sensitivity)

    st.plotly_chart(
        fig_sensitivity,
        use_container_width=True
    )

    st.markdown("#### Interpretation")

    st.info(
        "Increasing contamination generally increases the number "
        "of observations classified as anomalous. However, a higher "
        "anomaly count does not necessarily indicate better detection. "
        "Sensitivity must be interpreted alongside physical evidence "
        "and event-catalogue validation."
    )

    st.divider()

    # =========================================
    # 5. DOWNLOADABLE RESULTS
    # =========================================

    st.subheader("5. Export Comparative Results")

    comparison_csv = comparison_df.to_csv(
        index=False
    ).encode("utf-8")

    overlap_csv = overlap_summary.to_csv(
        index=False
    ).encode("utf-8")

    jaccard_csv = jaccard_matrix.to_csv().encode("utf-8")

    sensitivity_csv = sensitivity_df.to_csv(
        index=False
    ).encode("utf-8")

    download_col1, download_col2 = st.columns(2)

    with download_col1:

        st.download_button(
            label="Download Method Comparison Summary",
            data=comparison_csv,
            file_name="SolarWatch_Method_Comparison.csv",
            mime="text/csv",
            use_container_width=True
        )

        st.download_button(
            label="Download Detection Overlap",
            data=overlap_csv,
            file_name="SolarWatch_Detection_Overlap.csv",
            mime="text/csv",
            use_container_width=True
        )

    with download_col2:

        st.download_button(
            label="Download Jaccard Matrix",
            data=jaccard_csv,
            file_name="SolarWatch_Jaccard_Similarity.csv",
            mime="text/csv",
            use_container_width=True
        )

        st.download_button(
            label="Download IF Sensitivity Results",
            data=sensitivity_csv,
            file_name="SolarWatch_IF_Sensitivity.csv",
            mime="text/csv",
            use_container_width=True
        )

# ==================================================
# DATA QUALITY
# ==================================================

elif page == "Data Quality":

    st.header("Data Quality and Completeness Assessment")

    st.markdown("""
    Evaluate the integrity of the original solar-wind dataset through
    parameter-wise missingness, observation completeness and temporal
    patterns of missing measurements.

    This assessment is important because missing observations can
    influence statistical analysis and machine-learning detection.
    """)

    quality_data = df.copy()

    st.divider()

    # =========================================
    # 1. OVERALL COMPLETENESS
    # =========================================

    st.subheader("1. Overall Dataset Completeness")

    total_rows = len(quality_data)

    incomplete_mask = quality_data[features].isna().any(axis=1)
    complete_mask = ~incomplete_mask

    incomplete_rows = int(incomplete_mask.sum())
    complete_rows = int(complete_mask.sum())

    missing_measurements = int(
        quality_data[features].isna().sum().sum()
    )

    total_measurements = total_rows * len(features)

    completeness = (
        100 * complete_rows / total_rows
        if total_rows else 0
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Observations",
        f"{total_rows:,}"
    )

    c2.metric(
        "Complete Observations",
        f"{complete_rows:,}"
    )

    c3.metric(
        "Incomplete Observations",
        f"{incomplete_rows:,}"
    )

    c4.metric(
        "Dataset Completeness",
        f"{completeness:.2f}%"
    )

    st.progress(completeness / 100)

    st.caption(
        "Completeness is calculated across the five solar-wind "
        "plasma and magnetic-field input parameters."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Missing Individual Measurements",
            f"{missing_measurements:,}"
        )

    with col2:
        st.metric(
            "Total Possible Measurements",
            f"{total_measurements:,}"
        )

    st.divider()

    # =========================================
    # 2. PARAMETER-WISE MISSINGNESS
    # =========================================

    st.subheader("2. Missing Measurements by Parameter")

    quality = pd.DataFrame({
        "Parameter": features,
        "Missing Values": [
            int(quality_data[f].isna().sum())
            for f in features
        ]
    })

    quality["Missing Percentage"] = (
        quality["Missing Values"] / total_rows * 100
        if total_rows else 0
    )

    fig_missing = go.Figure()

    fig_missing.add_trace(
        go.Bar(
            x=quality["Parameter"],
            y=quality["Missing Values"],
            text=quality["Missing Values"],
            textposition="outside",
            marker_color="#43B8D1",
            hovertemplate=(
                "<b>%{x}</b><br>"
                "Missing values: %{y:,}"
                "<extra></extra>"
            )
        )
    )

    fig_missing.update_layout(
        title="Missing Measurements Across Solar-Wind Parameters",
        xaxis_title="Solar-Wind Parameter",
        yaxis_title="Number of Missing Measurements",
        height=430,
        showlegend=False
    )

    apply_solarwatch_theme(fig_missing)

    st.plotly_chart(
        fig_missing,
        use_container_width=True
    )

    st.markdown("#### Parameter-wise Missing-Data Summary")

    st.dataframe(
        quality.round(3),
        use_container_width=True,
        hide_index=True
    )

    st.info(
        "Missing measurements are counted independently for each "
        "parameter. Therefore, the sum of missing measurements can "
        "exceed the number of incomplete observation rows."
    )

    st.divider()

    # =========================================
    # 3. ROW-WISE COMPLETENESS
    # =========================================

    st.subheader("3. Classification of Incomplete Observations")

    missing_per_row = quality_data[
        features
    ].isna().sum(axis=1)

    completely_missing = int(
        (missing_per_row == len(features)).sum()
    )

    partially_missing = int(
        (
            (missing_per_row > 0) &
            (missing_per_row < len(features))
        ).sum()
    )

    completely_complete = int(
        (missing_per_row == 0).sum()
    )

    row_summary = pd.DataFrame({
        "Observation Category": [
            "Complete rows",
            "Partially missing rows",
            "Completely missing rows"
        ],
        "Number of Rows": [
            completely_complete,
            partially_missing,
            completely_missing
        ]
    })

    
    fig_rows = go.Figure(
        data=[
            go.Pie(
                labels=row_summary["Observation Category"],
                values=row_summary["Number of Rows"],
                hole=0.62,
    
                # Keep percentages inside the chart.
                textinfo="percent",
                textposition="inside",
    
                # Explicit colour mapping for each category.
                marker=dict(
                    colors=[
                        "#43B8D1",
                        "#F5C451",
                        "#E66B6B"
                    ],
                    line=dict(
                        color="#071426",
                        width=3
                    )
                ),
    
                textfont=dict(
                    color="#FFFFFF",
                    size=15
                ),
    
                sort=False,
    
                hovertemplate=(
                    "<b>%{label}</b><br>"
                    "Observations: %{value:,}<br>"
                    "Percentage: %{percent}"
                    "<extra></extra>"
                )
            )
        ]
    )
    
    fig_rows.update_layout(
        title=dict(
            text="Observation Completeness",
            x=0.02,
            xanchor="left",
            font=dict(
                size=20,
                color="#F5C451"
            )
        ),
    
        height=420,
    
        paper_bgcolor="#071426",
        plot_bgcolor="#071426",
    
        font=dict(
            color="#E8EDF5",
            size=13
        ),
    
        legend=dict(
            orientation="v",
            yanchor="middle",
            y=0.5,
            xanchor="left",
            x=1.02,
            bgcolor="rgba(11,28,51,0.8)",
            bordercolor="#365171",
            borderwidth=1,
            font=dict(
                color="#E8EDF5",
                size=12
            )
        ),
    
        margin=dict(
            l=20,
            r=180,
            t=65,
            b=25
        ),

        annotations=[
            dict(
                text=(
                    f"<b>{completely_complete:,}</b>"
                    "<br><span style='font-size:12px'>Complete rows</span>"
                ),
                x=0.5,
                y=0.5,
                showarrow=False,
                xanchor="center",
                yanchor="middle",
                font=dict(
                    size=20,
                    color="#F5C451"
                )
            )
        ],
        showlegend=True
    )
    
    apply_solarwatch_theme(fig_rows)
    
    st.plotly_chart(
        fig_rows,
        use_container_width=True
    )


    st.dataframe(
        row_summary,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Completely missing rows contain no valid measurements "
        "among the five selected input parameters. Partially missing "
        "rows retain at least one valid measurement."
    )

    st.divider()

    # =========================================
    # 4. MONTHLY MISSINGNESS
    # =========================================

    st.subheader("4. Monthly Missing-Data Distribution")

    monthly = quality_data.copy()

    monthly["Month"] = (
        monthly["Timestamp"].dt.to_period("M").astype(str)
    )

    monthly["Incomplete"] = (
        monthly[features].isna().any(axis=1)
    )

    monthly_summary = (
        monthly.groupby("Month")
        .agg(
            Total_Observations=("Timestamp", "size"),
            Incomplete_Observations=("Incomplete", "sum")
        )
        .reset_index()
    )

    monthly_summary["Missing Percentage"] = (
        monthly_summary["Incomplete_Observations"]
        / monthly_summary["Total_Observations"] * 100
    )

    fig_monthly = go.Figure()

    fig_monthly.add_trace(
        go.Bar(
            x=monthly_summary["Month"],
            y=monthly_summary["Incomplete_Observations"],
            name="Incomplete observations",
            marker_color="#E69A45",
            hovertemplate=(
                "<b>%{x}</b><br>"
                "Incomplete observations: %{y:,}"
                "<extra></extra>"
            )
        )
    )

    fig_monthly.update_layout(
        title="Monthly Distribution of Incomplete Observations",
        xaxis_title="Month",
        yaxis_title="Incomplete Observations",
        height=450,
        showlegend=False
    )

    apply_solarwatch_theme(fig_monthly)

    st.plotly_chart(
        fig_monthly,
        use_container_width=True
    )

    st.markdown("#### Monthly Completeness Statistics")

    st.dataframe(
        monthly_summary.round(3),
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # =========================================
    # 5. TEMPORAL MISSING-DATA PATTERN
    # =========================================

    st.subheader("5. Temporal Distribution of Missing Data")

    st.markdown("""
    The heatmap identifies when individual parameters have missing
    measurements. It can help distinguish isolated missing values
    from extended periods of incomplete observations.
    """)

    missing_pattern = quality_data[
        features
    ].isna().astype(int)

    missing_pattern.index = quality_data["Timestamp"]

    fig_pattern = go.Figure(
        data=go.Heatmap(
            z=missing_pattern.T.values,
            x=missing_pattern.index,
            y=features,
            colorscale=[
                [0, "#132A46"],
                [0.5, "#B67B32"],
                [1, "#E66B6B"]
            ],
            zmin=0,
            zmax=1,
            showscale=True,
            colorbar=dict(
                title=dict(
                    text="Missing",
                    font=dict(color="#E8EDF5")
                ),
                tickvals=[0, 1],
                ticktext=["Available", "Missing"],
                tickfont=dict(color="#E8EDF5")
            ),
            hovertemplate=(
                "Timestamp: %{x}<br>"
                "Parameter: %{y}<br>"
                "Status: %{z}"
                "<extra></extra>"
            )
        )
    )

    fig_pattern.update_layout(
        title="Temporal Distribution of Missing Measurements",
        xaxis_title="Time (UTC)",
        yaxis_title="Solar-Wind Parameter",
        height=400
    )

    apply_solarwatch_theme(fig_pattern)

    st.plotly_chart(
        fig_pattern,
        use_container_width=True
    )

    st.divider()

    # =========================================
    # 6. MISSING-DATA HANDLING
    # =========================================

    st.subheader("6. Missing-Data Treatment and Methodology")

    st.markdown("""
    The treatment of missing observations is important because
    artificial interpolation can smooth abrupt physical variations
    or modify the statistical characteristics of an anomaly.
    """)

    treatment_col1, treatment_col2 = st.columns(2)

    with treatment_col1:

        st.markdown("#### Original Complete-Case Dataset")

        st.metric(
            "Complete Observations",
            f"{complete_rows:,}"
        )

        st.markdown("""
        - Used for the primary anomaly-detection analysis.
        - Retains original measured values.
        - Avoids introducing artificial observations into
          the primary detection dataset.
        """)

    with treatment_col2:

        st.markdown("#### Experimental Imputation Branch")

        st.markdown("""
        - Short gaps of up to three hours were interpolated
          in the separate experimental branch.
        - Longer gaps were retained as missing.
        - Interpolated values were not treated as recovered
          ground-truth measurements.
        """)

    st.warning(
        "The primary anomaly-detection results are based on original "
        "complete observations. The experimental imputation branch "
        "is separate and should not be confused with the baseline "
        "analysis."
    )

    st.divider()

    # =========================================
    # 7. DOWNLOADABLE REPORTS
    # =========================================

    st.subheader("7. Download Data Quality Reports")

    st.markdown("""
    Export the data-quality statistics for independent examination
    and inclusion in the research documentation.
    """)

    # Parameter-wise report

    parameter_report = quality.copy()

    parameter_report["Dataset"] = (
        "Original solar_wind_cleaned.csv"
    )

    parameter_csv = parameter_report.to_csv(
        index=False
    ).encode("utf-8")

    # Row-wise completeness report

    row_csv = row_summary.to_csv(
        index=False
    ).encode("utf-8")

    # Monthly completeness report

    monthly_csv = monthly_summary.to_csv(
        index=False
    ).encode("utf-8")

    # Overall report

    overall_report = pd.DataFrame({
        "Metric": [
            "Total Observations",
            "Complete Observations",
            "Incomplete Observations",
            "Completeness Percentage",
            "Missing Individual Measurements",
            "Total Possible Measurements"
        ],
        "Value": [
            total_rows,
            complete_rows,
            incomplete_rows,
            round(completeness, 3),
            missing_measurements,
            total_measurements
        ]
    })

    overall_csv = overall_report.to_csv(
        index=False
    ).encode("utf-8")

    download_col1, download_col2 = st.columns(2)

    with download_col1:

        st.download_button(
            label="Download Parameter-wise Report",
            data=parameter_csv,
            file_name="SolarWatch_Parameter_Missingness.csv",
            mime="text/csv",
            use_container_width=True
        )

        st.download_button(
            label="Download Row-wise Completeness",
            data=row_csv,
            file_name="SolarWatch_Row_Completeness.csv",
            mime="text/csv",
            use_container_width=True
        )

    with download_col2:

        st.download_button(
            label="Download Monthly Missingness",
            data=monthly_csv,
            file_name="SolarWatch_Monthly_Missingness.csv",
            mime="text/csv",
            use_container_width=True
        )

        st.download_button(
            label="Download Overall Quality Report",
            data=overall_csv,
            file_name="SolarWatch_Overall_Data_Quality.csv",
            mime="text/csv",
            use_container_width=True
        )
