import streamlit as st
import pandas as pd
import joblib

from pathlib import Path
from io import BytesIO
from datetime import datetime
import random

from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle,
    Paragraph,
    Spacer
)

from reportlab.lib import colors
from reportlab.lib.styles import (
    getSampleStyleSheet,
    ParagraphStyle
)

from reportlab.lib.enums import TA_CENTER

from reportlab.lib.pagesizes import A4

# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="HealthGuardian AI",
    page_icon="🩺",
    layout="wide"
)

# ==========================================================
# LOAD CUSTOM CSS
# ==========================================================

css_path = Path("assets/css/styles.css")

if css_path.exists():
    with open(css_path, "r", encoding="utf-8") as css:
        st.markdown(
            f"<style>{css.read()}</style>",
            unsafe_allow_html=True
        )

# ==========================================================
# LOAD MODEL & PREPROCESSOR
# ==========================================================

@st.cache_resource
def load_artifacts():

    model = joblib.load("diabetes_model.pkl")

    preprocessor = joblib.load("preprocessor.pkl")

    return model, preprocessor


model, preprocessor = load_artifacts()

# ==========================================================
# HERO SECTION
# ==========================================================

st.markdown(
"""
<div class="hero">

<h1>HealthGuardian AI</h1>

<p>
Machine Learning Based Diabetes Risk Assessment
&
Personalized Health Recommendation System
</p>

<p>
This application predicts the likelihood of diabetes
using patient health information and provides
personalized recommendations based on the prediction.
</p>

</div>
""",
unsafe_allow_html=True
)

# ==========================================================
# PARAMETER GUIDE
# ==========================================================

with st.expander("Parameter Guide"):

    st.markdown("""

| Parameter | Description |
|-----------|-------------|
| Gender | Male / Female |
| Age | Age in Years |
| Hypertension | 0 = No, 1 = Yes |
| Heart Disease | 0 = No, 1 = Yes |
| Smoking History | Patient Smoking Status |
| BMI | Body Mass Index |
| HbA1c Level | Average Blood Sugar |
| Blood Glucose | Blood Glucose Level |

""")

# ==========================================================
# PATIENT INFORMATION
# ==========================================================

st.markdown(
"""
<div class="card">

<div class="card-title">

Patient Information

</div>
""",
unsafe_allow_html=True
)

left, right = st.columns(2)

# ==========================================================
# LEFT COLUMN
# ==========================================================

with left:

    gender = st.selectbox(
        "Gender",
        [
            "Male",
            "Female"
        ]
    )

    age = st.number_input(
        "Age",
        min_value=1,
        max_value=120,
        value=25
    )

    hypertension = st.selectbox(
        "Hypertension",
        [0, 1],
        format_func=lambda x: "Yes" if x else "No"
    )

    heart_disease = st.selectbox(
        "Heart Disease",
        [0, 1],
        format_func=lambda x: "Yes" if x else "No"
    )

# ==========================================================
# RIGHT COLUMN
# ==========================================================

with right:

    smoking_history = st.selectbox(
        "Smoking History",
        [
            "never",
            "former",
            "current",
            "not current",
            "ever",
            "No Info"
        ]
    )

    bmi = st.number_input(
        "BMI",
        min_value=10.0,
        max_value=70.0,
        value=24.5,
        step=0.1
    )

    hba1c = st.number_input(
        "HbA1c Level",
        min_value=3.0,
        max_value=15.0,
        value=5.5,
        step=0.1
    )

    blood_glucose = st.number_input(
        "Blood Glucose Level",
        min_value=50,
        max_value=400,
        value=100
    )

st.markdown("</div>", unsafe_allow_html=True)

# ==========================================================
# PREDICT BUTTON
# ==========================================================

submitted = st.button(
    "Predict Diabetes Risk",
    use_container_width=True
)

# ==========================================================
# VALIDATION & PREDICTION
# ==========================================================

