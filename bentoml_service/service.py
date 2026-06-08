import bentoml
import pandas as pd

from bentoml.io import JSON


# Load model directly

model_ref = bentoml.picklable_model.get(
    "spine_model:latest"
)


model = model_ref.load_model()



svc = bentoml.Service(
    "spine_classifier"
)



@svc.api(
    input=JSON(),
    output=JSON()
)


def predict(input_data):


    try:


        df = pd.DataFrame(
            [input_data]
        )


        df = df[
            [
                "pelvic_incidence",

                "pelvic_tilt",

                "lumbar_lordosis_angle",

                "sacral_slope",

                "pelvic_radius",

                "degree_spondylolisthesis"
            ]
        ]


        prediction = model.predict(
            df
        )


        return {

            "prediction":

            str(
                prediction[0]
            )

        }


    except Exception as e:


        return {

            "error":

            str(e)

        }