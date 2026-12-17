import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import time
import random

from sklearn.ensemble import IsolationForest
import numpy as np

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm
from io import BytesIO
from datetime import datetime

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="AI-HAZOP / HAZAP",
    page_icon="🛡️",
    layout="wide"
)

# =====================================
# MAIN TITLE
# =====================================

st.title("🛡️ AI-HAZOP / HAZAP")
st.subheader("Intelligent Process Safety Management System")

st.markdown("---")

st.info("Research Prototype | Natural Gas Processing Facilities")

# =====================================
# SIDEBAR NAVIGATION
# =====================================

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Module",
    [
        "Dashboard",
        "HAZOP Analysis",
        "HAZAP Prediction",
        "AI Risk Assessment",
        "Dynamic Risk Monitoring",
        "System Settings"
    ]
)

st.sidebar.markdown("---")

st.sidebar.markdown(
    """
    <div style="text-align: center;">
        <h4>Developed By</h4>
        <h3>ENG. Mustafa Ali Lafta</h3>
        <p>Oil & Gas Engineering</p>
    </div>
    """,
    unsafe_allow_html=True
)

# ==========================================
# AI ANOMALY DETECTION MODEL
# ==========================================

@st.cache_resource
def train_anomaly_model():

    data = pd.read_csv("compressor_data.csv")

    features = [
        "Pressure",
        "Temperature",
        "Flow_Rate",
        "Vibration"
    ]

    X = data[features]

    model = IsolationForest(
        n_estimators=100,
        contamination=0.33,
        random_state=42
    )

    model.fit(X)

    return model


anomaly_model = train_anomaly_model()


# =====================================
# DASHBOARD
# =====================================

if page == "Dashboard":

    st.header("Gas Compressor Monitoring")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Pressure", "45 bar")
    col2.metric("Temperature", "75 °C")
    col3.metric("Flow Rate", "120 m³/h")
    col4.metric("Vibration", "2.0 mm/s")

    st.markdown("---")

    st.subheader("System Status")

    st.success("Prototype system is running.")

    st.warning(
        "Displayed values are illustrative, "
        "not real sensor measurements."
    )

    data = pd.DataFrame({
        "Time": ["10:00", "10:05", "10:10", "10:15", "10:20"],
        "Pressure": [45, 46, 47, 49, 51],
        "Temperature": [75, 80, 88, 98, 108],
        "Vibration": [2.0, 2.8, 4.5, 6.5, 9.0]
    })

    st.subheader("Compressor Operating Trends")

    selected_parameter = st.selectbox(
        "Select Parameter",
        ["Pressure", "Temperature", "Vibration"],
        key="dashboard_parameter"
    )

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=data["Time"],
            y=data[selected_parameter],
            mode="lines+markers",
            name=selected_parameter
        )
    )

    fig.update_layout(
        title=f"{selected_parameter} Trend",
        xaxis_title="Time",
        yaxis_title=selected_parameter,
        template="plotly_white"
    )

    st.plotly_chart(fig, use_container_width=True)


# =====================================
# HAZOP ANALYSIS MODULE
# =====================================

# =====================================
# HAZOP ANALYSIS ENGINE
# =====================================