if submitted:

    if bmi <= 0 or hba1c <= 0 or blood_glucose <= 0:

        st.error("Please enter valid patient details.")

    else:

        # --------------------------------------------------
        # CREATE INPUT DATAFRAME
        # --------------------------------------------------

        patient_data = pd.DataFrame({

            "gender": [gender],
            "age": [age],
            "hypertension": [hypertension],
            "heart_disease": [heart_disease],
            "smoking_history": [smoking_history],
            "bmi": [bmi],
            "HbA1c_level": [hba1c],
            "blood_glucose_level": [blood_glucose]

        })

        # --------------------------------------------------
        # PREPROCESS INPUT
        # --------------------------------------------------

        transformed_data = preprocessor.transform(patient_data)

        # --------------------------------------------------
        # MODEL PREDICTION
        # --------------------------------------------------

        prediction = model.predict(transformed_data)[0]

        probability = model.predict_proba(
            transformed_data
        )[0][1] * 100

        # --------------------------------------------------
        # STATUS
        # --------------------------------------------------

        if prediction == 1:

            status = "Diabetic"

        else:

            status = "Non-Diabetic"

        # --------------------------------------------------
        # RISK LEVEL
        # --------------------------------------------------

        if probability < 30:

            risk_level = "Low Risk"

            risk_color = "metric-green"

        elif probability < 70:

            risk_level = "Moderate Risk"

            risk_color = "metric-orange"

        else:

            risk_level = "High Risk"

            risk_color = "metric-red"

                # ==========================================================
        # RESULT DASHBOARD
        # ==========================================================

        st.markdown("---")

        st.subheader("Prediction Dashboard")

        col1, col2, col3 = st.columns(3)

        with col1:

            with st.container(border=True):

                st.metric(
                    label="Prediction",
                    value=status
                )

                if prediction == 1:
                    st.error("Positive")
                else:
                    st.success("Negative")

        with col2:

            with st.container(border=True):

                st.metric(
                    label="Probability",
                    value=f"{probability:.2f}%"
                )

                st.progress(probability / 100)

        with col3:

            with st.container(border=True):

                st.metric(
                    label="Risk Level",
                    value=risk_level
                )

                if probability < 30:

                    st.success("Healthy")

                elif probability < 70:

                    st.warning("Needs Attention")

                else:

                    st.error("Consult Doctor")

        # ==========================================================
        # RISK METER
        # ==========================================================

        st.markdown("---")

        st.subheader("Diabetes Risk Meter")

        st.progress(probability / 100)

        if probability < 30:

            st.success(
                "Your estimated diabetes risk is currently low."
            )

        elif probability < 70:

            st.warning(
                "Your diabetes risk is moderate. Lifestyle improvements are recommended."
            )

        else:

            st.error(
                "High diabetes risk detected. Please consult a healthcare professional."
            )

                    # ==========================================================
        # PATIENT SUMMARY
        # ==========================================================

        st.markdown("---")

        st.subheader("Patient Summary")

        summary_left, summary_right = st.columns(2)

        with summary_left:

            st.markdown(f"""
            <div class="summary-box">

            <h3>Personal Details</h3>

            <p><b>Gender:</b> {gender}</p>

            <p><b>Age:</b> {age} Years</p>

            <p><b>Smoking History:</b> {smoking_history.title()}</p>

            <p><b>BMI:</b> {bmi}</p>

            </div>
            """, unsafe_allow_html=True)

        with summary_right:

            st.markdown(f"""
            <div class="summary-box">

            <h3>Medical Information</h3>

            <p><b>Hypertension:</b> {"Yes" if hypertension else "No"}</p>

            <p><b>Heart Disease:</b> {"Yes" if heart_disease else "No"}</p>

            <p><b>HbA1c Level:</b> {hba1c}%</p>

            <p><b>Blood Glucose:</b> {blood_glucose} mg/dL</p>

            </div>
            """, unsafe_allow_html=True)

        # ==========================================================
        # PERSONALIZED RECOMMENDATIONS
        # ==========================================================

        st.markdown("---")

        st.subheader("Personalized Health Recommendations")

        if probability < 30:

            recommendations = [

                "Maintain a balanced and nutritious diet.",

                "Exercise for at least 30 minutes daily.",

                "Drink sufficient water throughout the day.",

                "Maintain a healthy body weight.",

                "Schedule routine medical check-ups."

            ]

        elif probability < 70:

            recommendations = [

                "Reduce sugar and processed food intake.",

                "Increase daily physical activity.",

                "Monitor your blood glucose regularly.",

                "Maintain a healthy BMI.",

                "Consult your physician if symptoms develop."

            ]

        else:

            recommendations = [

                "Consult a diabetologist immediately.",

                "Get HbA1c and fasting blood sugar tests.",

                "Follow a medically supervised diet plan.",

                "Exercise only after consulting your doctor.",

                "Monitor blood glucose levels frequently.",

                "Take medications strictly as prescribed."

            ]

        st.markdown(
            '<div class="recommend-box">',
            unsafe_allow_html=True
        )

        for recommendation in recommendations:

            st.markdown(f"• {recommendation}")

        st.markdown(
            "</div>",
            unsafe_allow_html=True
        )

        # ==========================================================
        # NEXT STEPS
        # ==========================================================

        st.markdown("---")

        st.subheader("Suggested Next Steps")

        if probability < 30:

            st.success(
                "Your current health indicators suggest a low diabetes risk. Continue following a healthy lifestyle and schedule regular preventive health check-ups."
            )

        elif probability < 70:

            st.warning(
                "Your assessment indicates a moderate diabetes risk. Consider improving your lifestyle habits and consult a healthcare professional if required."
            )

        else:

            st.error(
                "Your assessment indicates a high diabetes risk. Please consult a qualified healthcare professional as soon as possible for further evaluation and diagnosis."
            )

                    # ==========================================================
        # PDF REPORT GENERATION
        # ==========================================================

        buffer = BytesIO()

        doc = SimpleDocTemplate(
            buffer,
            pagesize=A4,
            leftMargin=30,
            rightMargin=30,
            topMargin=25,
            bottomMargin=25
        )

        styles = getSampleStyleSheet()

        title_style = ParagraphStyle(
            "TitleStyle",
            parent=styles["Title"],
            fontName="Helvetica-Bold",
            fontSize=20,
            alignment=TA_CENTER,
            textColor=colors.white,
            spaceAfter=0
        )

        heading_style = ParagraphStyle(
            "HeadingStyle",
            parent=styles["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=13,
            textColor=colors.HexColor("#0F4C81"),
            spaceBefore=4,
            spaceAfter=4
        )

        normal_style = ParagraphStyle(
            "NormalStyle",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=9,
            leading=13
        )

        story = []

        report_id = f"HG-{random.randint(1000,9999)}"

        generated_on = datetime.now().strftime("%d %b %Y | %I:%M %p")

                # ==========================================================
        # HEADER
        # ==========================================================

        header = Table(
            [
                [
                    Paragraph(
                        """
                        <para align="center">
                        <font color="white" size="20">
                        <b>HealthGuardian AI</b>
                        </font><br/>
                        <font color="white" size="11">
                        Diabetes Risk Assessment Report
                        </font>
                        </para>
                        """,
                        title_style
                    )
                ]
            ],
            colWidths=[535]
        )

        header.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#0F4C81")),
                    ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                    ("TOPPADDING", (0, 0), (-1, -1), 14),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 14),
                ]
            )
        )

        story.append(header)
        story.append(Spacer(1, 8))

        # ==========================================================
        # REPORT DETAILS
        # ==========================================================

        report_table = Table(
            [
                ["Report ID", report_id],
                ["Generated On", generated_on],
                ["Prediction", status],
                ["Risk Level", risk_level]
            ],
            colWidths=[150, 385]
        )

        report_table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#EAF4FF")),
                    ("BACKGROUND", (1, 0), (1, -1), colors.white),

                    ("TEXTCOLOR", (0, 0), (0, -1), colors.HexColor("#0F4C81")),
                    ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),

                    ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#D6E3F3")),

                    ("TOPPADDING", (0, 0), (-1, -1), 5),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),

                    ("LEFTPADDING", (0, 0), (-1, -1), 8),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ]
            )
        )

        story.append(report_table)

        story.append(Spacer(1, 8))

                # ==========================================================
        # PATIENT INFORMATION
        # ==========================================================

        story.append(
            Paragraph(
                "Patient Information",
                heading_style
            )
        )

        patient_table = Table(
            [
                ["Gender", gender, "Age", f"{age} Years"],
                ["Smoking", smoking_history.title(), "BMI", f"{bmi:.1f}"],
                ["Hypertension", "Yes" if hypertension else "No",
                 "Heart Disease", "Yes" if heart_disease else "No"],
                ["HbA1c", f"{hba1c:.1f} %",
                 "Blood Glucose", f"{blood_glucose} mg/dL"],
            ],
            colWidths=[90, 175, 90, 180]
        )

        patient_table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#F3F8FD")),
                    ("BACKGROUND", (2, 0), (2, -1), colors.HexColor("#F3F8FD")),

                    ("TEXTCOLOR", (0, 0), (0, -1), colors.HexColor("#0F4C81")),
                    ("TEXTCOLOR", (2, 0), (2, -1), colors.HexColor("#0F4C81")),

                    ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
                    ("FONTNAME", (2, 0), (2, -1), "Helvetica-Bold"),

                    ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#D6E3F3")),

                    ("TOPPADDING", (0, 0), (-1, -1), 5),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),

                    ("LEFTPADDING", (0, 0), (-1, -1), 8),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ]
            )
        )

        story.append(patient_table)

        story.append(Spacer(1, 8))

        # ==========================================================
        # ASSESSMENT SUMMARY
        # ==========================================================

        story.append(
            Paragraph(
                "Assessment Summary",
                heading_style
            )
        )

        if probability < 30:
            risk_bg = colors.HexColor("#D4EDDA")
            risk_color = colors.HexColor("#155724")

        elif probability < 70:
            risk_bg = colors.HexColor("#FFF3CD")
            risk_color = colors.HexColor("#856404")

        else:
            risk_bg = colors.HexColor("#F8D7DA")
            risk_color = colors.HexColor("#721C24")

        assessment_table = Table(
            [
                ["Prediction", status],
                ["Risk Level", risk_level],
                ["Probability", f"{probability:.2f}%"]
            ],
            colWidths=[150, 385]
        )

        assessment_table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#EAF4FF")),
                    ("BACKGROUND", (1, 0), (1, -1), risk_bg),

                    ("TEXTCOLOR", (0, 0), (0, -1), colors.HexColor("#0F4C81")),
                    ("TEXTCOLOR", (1, 0), (1, -1), risk_color),

                    ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
                    ("FONTNAME", (1, 0), (1, -1), "Helvetica-Bold"),

                    ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#D6E3F3")),

                    ("TOPPADDING", (0, 0), (-1, -1), 5),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),

                    ("LEFTPADDING", (0, 0), (-1, -1), 8),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ]
            )
        )

        story.append(assessment_table)

        story.append(Spacer(1, 8))

                # ==========================================================
        # CLINICAL INTERPRETATION
        # ==========================================================

        story.append(
            Paragraph(
                "Clinical Interpretation",
                heading_style
            )
        )

        if probability < 30:
            interpretation = (
                "The assessment indicates a <b>low likelihood</b> of diabetes "
                "based on the provided health information. Maintaining a healthy "
                "lifestyle and regular health check-ups is recommended."
            )

        elif probability < 70:
            interpretation = (
                "The assessment indicates a <b>moderate likelihood</b> of diabetes. "
                "Lifestyle modifications, routine monitoring and consultation with "
                "a healthcare professional are advisable."
            )

        else:
            interpretation = (
                "The assessment indicates a <b>high likelihood</b> of diabetes. "
                "It is strongly recommended to consult a qualified healthcare "
                "professional for further diagnostic evaluation."
            )

        story.append(
            Paragraph(
                interpretation,
                normal_style
            )
        )

        story.append(Spacer(1, 8))

        # ==========================================================
        # RECOMMENDATIONS
        # ==========================================================

        story.append(
            Paragraph(
                "Recommendations",
                heading_style
            )
        )

        recommendation_text = f"""
• Maintain a balanced and nutritious diet.<br/>
• Exercise for at least 30 minutes on most days.<br/>
• Monitor blood glucose regularly if advised.<br/>
• Maintain a healthy body weight.<br/>
• Stay hydrated and ensure adequate sleep.<br/>
• {"Consult a healthcare professional immediately for further evaluation."
if probability >= 70
else "Continue regular preventive health check-ups."}
"""

        story.append(
            Paragraph(
                recommendation_text,
                normal_style
            )
        )

        story.append(Spacer(1, 8))

        # ==========================================================
        # DISCLAIMER
        # ==========================================================

        disclaimer = Table(
            [[
                Paragraph(
                    "<b>Disclaimer:</b> This report is generated using a machine learning model "
                    "and is intended solely for educational purposes. It should not be considered "
                    "a substitute for professional medical diagnosis or treatment.",
                    ParagraphStyle(
                        "Disclaimer",
                        parent=normal_style,
                        fontSize=8,
                        leading=10,
                        textColor=colors.HexColor("#555555")
                    )
                )
            ]],
            colWidths=[535]
        )

        disclaimer.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F8F9FA")),
                    ("BOX", (0, 0), (-1, -1), 0.5, colors.grey),
                    ("LEFTPADDING", (0, 0), (-1, -1), 8),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                    ("TOPPADDING", (0, 0), (-1, -1), 6),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ]
            )
        )

        story.append(disclaimer)

        story.append(Spacer(1, 10))

        # ==========================================================
        # FOOTER
        # ==========================================================

        story.append(
            Paragraph(
                "<para align='center'><font size='8' color='grey'>"
                "Generated by <b>HealthGuardian AI</b> | Developed by <b>Tania</b><br/>"
                "© 2026 HealthGuardian AI. All Rights Reserved."
                "</font></para>",
                styles["Normal"]
            )
        )

        # ==========================================================
        # BUILD PDF
        # ==========================================================

        doc.build(story)

        pdf = buffer.getvalue()
        buffer.close()

        st.download_button(
            label="📄 Download PDF Report",
            data=pdf,
            file_name=f"HealthGuardian_Report_{report_id}.pdf",
            mime="application/pdf",
            use_container_width=True
        )
            

# ==========================================================
# MEDICAL DISCLAIMER (WEB PAGE)
# ==========================================================
st.markdown("---")

st.markdown(
"""
<div class="disclaimer">

<h3>Medical Disclaimer</h3>

<p>
This application provides an estimated diabetes risk using
Machine Learning. The results are intended solely for
educational purposes and should not replace professional
medical advice, diagnosis, or treatment.
Always consult a qualified healthcare professional for
accurate medical guidance.
</p>

</div>
""",
unsafe_allow_html=True
)

# ==========================================================
# FOOTER (WEB PAGE)
# ==========================================================

st.markdown(
"""
<div class="footer">

<b>HealthGuardian AI</b><br><br>

Developed by <b>Tania</b><br>

B.Tech Computer Science & Engineering<br>

Guru Nanak Dev Engineering College, Ludhiana<br><br>

© 2026 HealthGuardian AI. All Rights Reserved.

</div>
""",
unsafe_allow_html=True
)