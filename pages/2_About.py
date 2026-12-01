import streamlit as st
from pathlib import Path

# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title="About | HealthGuardian AI",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================================
# LOAD CSS
# ==========================================================

def load_css():

    css_path = Path("assets/css/styles.css")

    if css_path.exists():

        with open(css_path, "r", encoding="utf-8") as f:

            st.markdown(
                f"<style>{f.read()}</style>",
                unsafe_allow_html=True
            )

load_css()

# ==========================================================
# SIDEBAR
# ==========================================================

with st.sidebar:

    st.title("HealthGuardian AI")

    st.divider()

    st.page_link(
        "app.py",
        label="Home"
    )

    st.page_link(
        "pages/1_Assessment.py",
        label="Assessment"
    )

    st.page_link(
        "pages/2_About.py",
        label="About"
    )

# ==========================================================
# PAGE TITLE
# ==========================================================

st.title("About HealthGuardian AI")

st.write(
    """
Learn more about the project, its objectives,
the machine learning model, dataset, and the
technology used to develop HealthGuardian AI.
"""
)

st.divider()

# ==========================================================
# PROJECT OVERVIEW
# ==========================================================

st.header("Project Overview")

st.write(
    """
HealthGuardian AI is a machine learning-based healthcare
application developed to assist in the early assessment
of diabetes risk.

The system analyzes patient health information and
predicts whether an individual is likely to have
diabetes. Based on the prediction, it also provides
personalized health recommendations and generates
a downloadable PDF report.

The primary goal of the project is to demonstrate
how Artificial Intelligence can support preventive
healthcare by providing quick, accessible and
data-driven insights.
"""
)

st.divider()

# ==========================================================
# PROJECT OBJECTIVES
# ==========================================================

st.header("Project Objectives")

col1, col2 = st.columns(2)

with col1:

    with st.container(border=True):

        st.subheader("Early Risk Assessment")

        st.write(
            """
Help users identify the possibility of diabetes
at an early stage using machine learning.
"""
        )

    with st.container(border=True):

        st.subheader("Health Awareness")

        st.write(
            """
Encourage users to understand their health
status and adopt healthier lifestyle choices.
"""
        )

with col2:

    with st.container(border=True):

        st.subheader("Reliable Prediction")

        st.write(
            """
Provide fast and accurate diabetes risk
prediction using a trained AI model.
"""
        )

    with st.container(border=True):

        st.subheader("User-Friendly Experience")

        st.write(
            """
Offer a simple interface with clear results,
recommendations and downloadable reports.
"""
        )

st.divider()

# ==========================================================
# SYSTEM FEATURES
# ==========================================================

st.header("System Features")

feature1, feature2 = st.columns(2)

with feature1:

    with st.container(border=True):

        st.subheader("Diabetes Risk Assessment")

        st.write(
            """
Predicts the likelihood of diabetes using patient
health information through a trained machine
learning model.
"""
        )

    with st.container(border=True):

        st.subheader("Personalized Recommendations")

        st.write(
            """
Provides health recommendations based on the
prediction outcome to encourage healthier
lifestyle choices.
"""
        )

with feature2:

    with st.container(border=True):

        st.subheader("Interactive User Interface")

        st.write(
            """
Simple and intuitive interface designed for
easy data entry and quick prediction results.
"""
        )

    with st.container(border=True):

        st.subheader("Downloadable PDF Report")

        st.write(
            """
Generates a professional report containing
prediction results and health recommendations
for future reference.
"""
        )

st.divider()

# ==========================================================
# DATASET INFORMATION
# ==========================================================

st.header("Dataset Information")

st.write(
    """
The application is trained using a healthcare dataset
containing patient information related to diabetes risk.
The data was cleaned, preprocessed and prepared before
training the machine learning model.
"""
)

st.write("")

col1, col2 = st.columns(2)

with col1:

    st.metric("Dataset Size", "96,146 Records")

    st.metric("Target Variable", "Diabetes")

    st.metric("Prediction Type", "Binary Classification")

with col2:

    st.metric("Features Used", "8")

    st.metric("Data Quality", "Preprocessed")

    st.metric("Missing Values", "Handled")

st.write("")

st.subheader("Input Features")

st.table({
    "Feature": [
        "Gender",
        "Age",
        "Hypertension",
        "Heart Disease",
        "Smoking History",
        "BMI",
        "HbA1c Level",
        "Blood Glucose Level"
    ],
    "Description": [
        "Patient gender",
        "Age in years",
        "Presence of hypertension",
        "History of heart disease",
        "Smoking status",
        "Body Mass Index",
        "Average blood sugar level",
        "Current blood glucose level"
    ]
})

st.divider()

# ==========================================================
# MACHINE LEARNING MODEL
# ==========================================================

st.header("Machine Learning Model")

st.write(
    """
HealthGuardian AI uses a Random Forest Classifier to predict
the likelihood of diabetes based on patient health data.

Random Forest was selected because it provides high accuracy,
handles complex relationships between features effectively,
and reduces the risk of overfitting by combining multiple
decision trees.
"""
)

st.write("")

col1, col2 = st.columns(2)