elif page == "HAZOP Analysis":

    st.header("HAZOP Analysis Engine")
    st.subheader("Gas Compressor Risk Identification")

    st.info("Rule-Based HAZOP and Risk Assessment")

    # Equipment Selection

    equipment = st.selectbox(
    "Select Equipment",
    ["Gas Compressor", "Gas Separator"],
    key="hazop_equipment"
)

    # Process Parameter


    if equipment == "Gas Compressor":
        process_parameters = [
            "Pressure",
            "Temperature",
            "Flow Rate",
            "Vibration"
        ]

    else:
        process_parameters = [
            "Pressure",
            "Temperature",
            "Flow Rate",
            "Liquid Level"
        ]

    parameter = st.selectbox(
        "Select Process Parameter",
        process_parameters,
        key="hazop_parameter"
    )

    # Guide Word

    guide_word = st.selectbox(
        "Select Guide Word",
        ["MORE", "LESS"],
        key="hazop_guide_word"
    )

    # HAZOP Knowledge Base

    hazop_rules = {

        ("Pressure", "MORE"): {
            "deviation": "High Pressure",
            "causes": [
                "Discharge line blockage",
                "Control valve malfunction",
                "Downstream restriction"
            ],
            "consequences": [
                "Pressure equipment overload",
                "Potential equipment damage",
                "Process instability"
            ],
            "safeguards": [
                "Pressure monitoring system",
                "High pressure alarm",
                "Pressure Safety Valve (PSV), where installed"
            ],
            "recommendations": [
                "Investigate discharge restrictions",
                "Verify pressure control system",
                "Review pressure protection devices"
            ]
        },

        ("Pressure", "LESS"): {
            "deviation": "Low Pressure",
            "causes": [
                "Gas leakage",
                "Insufficient suction pressure",
                "Compressor performance deterioration"
            ],
            "consequences": [
                "Reduced gas delivery",
                "Process instability",
                "Possible production interruption"
            ],
            "safeguards": [
                "Pressure monitoring system",
                "Low pressure alarm",
                "Compressor protection system, where installed"
            ],
            "recommendations": [
                "Inspect the gas system for leakage",
                "Check suction conditions",
                "Review compressor performance"
            ]
        },

        ("Temperature", "MORE"): {
            "deviation": "High Temperature",
            "causes": [
                "Cooling system malfunction",
                "High compression ratio",
                "Insufficient cooling"
            ],
            "consequences": [
                "Equipment overheating",
                "Lubrication deterioration",
                "Possible equipment damage"
            ],
            "safeguards": [
                "Temperature monitoring system",
                "High temperature alarm",
                "Compressor shutdown protection, where installed"
            ],
            "recommendations": [
                "Inspect cooling system",
                "Review compressor operating conditions",
                "Check lubrication system"
            ]
        },

        ("Temperature", "LESS"): {
            "deviation": "Low Temperature",
            "causes": [
                "Low inlet gas temperature",
                "Cooling control malfunction"
            ],
            "consequences": [
                "Possible condensation",
                "Potential liquid formation"
            ],
            "safeguards": [
                "Temperature monitoring",
                "Low temperature alarm, where installed"
            ],
            "recommendations": [
                "Check inlet gas conditions",
                "Review cooling control",
                "Evaluate condensation risks"
            ]
        },

        ("Flow Rate", "MORE"): {
            "deviation": "High Flow Rate",
            "causes": [
                "Control valve malfunction",
                "Increased gas supply"
            ],
            "consequences": [
                "Operation outside intended conditions",
                "Possible equipment overload"
            ],
            "safeguards": [
                "Flow monitoring system",
                "Flow control system",
                "High flow alarm, where installed"
            ],
            "recommendations": [
                "Review flow control settings",
                "Verify compressor operating limits"
            ]
        },

        ("Flow Rate", "LESS"): {
            "deviation": "Low Flow Rate",
            "causes": [
                "Suction restriction",
                "Discharge restriction",
                "Filter blockage"
            ],
            "consequences": [
                "Reduced production",
                "Potential compressor surge, depending on operating conditions"
            ],
            "safeguards": [
                "Flow monitoring system",
                "Differential pressure monitoring",
                "Anti-surge system, where installed"
            ],
            "recommendations": [
                "Inspect filters and piping",
                "Review compressor operating map",
                "Verify anti-surge system"
            ]

        },

               ("Vibration", "MORE"): {
            "deviation": "High Vibration",
            "causes": [
                "Rotor imbalance",
                "Mechanical misalignment",
                "Bearing deterioration"
            ],
            "consequences": [
                "Mechanical damage",
                "Bearing failure",
                "Unplanned shutdown"
            ],
            "safeguards": [
                "Vibration monitoring system",
                "High vibration alarm",
                "Vibration shutdown protection, where installed"
            ],
            "recommendations": [
                "Inspect bearings",
                "Check shaft alignment",
                "Perform vibration analysis"
            ]
        },

        ("Vibration", "LESS"): {
            "deviation": "Low Vibration",
            "causes": [
                "Sensor malfunction",
                "Measurement system fault"
            ],
            "consequences": [
                "Incorrect equipment condition assessment"
            ],
            "safeguards": [
                "Sensor diagnostics",
                "Condition monitoring system"
            ],
            "recommendations": [
                "Verify vibration sensor",
                "Check measurement system"
            ]
        },

        ("Liquid Level", "MORE"): {
            "deviation": "High Liquid Level",
            "causes": [
                "Liquid outlet valve malfunction",
                "Excessive liquid inflow",
                "Level controller failure"
            ],
            "consequences": [
                "Liquid carryover into gas outlet",
                "Downstream compressor damage",
                "Reduced gas separation efficiency"
            ],
            "safeguards": [
                "Liquid level monitoring",
                "High liquid level alarm",
                "High-high level shutdown, where installed"
            ],
            "recommendations": [
                "Inspect liquid outlet control valve",
                "Verify level controller operation",
                "Check high-level protection system"
            ]
        },

        ("Liquid Level", "LESS"): {
            "deviation": "Low Liquid Level",
            "causes": [
                "Excessive liquid drainage",
                "Liquid outlet valve stuck open",
                "Level transmitter malfunction"
            ],
            "consequences": [
                "Gas blowby into liquid outlet",
                "Reduced separation performance",
                "Potential downstream process disturbance"
            ],
            "safeguards": [
                "Liquid level monitoring",
                "Low liquid level alarm",
                "Low-low level protection, where installed"
            ],
            "recommendations": [
                "Inspect liquid outlet valve",
                "Verify level transmitter calibration",
                "Review low-level protection system"
            ]
        }
    }

    st.markdown("---")

    # Generate HAZOP

    st.subheader("HAZOP Assessment")

    if st.button("Generate HAZOP Analysis", key="generate_hazop"):

        result = hazop_rules[(parameter, guide_word)]

        st.success("HAZOP Analysis Generated Successfully")

        st.markdown("### 1. Equipment")
        st.write(equipment)

        st.markdown("### 2. Identified Deviation")
        st.write(result["deviation"])

        st.markdown("### 3. Possible Causes")

        for item in result["causes"]:
            st.write("- " + item)

        st.markdown("### 4. Potential Consequences")

        for item in result["consequences"]:
            st.write("- " + item)

        st.markdown("### 5. Existing Safeguards")

        for item in result["safeguards"]:
            st.write("- " + item)

        st.markdown("### 6. Recommendations")

        for item in result["recommendations"]:
            st.write("- " + item)

        st.markdown("---")

        # Risk Assessment

        st.header("Risk Assessment")

        st.write(
            "Evaluate the severity and likelihood "
            "of the identified hazard."
        )

        col1, col2 = st.columns(2)

        with col1:

            severity = st.selectbox(
                "Severity (1-5)",
                [1, 2, 3, 4, 5],
                key="hazop_severity"
            )

        with col2:

            likelihood = st.selectbox(
                "Likelihood (1-5)",
                [1, 2, 3, 4, 5],
                key="hazop_likelihood"
            )

        # Equipment-Specific Risk Factor

        if equipment == "Gas Compressor":
            equipment_factor = 1.0

        elif equipment == "Gas Separator":
            equipment_factor = 1.1

        # Risk Calculation

        risk_score = round(
            severity * likelihood * equipment_factor,
            2
        )

        if risk_score <= 4:
            risk_level = "LOW"

        elif risk_score <= 9:
            risk_level = "MEDIUM"

        elif risk_score <= 17:
            risk_level = "HIGH"

        else:
            risk_level = "EXTREME"

        st.subheader("Risk Assessment Results")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Severity", severity)

        col2.metric("Likelihood", likelihood)

        col3.metric("Equipment Factor", equipment_factor)

        col4.metric("Risk Score", risk_score)

        if risk_level == "LOW":
            st.success("Risk Level: LOW")

        elif risk_level == "MEDIUM":
            st.info("Risk Level: MEDIUM")

        elif risk_level == "HIGH":
            st.warning("Risk Level: HIGH")

        else:
            st.error("Risk Level: EXTREME")

        st.markdown("---")
        # =====================================
        # RISK MATRIX 5x5
        # =====================================

        st.header("Risk Matrix (5x5)")

        st.write(
            "The matrix displays risk levels based on "
            "Severity and Likelihood."
        )

        risk_matrix = []
        risk_text = []

        for s in range(1, 6):

            row_values = []
            row_text = []

            for l in range(1, 6):

                score = s * l

                if score <= 4:
                    level = "LOW"
                    value = 1

                elif score <= 9:
                    level = "MEDIUM"
                    value = 2

                elif score <= 16:
                    level = "HIGH"
                    value = 3

                else:
                    level = "EXTREME"
                    value = 4

                row_values.append(value)
                row_text.append(f"{score}<br>{level}")

            risk_matrix.append(row_values)
            risk_text.append(row_text)

        fig_matrix = go.Figure()

        fig_matrix.add_trace(
            go.Heatmap(
                z=risk_matrix,
                x=[1, 2, 3, 4, 5],
                y=[1, 2, 3, 4, 5],
                text=risk_text,
                texttemplate="%{text}",
                colorscale=[
                    [0.00, "#2ECC71"],
                    [0.25, "#F1C40F"],
                    [0.50, "#E67E22"],
                    [0.75, "#E74C3C"],
                    [1.00, "#8E0000"]
                ],
                showscale=False,
                hovertemplate=(
                    "Likelihood: %{x}<br>"
                    "Severity: %{y}<br>"
                    "<extra></extra>"
                )
            )
        )

        # Mark the current risk position

        fig_matrix.add_trace(
            go.Scatter(
                x=[likelihood],
                y=[severity],
                mode="markers",
                marker=dict(
                    symbol="x",
                    size=20,
                    color="black",
                    line=dict(width=3)
                ),
                name="Current Risk"
            )
        )

        fig_matrix.update_layout(
            title="Process Risk Assessment Matrix",
            xaxis_title="Likelihood",
            yaxis_title="Severity",
            template="plotly_white",
            height=550
        )

        fig_matrix.update_xaxes(
            tickmode="linear",
            dtick=1
        )

        fig_matrix.update_yaxes(
            tickmode="linear",
            dtick=1
        )

        st.plotly_chart(
            fig_matrix,
            use_container_width=True
        )

        st.caption(
            "X = Current risk position | "
            "Green = Low | Yellow = Medium | "
            "Orange = High | Red = Extreme"
        )

        st.subheader("Risk Assessment Summary")

        risk_data = pd.DataFrame({
            "Parameter": [
                "Equipment",
                "Deviation",
                "Severity",
                "Likelihood",
                "Risk Score",
                "Risk Level"
            ],

            "Result": [
                equipment,
                result["deviation"],
                severity,
                likelihood,
                risk_score,
                risk_level
            ]
        })

        st.dataframe(
            risk_data,
            use_container_width=True,
            hide_index=True
        )

        st.warning(
            "Research prototype only. Risk scores are preliminary "
            "and require validation using plant-specific criteria, "
            "verified safeguards and qualified engineering review."
        )

        # =====================================
        # PDF REPORT GENERATOR
        # =====================================

        st.markdown("---")
        st.header("HAZOP PDF Report Generator")

        pdf_buffer = BytesIO()

        doc = SimpleDocTemplate(
            pdf_buffer,
            pagesize=A4,
            rightMargin=2*cm,
            leftMargin=2*cm,
            topMargin=2*cm,
            bottomMargin=2*cm
        )

        styles = getSampleStyleSheet()
        story = []

        story.append(
            Paragraph(
                "HAZOP ANALYSIS REPORT",
                styles["Title"]
            )
        )

        story.append(Spacer(1, 15))

        story.append(
            Paragraph(
                "AI-Assisted HAZOP / HAZAP Research Project",
                styles["Heading2"]
            )
        )

        story.append(Spacer(1, 10))

        story.append(
            Paragraph(
                "Report Date: " + datetime.now().strftime("%Y-%m-%d %H:%M"),
                styles["Normal"]
            )
        )

        story.append(Spacer(1, 20))

        report_data = [
            ["Assessment Item", "Result"],
            ["Equipment", equipment],
            ["Process Parameter", parameter],
            ["Guide Word", guide_word],
            ["Deviation", result["deviation"]],
            ["Severity", str(severity)],
            ["Likelihood", str(likelihood)],
            ["Risk Score", str(risk_score)],
            ["Risk Level", risk_level]
        ]

        report_table = Table(
            report_data,
            colWidths=[7*cm, 9*cm]
        )

        report_table.setStyle(
            TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ("PADDING", (0, 0), (-1, -1), 8),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
            ])
        )

        story.append(report_table)
        story.append(Spacer(1, 20))

        # Causes

        story.append(
            Paragraph("Possible Causes", styles["Heading2"])
        )

        for item in result["causes"]:
            story.append(
                Paragraph("- " + item, styles["Normal"])
            )

        story.append(Spacer(1, 12))

        # Consequences

        story.append(
            Paragraph("Potential Consequences", styles["Heading2"])
        )

        for item in result["consequences"]:
            story.append(
                Paragraph("- " + item, styles["Normal"])
            )

        story.append(Spacer(1, 12))

        # Safeguards

        story.append(
            Paragraph("Existing Safeguards", styles["Heading2"])
        )

        for item in result["safeguards"]:
            story.append(
                Paragraph("- " + item, styles["Normal"])
            )

        story.append(Spacer(1, 12))

        # Recommendations

        story.append(
            Paragraph("Engineering Recommendations", styles["Heading2"])
        )

        for item in result["recommendations"]:
            story.append(
                Paragraph("- " + item, styles["Normal"])
            )

        story.append(Spacer(1, 20))

        # Risk Matrix

        story.append(
            Paragraph("Risk Matrix (5x5)", styles["Heading2"])
        )

        matrix_data = [
            ["Severity / Likelihood", "1", "2", "3", "4", "5"]
        ]

        for s in range(5, 0, -1):

            row = [str(s)]

            for l in range(1, 6):

                score = s * l

                if score <= 4:
                    level = "LOW"
                elif score <= 9:
                    level = "MEDIUM"
                elif score <= 16:
                    level = "HIGH"
                else:
                    level = "EXTREME"

                row.append(f"{score}\n{level}")

            matrix_data.append(row)

        matrix_table = Table(matrix_data)

        matrix_table.setStyle(
            TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("PADDING", (0, 0), (-1, -1), 7)
            ])
        )

        story.append(matrix_table)

        story.append(Spacer(1, 20))

        story.append(
            Paragraph(
                "This report is a preliminary research assessment. "
                "All findings require verification by qualified "
                "process safety engineers.",
                styles["Italic"]
            )
        )

        # Build PDF

        doc.build(story)

        st.download_button(
            label="Download HAZOP Report (PDF)",
            data=pdf_buffer.getvalue(),
            file_name="HAZOP_Analysis_Report.pdf",
            mime="application/pdf",
            key="download_hazop_pdf"
        )

