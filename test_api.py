import requests


url = "http://localhost:3000/predict"


data = {

    "pelvic_incidence":63.02,

    "pelvic_tilt":22.55,

    "lumbar_lordosis_angle":39.60,

    "sacral_slope":40.47,

    "pelvic_radius":98.67,

    "degree_spondylolisthesis":-0.25

}


try:

    response = requests.post(
        url,
        json=data
    )


    print(
        "Status Code:",
        response.status_code
    )


    print(
        "Response:"
    )


    print(
        response.json()
    )


except Exception as e:

    print(
        "ERROR:",
        e
    )