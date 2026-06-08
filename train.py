import pandas as pd
import mlflow
import bentoml

from pycaret.classification import *


print("Loading dataset...")


data = pd.read_csv(
    "data/column_2C_weka.csv"
)


data.columns = [

    "pelvic_incidence",

    "pelvic_tilt",

    "lumbar_lordosis_angle",

    "sacral_slope",

    "pelvic_radius",

    "degree_spondylolisthesis",

    "class"

]


mlflow.set_experiment(
    "Spine_Disease_Experiment"
)



clf = setup(

    data=data,

    target="class",

    session_id=123,

    normalize=True,

    train_size=0.8,

    log_experiment=True

)


best_model = compare_models()


# IMPORTANT
# saves preprocessing + model pipeline

final_model = finalize_model(
    best_model
)



save_model(

    final_model,

    "models/spine_model"

)


# save complete pycaret pipeline
bentoml.picklable_model.save_model(

    "spine_model",

    final_model

)



print(
    "MODEL SAVED SUCCESSFULLY"
)