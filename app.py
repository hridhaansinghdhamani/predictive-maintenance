import streamlit as st

from src.pipeline.prediction_pipeline import (
    PredictPipeline,
    CustomData
)

# ==========================================================
# Page Configuration
# ==========================================================

st.set_page_config(
    page_title="Predictive Maintenance System",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================================
# Custom CSS
# ==========================================================

st.markdown(
    """
    <style>

    .main{
        padding-top:1rem;
    }

    .title{
        font-size:38px;
        font-weight:700;
        color:#1f4e79;
    }

    .subtitle{
        font-size:18px;
        color:gray;
        margin-bottom:25px;
    }

    .prediction-card{
        background-color:#f7f7f7;
        border-radius:12px;
        padding:25px;
        border-left:8px solid #1f77b4;
        box-shadow:0px 2px 8px rgba(0,0,0,0.1);
    }

    .footer{
        text-align:center;
        color:gray;
        margin-top:50px;
        padding-top:15px;
        border-top:1px solid #e6e6e6;
        font-size:14px;
    }

    </style>
    """,
    unsafe_allow_html=True
)

# ==========================================================
# Sidebar
# ==========================================================

with st.sidebar:

    st.title("⚙️ Predictive Maintenance")

    st.markdown("---")

    st.subheader("Project Overview")

    st.write(
        """
        This Machine Learning application predicts
        whether an industrial machine is likely to fail
        based on sensor measurements.

        **Pipeline Includes**
        - Data Ingestion
        - Data Validation
        - Data Transformation
        - Model Training
        - Prediction Pipeline
        - Streamlit Deployment
        """
    )

    st.markdown("---")

    st.subheader("Input Features")

    st.markdown(
        """
        - Air Temperature
        - Process Temperature
        - Rotational Speed
        - Torque
        - Tool Wear
        """
    )

    st.markdown("---")

    st.info(
        "Enter machine parameters and click "
        "**Predict Failure**."
    )

# ==========================================================
# Header
# ==========================================================

st.markdown(
    "<div class='title'>⚙️ Predictive Maintenance System</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>Machine Failure Prediction using Machine Learning</div>",
    unsafe_allow_html=True
)

# ==========================================================
# Input Form
# ==========================================================

with st.form("prediction_form"):

    col1, col2 = st.columns(2)

    with col1:

        type_value = st.selectbox(
            "Machine Type",
            ["L", "M", "H"]
        )

        air_temperature = st.number_input(
            "Air Temperature [K]",
            min_value=250.0,
            max_value=400.0,
            value=298.0,
            step=0.1
        )

        process_temperature = st.number_input(
            "Process Temperature [K]",
            min_value=250.0,
            max_value=450.0,
            value=308.0,
            step=0.1
        )

        rotational_speed = st.number_input(
            "Rotational Speed [RPM]",
            min_value=1000,
            max_value=3000,
            value=1500,
            step=1
        )

    with col2:

        torque = st.number_input(
            "Torque [Nm]",
            min_value=0.0,
            max_value=100.0,
            value=40.0,
            step=0.1
        )

        tool_wear = st.number_input(
            "Tool Wear [min]",
            min_value=0,
            max_value=300,
            value=50,
            step=1
        )

    predict_button = st.form_submit_button(
        "🚀 Predict Failure"
    )

# ==========================================================
# Prediction
# ==========================================================

if predict_button:

    try:

        custom_data = CustomData(
            Type=type_value,
            Air_temperature=air_temperature,
            Process_temperature=process_temperature,
            Rotational_speed=rotational_speed,
            Torque=torque,
            Tool_wear=tool_wear
        )

        input_df = custom_data.get_data_as_dataframe()

        pipeline = PredictPipeline()

        prediction = pipeline.predict(input_df)

        try:
            failure_probability = pipeline.predict_probability(input_df)
        except Exception:

            failure_probability = (
                1.0 if int(prediction[0]) == 1 else 0.0
            )

        failure_percent = round(
            failure_probability * 100,
            2
        )

        st.success("Prediction completed successfully.")

        st.markdown("<br>", unsafe_allow_html=True)

        st.markdown(
            "<div class='prediction-card'>",
            unsafe_allow_html=True
        )

        if int(prediction[0]) == 1:

            st.error("### ⚠️ Machine Failure Predicted")

        else:

            st.success("### ✅ Machine Operating Normally")

        st.write("")

        st.subheader("Failure Probability")

        st.progress(min(int(failure_percent), 100))

        st.write(f"**{failure_percent:.2f}%**")

        st.write("")

        if failure_percent < 30:

            st.success("🟢 Low Risk")

        elif failure_percent < 70:

            st.warning("🟠 Medium Risk")

        else:

            st.error("🔴 High Risk")

        st.markdown(
            "</div>",
            unsafe_allow_html=True
        )

    except Exception as e:

        st.error("Prediction Failed")

        st.exception(e)

# ==========================================================
# Footer
# ==========================================================

st.markdown(
    """
    <div class='footer'>
    Predictive Maintenance System • End-to-End Machine Learning Project • Streamlit
    </div>
    """,
    unsafe_allow_html=True
)