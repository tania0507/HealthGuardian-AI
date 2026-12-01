import streamlit as st
import joblib
from pathlib import Path

# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title="HealthGuardian AI",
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
# LOAD MODEL
# ==========================================================

@st.cache_resource
def load_model():

    model = joblib.load("diabetes_model.pkl")
    preprocessor = joblib.load("preprocessor.pkl")

    return model, preprocessor


model, preprocessor = load_model()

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
# HERO SECTION
# ==========================================================

left, right = st.columns(
    [1.15,0.85],
    gap="large"
)

with left:

    st.caption("AI-Powered Healthcare Platform")

    st.title("HealthGuardian AI")

    st.subheader(
        "Intelligent Diabetes Risk Prediction & Personalized Health Insights"
    )

    st.write(
        """
HealthGuardian AI is a machine learning-based healthcare
application designed to assess diabetes risk using patient
health information.

Receive quick predictions, personalized health
recommendations and downloadable reports through a
simple, secure and user-friendly interface.
"""
    )

    st.write("")

    button1, button2 = st.columns(2)

    with button1:

        if st.button(
            "Start Assessment",
            use_container_width=True
        ):

            st.switch_page("pages/1_Assessment.py")

    with button2:

        if st.button(
            "Learn More",
            use_container_width=True
        ):

            st.switch_page("pages/2_About.py")

with right:

    st.image(
        "assets/images/ai_healthcare.png",
        use_container_width=True
    )

st.write("")
st.divider()

# ==========================================================
# WHY CHOOSE HEALTHGUARDIAN AI
# ==========================================================

st.markdown(
"""
## Why Choose HealthGuardian AI

HealthGuardian AI combines machine learning with an intuitive
interface to provide a reliable and efficient diabetes risk
assessment experience.
"""
)

st.write("")

card1, card2 = st.columns(2, gap="large")

with card1:

    with st.container(border=True):

        st.subheader("Machine Learning")

        st.write(
            """
Predicts diabetes risk using a trained machine learning
model developed on a large healthcare dataset to provide
accurate and reliable results.
"""
        )

with card2:

    with st.container(border=True):

        st.subheader("Instant Prediction")

        st.write(
            """
Receive diabetes risk assessment within seconds through
a fast and optimized prediction pipeline.
"""
        )

st.write("")

card3, card4 = st.columns(2, gap="large")

with card3:

    with st.container(border=True):

        st.subheader("Secure & Private")

        st.write(
            """
Your health information is processed securely during the
assessment and is not stored unnecessarily.
"""
        )

with card4:

    with st.container(border=True):

        st.subheader("Downloadable Report")

        st.write(
            """
Generate a professional PDF report containing prediction
results and personalized health recommendations.
"""
        )

st.write("")
st.divider()

# ==========================================================
# HOW IT WORKS
# ==========================================================

st.markdown(
"""
## How It Works

Complete your diabetes risk assessment in four simple steps.
"""
)

st.write("")

step1, step2, step3, step4 = st.columns(4)

with step1:
    with st.container(border=True):
        st.markdown("### 1")
        st.write("Enter Patient Information")

with step2:
    with st.container(border=True):
        st.markdown("### 2")
        st.write("Process Health Data")

with step3:
    with st.container(border=True):
        st.markdown("### 3")
        st.write("Generate AI Prediction")

with step4:
    with st.container(border=True):
        st.markdown("### 4")
        st.write("Download Health Report")

st.write("")
st.divider()
# ==========================================================
# CALL TO ACTION
# ==========================================================

st.markdown(
"""
## Ready to Assess Your Diabetes Risk?

Begin your assessment today and receive an AI-powered
prediction with personalized health recommendations.
"""
)

st.write("")

left, center, right = st.columns([1, 2, 1])

with center:

    if st.button(
        "Start Diabetes Assessment",
        use_container_width=True,
        type="primary"
    ):
        st.switch_page("pages/1_Assessment.py")

st.write("")
st.divider()

# ==========================================================
# QUICK OVERVIEW
# ==========================================================

st.markdown("## HealthGuardian AI at a Glance")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="Assessment Time",
        value="Less than 2 min"
    )

with col2:
    st.metric(
        label="Prediction",
        value="Instant"
    )

with col3:
    st.metric(
        label="Report",
        value="PDF Download"
    )

st.write("")
st.divider()

# ==========================================================
# FOOTER
# ==========================================================

st.markdown(
"""
<div class="footer">

<h3 style="color:#0F4C81;margin-bottom:10px;">
HealthGuardian AI
</h3>

<p>
AI-Powered Diabetes Risk Prediction &
Personalized Health Recommendation System
</p>

<br>

<p>
Developed by <b>Tania</b>
</p>

<p>
B.Tech Computer Science & Engineering
</p>

<p>
Guru Nanak Dev Engineering College, Ludhiana
</p>

<br>

<p style="font-size:14px;">
© 2026 HealthGuardian AI. All Rights Reserved.
</p>

</div>
""",
unsafe_allow_html=True
)