FROM python:3.13-slim-bookworm@sha256:ce34287bc65c4254a003e4e52e2d16f36f797bda95488cec3a4d5b5f7f2d2b0d

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log

ENV PYTHONUNBUFFERED=1