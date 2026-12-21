# ☀️ SolarWatch
### Solar Wind Anomaly Detection and Physical Event Investigation

**SolarWatch** is an interactive scientific research application developed to investigate unusual variations in solar-wind conditions using statistical and machine-learning techniques.

The project focuses on identifying anomalous solar-wind observations, grouping them into continuous intervals, investigating their possible physical origins, and examining their relationship with geomagnetic activity.

---

## 1. Project Objectives

The primary objectives of this research project are:

- Acquire and analyse historical solar-wind observations.
- Identify unusual variations in solar-wind parameters.
- Implement statistical and machine-learning anomaly detection techniques.
- Compare the performance and sensitivity of different detection methods.
- Identify continuous anomalous intervals.
- Investigate possible physical origins, including Interplanetary Coronal Mass Ejections (ICMEs), High-Speed Streams (HSSs), Stream Interaction Regions (SIRs), and interplanetary shocks.
- Examine the relationship between solar-wind disturbances and geomagnetic activity using the Dst index.

## 2. Dataset

The application uses hourly averaged solar-wind observations obtained from **NASA OMNIWeb**, covering:

**1 January 2020 – 31 December 2021**

The dataset contains 17,544 hourly observations.

### Parameters analysed

| Parameter | Description | Unit |
|---|---|---|
| Vsw | Solar-wind velocity | km/s |
| Np | Proton number density | cm⁻³ |
| Tp | Proton temperature | K |
| B | Magnetic-field magnitude | nT |
| Bz | GSM north-south magnetic-field component | nT |
| Dst | Geomagnetic disturbance index | nT |

Dst is used for geomagnetic interpretation and comparison, rather than as an input feature for the Isolation Forest model.

## 3. Data Processing

The data-processing workflow includes:

- Conversion of date and time information into UTC timestamps.
- Identification and removal of invalid measurement values.
- Handling of missing observations.
- Chronological sorting and duplicate-timestamp checks.
- Exploratory data analysis and statistical summaries.
- Correlation analysis between solar-wind parameters and geomagnetic activity.

The original dataset contains 17,544 observations, of which 17,273 have complete values across all five solar-wind parameters used for anomaly detection.

A separate limited-imputation analysis was also conducted using time interpolation for selected short internal gaps. The baseline Isolation Forest analysis uses the original complete observations.

## 4. Anomaly Detection Methodology

Three anomaly detection techniques are implemented.

### A. Z-score Method

The Z-score method identifies observations that deviate significantly from the mean of a parameter.

A threshold of:

**|Z| > 3**

is used to identify potential anomalies.

### B. Robust Median Absolute Deviation (MAD)

The MAD method uses the median and Median Absolute Deviation to identify unusual observations while reducing sensitivity to extreme values.

The robust Z-score threshold used is:

**|Robust Z| > 3.5**

### C. Isolation Forest

Isolation Forest is an unsupervised machine-learning algorithm that identifies unusual combinations of multiple input features.

The model uses five solar-wind parameters:

- Solar-wind velocity
- Proton number density
- Proton temperature
- Magnetic-field magnitude
- GSM Bz component

Baseline model configuration:

| Setting | Value |
|---|---|
| Algorithm | Isolation Forest |
| Number of estimators | 200 |
| Contamination | 0.02 (2%) |
| Random state | 42 |
| Training observations | 17,273 |

The model identifies 346 anomalous observations grouped into 98 continuous intervals.

## 5. Physical Event Investigation

Detected anomalous intervals are investigated using solar-wind characteristics and external space-weather information.

The investigation considers possible associations with:

- Interplanetary Coronal Mass Ejections (ICMEs)
- High-Speed Solar-Wind Streams (HSSs)
- Stream Interaction Regions (SIRs)
- Corotating Interaction Regions (CIRs)
- Interplanetary shocks

The project includes investigations of notable disturbances during 2020 and 2021, including the January 2021 and November 2021 events.

Anomaly detection alone does not establish the physical origin of an event. Physical classifications therefore require supporting observations and external event information.

## 6. Geomagnetic Analysis

The application investigates the relationship between solar-wind conditions and geomagnetic activity.

Derived parameters include:

**Southward IMF component:**

Bz_south = max(-Bz, 0)

**Solar-wind coupling proxy:**

VBs = 10⁻³ × Vsw × Bz_south

**Solar-wind dynamic pressure:**

Pdyn = 1.6726 × 10⁻⁶ × Np × Vsw²

The analysis includes:

- Southward IMF conditions.
- Solar-wind coupling proxy.
- Dynamic pressure variations.
- Correlation with the Dst index.
- Lagged correlation analysis.

These relationships are interpreted as statistical associations and are not treated as proof of causation.

## 7. SolarWatch Application Features

SolarWatch provides seven interactive sections:

1. **Dashboard:** Overview of the dataset and anomaly detection results.
2. **Solar Wind Explorer:** Interactive time-series visualisation of solar-wind parameters.
3. **Anomaly Detection:** Visualisation of detected anomalies and continuous intervals.
4. **Event Catalogue:** Summary of investigated physical events and their classifications.
5. **Geomagnetic Analysis:** Examination of solar-wind coupling and geomagnetic responses.
6. **Method Comparison:** Comparison of Z-score, Robust MAD and Isolation Forest.
7. **Data Quality:** Assessment of missing observations and dataset completeness.

### Downloadable Research Outputs

The application also provides downloadable CSV files containing:

- Anomaly observation catalogue.
- Continuous anomaly interval catalogue.
- Comparative detection-method summary.

## 8. Technology Stack

The project uses the following technologies:

| Technology | Application |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computations |
| Scikit-learn | Machine-learning anomaly detection |
| Plotly | Interactive scientific visualisations |
| Streamlit | Interactive web application |
| Google Colab | Development environment |

## 9. Project Installation and Execution

### Step 1: Clone the repository

```bash
git clone https://github.com/veersc2007/SolarWatch.git
cd SolarWatch
```

### Step 2: Install the dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Launch SolarWatch

```bash
streamlit run app.py
```

The application will open in a local web browser.

## 10. Repository Structure

```text
SolarWatch/
│
├── app.py
├── solar_wind_cleaned.csv
├── requirements.txt
└── README.md
```

## 11. Scientific Limitations

The following limitations should be considered when interpreting the results:

- Hourly averaged observations may smooth short-duration solar-wind variations and shocks.
- Anomaly detection identifies statistically or computationally unusual observations; it does not independently establish their physical origin.
- Physical event classifications require external validation.
- Dst relationships may involve time delays and nonlinear interactions.
- Isolation Forest results depend on model configuration and input features.
- Missing observations can influence the continuity and interpretation of detected intervals.

SolarWatch is a retrospective research and visualisation prototype, not a real-time space-weather forecasting system.

## 12. Data Source

**NASA OMNIWeb**

https://omniweb.gsfc.nasa.gov/

The OMNI database provides solar-wind and interplanetary magnetic-field observations used in space-physics research.

## 13. Acknowledgement

This application was developed as part of an academic Space Weather Research Project titled:

**"Detection of Unusual Variations in Solar Wind Conditions Using Statistical and Machine Learning Techniques."**

The project combines statistical analysis, machine learning, solar-wind physics and interactive scientific visualisation.

---

*SolarWatch — Exploring unusual solar-wind conditions through data science and physical investigation.*
