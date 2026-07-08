import streamlit as st

from src.pipeline.prediction_pipeline import (
    CustomData,
    PredictPipeline
)


st.set_page_config(
    page_title="Predictive Maintenance System",
    page_icon="⚙️",
    layout="wide"
)


# ---------------- Sidebar ----------------

with st.sidebar:

    st.title("⚙️ Predictive Maintenance")

    st.write(
        """
        Machine Learning based predictive
        maintenance system.
        """
    )

    st.info(
        """
        Pipeline:
        - Data Validation
        - Data Transformation
        - Model Training
        - Prediction
        """
    )

    st.write(
        "Model: Best selected ML classifier"
    )


# ---------------- Main Page ----------------

st.title(
    "⚙️ Predictive Maintenance System"
)

st.markdown(
    """
    ### Machine Failure Prediction

    Enter machine sensor values to predict
    the possibility of machine failure.
    """
)


col1, col2 = st.columns(2)


with col1:

    machine_type = st.selectbox(
        "Machine Type",
        ["L", "M", "H"]
    )


    air_temperature = st.number_input(
        "Air Temperature [K]",
        min_value=250.0,
        max_value=400.0,
        value=300.0
    )


    process_temperature = st.number_input(
        "Process Temperature [K]",
        min_value=250.0,
        max_value=450.0,
        value=310.0
    )



with col2:

    rotational_speed = st.number_input(
        "Rotational Speed [rpm]",
        min_value=500.0,
        max_value=5000.0,
        value=1500.0
    )


    torque = st.number_input(
        "Torque [Nm]",
        min_value=0.0,
        max_value=100.0,
        value=40.0
    )


    tool_wear = st.number_input(
        "Tool Wear [min]",
        min_value=0.0,
        max_value=300.0,
        value=100.0
    )



st.divider()


if st.button(
    "🔍 Predict Machine Status"
):

    try:

        data = CustomData(

            Type=machine_type,

            Air_temperature=air_temperature,

            Process_temperature=process_temperature,

            Rotational_speed=rotational_speed,

            Torque=torque,

            Tool_wear=tool_wear
        )


        input_data = (
            data
            .get_data_as_dataframe()
        )


        pipeline = PredictPipeline()


        prediction = pipeline.predict(
            input_data
        )


        probability = (
            pipeline
            .predict_probability(input_data)
        )


        st.subheader(
            "Prediction Result"
        )


        if prediction[0] == 1:

            st.error(
                "⚠️ Machine Failure Risk Detected"
            )

        else:

            st.success(
                "✅ Machine is Operating Normally"
            )


        st.metric(
            label="Failure Probability",
            value=f"{probability*100:.2f}%"
        )


    except Exception as e:

        st.error(
            str(e)
        )