#=====================================
# HAZAP PREDICTION MODULE
# =====================================

elif page == "HAZAP Prediction":

    st.header("HAZAP Predictive Assessment")

    st.info(
        "Research Prototype: Predictive Risk Assessment "
        "for Natural Gas Processing Facilities"
    )

    st.subheader("Gas Compressor Operating Conditions")

    col1, col2 = st.columns(2)

    with col1:
        pressure = st.number_input(
            "Gas Pressure (psi)",
            min_value=0.0,
            value=1500.0
        )

        temperature = st.number_input(
            "Gas Temperature (°C)",
            value=75.0
        )

    with col2:
        flow_rate = st.number_input(
            "Gas Flow Rate (MMSCFD)",
            min_value=0.0,
            value=20.0
        )

        vibration = st.number_input(
            "Compressor Vibration (mm/s)",
            min_value=0.0,
            value=4.0
        )

    # Save operating conditions
    st.session_state["pressure"] = pressure
    st.session_state["temperature"] = temperature
    st.session_state["flow_rate"] = flow_rate
    st.session_state["vibration"] = vibration

    st.markdown("---")

    if st.button("Run Predictive Assessment"):

        risk_score = 0

        if pressure > 2000:
            risk_score += 2

        if temperature > 90:
            risk_score += 2

        if flow_rate < 10:
            risk_score += 2

        if vibration > 7.1:
            risk_score += 3

        st.subheader("Predictive Assessment Results")

        if risk_score == 0:
            st.success("NORMAL OPERATION")

        elif risk_score <= 3:
            st.warning("MODERATE WARNING")

        elif risk_score <= 5:
            st.warning("HIGH RISK")

        else:
            st.error("CRITICAL RISK")

        st.metric("Predictive Risk Score", risk_score)

        st.write("### Recommended Actions")

        if vibration > 7.1:
            st.write("- Inspect compressor vibration and bearings.")

        if temperature > 90:
            st.write("- Inspect compressor cooling system.")

        if pressure > 2000:
            st.write("- Investigate high discharge pressure.")

        if flow_rate < 10:
            st.write("- Investigate low gas flow rate.")

        if risk_score == 0:
            st.write("- Continue routine operational monitoring.")

        st.caption(
            "Note: Preliminary research rules only. "
            "Thresholds are illustrative and must be validated "
            "against equipment datasheets and engineering standards."
        )



    # =====================================
    # AI ANOMALY DETECTION
    # =====================================

    st.markdown("---")

    st.header("AI-Based Anomaly Detection")

    st.info(
        "Isolation Forest Machine Learning Model"
    )

    if st.button("Run AI Anomaly Detection"):

        input_data = pd.DataFrame(
            [[pressure, temperature, flow_rate, vibration]],
            columns=[
                "Pressure",
                "Temperature",
                "Flow_Rate",
                "Vibration"
            ]
        )

        prediction = anomaly_model.predict(input_data)

        anomaly_score = anomaly_model.decision_function(input_data)[0]

        st.subheader("AI Analysis Results")

        if prediction[0] == 1:

            st.success("NORMAL OPERATING PATTERN")

            st.write(
                "The AI model identified the operating "
                "conditions as normal."
            )

        else:

            st.error("ANOMALY DETECTED")

            st.write(
                "The AI model detected an unusual "
                "operating pattern."
            )

        st.metric(
            "Anomaly Detection Score",
            round(float(anomaly_score), 4)
        )




        # =====================================
        # EARLY WARNING SYSTEM
        # =====================================

        st.markdown("---")

        st.header("Early Warning System")

        if prediction[0] == -1:

            st.error("EARLY WARNING: ABNORMAL CONDITION DETECTED")

            st.warning(
                "The system detected an unusual operating pattern. "
                "Engineering inspection is recommended."
            )

        else:

            st.success("SYSTEM STATUS: NORMAL")

            st.info(
                "No anomaly was detected by the AI model."
            )
        st.caption(
            "Research prototype. AI anomaly detection "
            "does not confirm equipment failure."
        )



