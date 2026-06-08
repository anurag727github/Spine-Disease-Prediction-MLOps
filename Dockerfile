FROM python:3.10


WORKDIR /app


COPY . .


RUN pip install -r requirements.txt


EXPOSE 3000



CMD [

"bentoml",

"serve",

"bentoml_service.service:svc",

"--host",

"0.0.0.0"

]