with col1:

    st.metric("Algorithm", "Random Forest")

    st.metric("Learning Type", "Supervised")

with col2:

    st.metric("Prediction", "Binary Classification")

    st.metric("Output", "Diabetic / Non-Diabetic")

st.divider()

# ==========================================================
# MODEL PERFORMANCE
# ==========================================================

st.header("Model Performance")

st.write(
    """
The trained model was evaluated using standard classification
metrics to measure its predictive performance.
"""
)

st.write("")

metric1, metric2 = st.columns(2)

with metric1:

    st.metric("Accuracy", "97.13%")

    st.progress(0.9713)

    st.write("")

    st.metric("Precision", "98.64%")

    st.progress(0.9864)

with metric2:

    st.metric("Recall", "68.40%")

    st.progress(0.6840)

    st.write("")

    st.metric("ROC-AUC Score", "96.96%")

    st.progress(0.9696)

st.info(
    """
These evaluation metrics indicate that the model performs
well in identifying diabetes risk while maintaining high
overall prediction accuracy.
"""
)

st.divider()

# ==========================================================
# TECHNOLOGY STACK
# ==========================================================

st.header("Technology Stack")

tech1, tech2, tech3 = st.columns(3)

with tech1:

    with st.container(border=True):

        st.subheader("Programming")

        st.write(
            """
• Python

• Streamlit

• Joblib
"""
        )

with tech2:

    with st.container(border=True):

        st.subheader("Machine Learning")

        st.write(
            """
• Scikit-learn

• Random Forest

• Data Preprocessing
"""
        )

with tech3:

    with st.container(border=True):

        st.subheader("Development")

        st.write(
            """
• VS Code

• GitHub

• ReportLab
"""
        )

st.divider()

# ==========================================================
# FUTURE ENHANCEMENTS
# ==========================================================

st.header("Future Enhancements")

st.write(
    """
HealthGuardian AI can be further enhanced by integrating
advanced AI capabilities and additional healthcare features
to improve usability and prediction performance.
"""
)

future1, future2 = st.columns(2)

with future1:

    with st.container(border=True):

        st.subheader("Planned Features")

        st.write(
            """
• Multi-disease prediction

• Doctor consultation support

• User authentication

• Patient history management
"""
        )

with future2:

    with st.container(border=True):

        st.subheader("Future Improvements")

        st.write(
            """
• Cloud deployment

• Real-time database integration

• Mobile application

• Wearable device integration
"""
        )

st.divider()

# ==========================================================
# DEVELOPER PROFILE
# ==========================================================

st.header("Developer Profile")

left, right = st.columns([1, 2.2], gap="large")
# ---------------- PHOTO ---------------- #

with left:

    st.image(
    "assets/images/developer.png",
    use_container_width=True
)

# ---------------- DETAILS ---------------- #

with right:

    st.markdown("## Tania")

    st.markdown(
        """
        <span style="
        color:#1565C0;
        font-size:20px;
        font-weight:600;">
        Machine Learning & AI Enthusiast
        </span>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    st.markdown("**B.Tech in Computer Science & Engineering**")

    st.markdown("**Third Year (5th Semester)**")

    st.markdown("Guru Nanak Dev Engineering College, Ludhiana")

    st.write("")

    st.write(
        """
HealthGuardian AI was developed as an academic Machine Learning
project focused on diabetes risk prediction.

The application combines data preprocessing, machine learning,
and an interactive Streamlit interface to provide reliable
predictions and personalized health recommendations.
"""
    )

    st.write("")

    st.subheader("Technical Responsibilities")

    st.markdown("""
- Data preprocessing and feature engineering
- Machine learning model development
- Model evaluation and testing
- Streamlit application development
- PDF report generation
- User interface design
""")

    st.write("")

    st.subheader("Technologies Used")

    tech1, tech2, tech3 = st.columns(3)

    with tech1:
        st.success("Python")
        st.success("Streamlit")

    with tech2:
        st.success("Scikit-learn")
        st.success("Pandas")

    with tech3:
        st.success("NumPy")
        st.success("ReportLab")

st.divider()

# ==========================================================
# ACKNOWLEDGEMENT
# ==========================================================

st.header("Acknowledgement")

st.write(
"""
This project was developed as part of academic training in
Machine Learning and Artificial Intelligence.

I sincerely thank my faculty members and mentors for their
guidance, encouragement, and continuous support throughout
the development of this project.
"""
)

st.divider()

# ==========================================================
# FOOTER
# ==========================================================

st.markdown(
"""
<div class="footer">

<h2 style="color:#0F4C81;">
HealthGuardian AI
</h2>

<p>
AI-Powered Diabetes Risk Prediction &
Personalized Health Recommendation System
</p>

<br>

<p><strong>Developed by</strong></p>

<p><strong>Tania</strong></p>

<p>B.Tech Computer Science & Engineering</p>

<p>Guru Nanak Dev Engineering College, Ludhiana</p>

<br>

<p style="font-size:14px;color:gray;">
© 2026 HealthGuardian AI. All Rights Reserved.
</p>

</div>
""",
unsafe_allow_html=True
)