# =====================================
# AI RISK ASSESSMENT MODULE
# =====================================

elif page == "AI Risk Assessment":

    pressure = st.session_state.get("pressure", 1500.0)
    temperature = st.session_state.get("temperature", 75.0)
    flow_rate = st.session_state.get("flow_rate", 20.0)
    vibration = st.session_state.get("vibration", 4.0)
    st.header("Intelligent Integrated Risk Assessment")

    st.info(
        "Integrated analysis combining rule-based assessment "
        "and AI anomaly detection."
    )

    st.subheader("Gas Compressor Risk Evaluation")

    # Rule-Based Risk Assessment
    rule_score = 0

    if pressure > 2000:
        rule_score += 2

    if temperature > 90:
        rule_score += 2

    if flow_rate < 10:
        rule_score += 2

    if vibration > 7.1:
        rule_score += 3

    # AI Anomaly Detection
    input_data = pd.DataFrame(
        [[pressure, temperature, flow_rate, vibration]],
        columns=[
            "Pressure",
            "Temperature",
            "Flow_Rate",
            "Vibration"
        ]
    )

    ai_prediction = anomaly_model.predict(input_data)[0]

    # Integrated Risk Assessment
    if ai_prediction == -1 and rule_score >= 6:

        integrated_status = "CRITICAL RISK"

    elif ai_prediction == -1 or rule_score >= 4:

        integrated_status = "HIGH RISK"

    elif rule_score > 0:

        integrated_status = "MODERATE RISK"

    else:

        integrated_status = "NORMAL OPERATION"

    st.markdown("---")

    st.subheader("Assessment Results")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Rule-Based Risk Score",
            rule_score
        )

    with col2:

        st.metric(
            "AI Detection",
            "ANOMALY" if ai_prediction == -1 else "NORMAL"
        )

    st.markdown("---")

    st.subheader("Integrated Risk Classification")

    if integrated_status == "CRITICAL RISK":

        st.error(integrated_status)

    elif integrated_status == "HIGH RISK":

        st.error(integrated_status)

    elif integrated_status == "MODERATE RISK":

        st.warning(integrated_status)

    else:

        st.success(integrated_status)

    st.caption(
        "Research prototype. Integrated classification rules "
        "are illustrative and require engineering validation. "
        "This system does not replace industrial safety systems."
    )


