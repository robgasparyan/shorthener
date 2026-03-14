FROM python:3.12-slim


WORKDIR /usr/src/app

RUN pip install uv
COPY pyproject.toml ./
RUN uv sync
COPY . .
EXPOSE 8000