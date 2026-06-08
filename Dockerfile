FROM python:3.11-slim


WORKDIR /app


# Install Linux dependencies required by PyCaret/LightGBM

RUN apt-get update && apt-get install -y \
    libgomp1 \
    && rm -rf /var/lib/apt/lists/*


COPY . .


RUN pip install --upgrade pip


RUN pip install -r requirements.txt


RUN bentoml models import spine_model.bentomodel

RUN apt-get update && apt-get install -y libgomp1

EXPOSE 3000


CMD ["bentoml", "serve", "bentoml_service.service:svc", "--host", "0.0.0.0", "--port", "3000"]