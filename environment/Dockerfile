FROM public.ecr.aws/docker/library/python:3.13-slim-bookworm@sha256:01f42367a0a94ad4bc17111776fd66e350

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

RUN mkdir -p /app
WORKDIR /app

COPY access.log /app/access.log