# =====================================
# DYNAMIC RISK MONITORING MODULE
# =====================================

elif page == "Dynamic Risk Monitoring":

    st.header("Dynamic Risk Monitoring")

    st.subheader("Gas Compressor Live Monitoring")

    st.info(
        "Simulated operating data for research purposes. "
        "Not connected to real industrial equipment."
    )
    # Simulated operating values

    # Simulated operating values

    if "pressure_value" not in st.session_state:
        st.session_state.pressure_value = 1500
        st.session_state.temperature_value = 75
        st.session_state.flow_value = 20
        st.session_state.vibration_value = 4

    if st.button("Refresh Live Data"):

        st.session_state.pressure_value = random.uniform(1400, 2300)
        st.session_state.temperature_value = random.uniform(65, 110)
        st.session_state.flow_value = random.uniform(5, 30)
        st.session_state.vibration_value = random.uniform(3, 10)

    pressure_value = st.session_state.pressure_value
    temperature_value = st.session_state.temperature_value
    flow_value = st.session_state.flow_value
    vibration_value = st.session_state.vibration_value

    st.markdown("---")

    st.subheader("Industrial Operating Gauges")

    col1, col2 = st.columns(2)

    with col1:

        fig_pressure = go.Figure(go.Indicator(
            mode="gauge+number",
            value=pressure_value,
            title={"text": "Gas Pressure (PSI)"},
            gauge={"axis": {"range": [0, 3000]}}
        ))

        st.plotly_chart(fig_pressure, use_container_width=True)

        fig_temperature = go.Figure(go.Indicator(
            mode="gauge+number",
            value=temperature_value,
            title={"text": "Gas Temperature (°C)"},
            gauge={"axis": {"range": [0, 150]}}
        ))

        st.plotly_chart(fig_temperature, use_container_width=True)

    with col2:

        fig_flow = go.Figure(go.Indicator(
            mode="gauge+number",
            value=flow_value,
            title={"text": "Gas Flow Rate (MMSCFD)"},
            gauge={"axis": {"range": [0, 50]}}
        ))

        st.plotly_chart(fig_flow, use_container_width=True)

        fig_vibration = go.Figure(go.Indicator(
            mode="gauge+number",
            value=vibration_value,
            title={"text": "Compressor Vibration (mm/s)"},
            gauge={"axis": {"range": [0, 15]}}
        ))

        st.plotly_chart(fig_vibration, use_container_width=True)



    # =====================================
    # OPERATING STATUS INDICATORS
    # =====================================

    st.markdown("---")

    st.subheader("Equipment Operating Status")

    status_col1, status_col2, status_col3, status_col4 = st.columns(4)

    with status_col1:

        if pressure_value > 2000:
            st.error("PRESSURE: HIGH")
        else:
            st.success("PRESSURE: NORMAL")

    with status_col2:

        if temperature_value > 90:
            st.error("TEMPERATURE: HIGH")
        else:
            st.success("TEMPERATURE: NORMAL")

    with status_col3:

        if flow_value < 10:
            st.warning("FLOW: LOW")
        else:
            st.success("FLOW: NORMAL")

    with status_col4:

        if vibration_value > 7.1:
            st.error("VIBRATION: HIGH")
        else:
            st.success("VIBRATION: NORMAL")


    # =====================================
    # LIVE DATA HISTORY
    # =====================================

    if "monitoring_history" not in st.session_state:

        st.session_state.monitoring_history = []

    if st.button("Record Current Readings"):

        st.session_state.monitoring_history.append({
            "Pressure": pressure_value,
            "Temperature": temperature_value,
            "Flow Rate": flow_value,
            "Vibration": vibration_value
        })

        st.session_state.monitoring_history = (
            st.session_state.monitoring_history[-20:]
        )

    st.subheader("Operating Data History")


    if st.session_state.monitoring_history:

        history_df = pd.DataFrame(
            st.session_state.monitoring_history
        )

        st.dataframe(history_df, use_container_width=True)

        # Historical Trend Chart

        st.subheader("Historical Operating Trends")

        fig_history = go.Figure()

        fig_history.add_trace(go.Scatter(
            y=history_df["Pressure"],
            mode="lines+markers",
            name="Pressure (PSI)"
        ))

        fig_history.add_trace(go.Scatter(
            y=history_df["Temperature"],
            mode="lines+markers",
            name="Temperature (°C)",
            yaxis="y2"
        ))

        fig_history.update_layout(
            title="Gas Compressor Historical Trends",
            xaxis_title="Recorded Readings",
            yaxis=dict(title="Pressure (PSI)"),
            yaxis2=dict(
                title="Temperature (°C)",
                overlaying="y",
                side="right"
            ),
            template="plotly_white"
        )

        st.plotly_chart(
            fig_history,
            use_container_width=True
        )


        # =====================================
        # VIBRATION TREND ANALYSIS
        # =====================================

        st.markdown("---")

        st.subheader("Compressor Vibration Analysis")

        fig_vibration_history = go.Figure()

        fig_vibration_history.add_trace(go.Scatter(
            y=history_df["Vibration"],
            mode="lines+markers",
            name="Vibration (mm/s)"
        ))

        fig_vibration_history.add_hline(
            y=7.1,
            line_dash="dash",
            annotation_text="Illustrative Warning Threshold"
        )

        fig_vibration_history.update_layout(
            title="Historical Compressor Vibration",
            xaxis_title="Recorded Readings",
            yaxis_title="Vibration (mm/s)",
            template="plotly_white"
        )

        st.plotly_chart(
            fig_vibration_history,
            use_container_width=True
        )

    else:

        st.info("No historical readings recorded yet.")


    # =====================================
    # OVERALL EQUIPMENT RISK STATUS
    # =====================================

    st.markdown("---")

    st.subheader("Overall Equipment Risk Status")

    risk_points = 0

    if pressure_value > 2000:
        risk_points += 2

    if temperature_value > 90:
        risk_points += 2

    if flow_value < 10:
        risk_points += 2

    if vibration_value > 7.1:
        risk_points += 3

    if risk_points >= 6:

        st.error("CRITICAL RISK")

    elif risk_points >= 4:

        st.error("HIGH RISK")

    elif risk_points > 0:

        st.warning("MODERATE RISK")

    else:

        st.success("NORMAL OPERATION")

    st.metric("Overall Risk Score", risk_points)


    # =====================================
    # ALARM HISTORY SYSTEM
    # =====================================

    st.markdown("---")

    st.subheader("Industrial Alarm History")

    if "alarm_history" not in st.session_state:
        st.session_state.alarm_history = []

    # =====================================
    # AI ANOMALY MONITORING
    # =====================================

    st.markdown("---")

    st.subheader("AI-Based Alarm Detection")

    ai_input = pd.DataFrame(
        [[pressure_value, temperature_value, flow_value, vibration_value]],
        columns=[
            "Pressure",
            "Temperature",
            "Flow_Rate",
            "Vibration"
        ]
    )

    ai_prediction = anomaly_model.predict(ai_input)[0]

    ai_score = anomaly_model.decision_function(ai_input)[0]

    col1, col2 = st.columns(2)

    with col1:

        if ai_prediction == -1:
            st.error("AI STATUS: ANOMALY DETECTED")
        else:
            st.success("AI STATUS: NORMAL")

    with col2:

        st.metric(
            "AI Anomaly Score",
            round(float(ai_score), 4)
        )


    if st.button("Record Current Alarms"):

        current_time = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        if pressure_value > 2000:
            st.session_state.alarm_history.append({
                "Time": current_time,
                "Parameter": "Pressure",
                "Value": round(pressure_value, 2),
                "Severity": "HIGH"
            })

        # AI Anomaly Alarm

        if ai_prediction == -1:

            st.session_state.alarm_history.append({
                "Time": current_time,
                "Parameter": "AI Anomaly",
                "Value": round(float(ai_score), 4),
                "Severity": "HIGH"
            })


        if temperature_value > 90:
            st.session_state.alarm_history.append({
                "Time": current_time,
                "Parameter": "Temperature",
                "Value": round(temperature_value, 2),
                "Severity": "HIGH"
            })

        if flow_value < 10:
            st.session_state.alarm_history.append({
                "Time": current_time,
                "Parameter": "Flow Rate",
                "Value": round(flow_value, 2),
                "Severity": "WARNING"
            })

        if vibration_value > 7.1:
            st.session_state.alarm_history.append({
                "Time": current_time,
                "Parameter": "Vibration",
                "Value": round(vibration_value, 2),
                "Severity": "HIGH"
            })

        st.session_state.alarm_history = (
            st.session_state.alarm_history[-50:]
        )

    if st.session_state.alarm_history:

        alarm_df = pd.DataFrame(
            st.session_state.alarm_history
        )

        st.dataframe(
            alarm_df,
            use_container_width=True
        )


        # =====================================
        # ALARM STATISTICS
        # =====================================

        st.markdown("---")

        st.subheader("Alarm Statistics")

        total_alarms = len(alarm_df)

        pressure_alarms = len(
            alarm_df[alarm_df["Parameter"] == "Pressure"]
        )

        temperature_alarms = len(
            alarm_df[alarm_df["Parameter"] == "Temperature"]
        )

        flow_alarms = len(
            alarm_df[alarm_df["Parameter"] == "Flow Rate"]
        )

        vibration_alarms = len(
            alarm_df[alarm_df["Parameter"] == "Vibration"]
        )

        c1, c2, c3, c4, c5 = st.columns(5)

        c1.metric("Total Alarms", total_alarms)
        c2.metric("Pressure", pressure_alarms)
        c3.metric("Temperature", temperature_alarms)
        c4.metric("Flow Rate", flow_alarms)
        c5.metric("Vibration", vibration_alarms)


        # =====================================
        # ALARM PRIORITY DISTRIBUTION
        # =====================================

        st.markdown("---")

        st.subheader("Alarm Priority Distribution")

        high_alarms = len(
            alarm_df[alarm_df["Severity"] == "HIGH"]
        )

        warning_alarms = len(
            alarm_df[alarm_df["Severity"] == "WARNING"]
        )

        priority_col1, priority_col2 = st.columns(2)

        priority_col1.metric(
            "High Priority Alarms",
            high_alarms
        )

        priority_col2.metric(
            "Warning Alarms",
            warning_alarms
        )


        # =====================================
        # EXPORT ALARM HISTORY
        # =====================================

        st.markdown("---")

        st.subheader("Export Alarm Records")

        alarm_csv = alarm_df.to_csv(
            index=False
        ).encode("utf-8-sig")

        st.download_button(
            label="Download Alarm History (CSV)",
            data=alarm_csv,
            file_name="MAL_HAZAP_Alarm_History.csv",
            mime="text/csv",
            key="download_alarm_history"
        )


    else:

        st.info("No alarms have been recorded.")



# =====================================
# SYSTEM SETTINGS
# =====================================

elif page == "System Settings":

    st.header("System Settings")

    st.write("Project: AI-HAZOP / HAZAP")
    st.write("Equipment: Gas Compressor")
    st.write("Development: Python + Streamlit")
    st.write("Data Source: Simulated Data")


# =====================================                        
# FOOTER
# =====================================

st.markdown("---")

st.caption(
    "AI-HAZOP / HAZAP | Research Prototype | Version 1.0"
)
