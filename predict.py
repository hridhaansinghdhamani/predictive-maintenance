from src.pipeline.prediction_pipeline import (
    CustomData,
    PredictPipeline
)


if __name__ == "__main__":

    try:

        data = CustomData(
            Type="L",
            Air_temperature=300,
            Process_temperature=310,
            Rotational_speed=1500,
            Torque=40,
            Tool_wear=100
        )


        input_df = data.get_data_as_dataframe()

        print("\nInput Data:")
        print(input_df)


        pipeline = PredictPipeline()

        prediction = pipeline.predict(
            input_df
        )


        if prediction[0] == 1:
            print(
                "\nPrediction: Machine Failure Detected ⚠️"
            )

        else:
            print(
                "\nPrediction: No Machine Failure ✅"
            )


    except Exception as e:
        print(e)