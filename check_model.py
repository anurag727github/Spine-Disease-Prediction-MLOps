import bentoml


model = bentoml.picklable_model.get(
    "spine_model:latest"
)


runner=model.to_runner()


print(
    dir(runner)
)