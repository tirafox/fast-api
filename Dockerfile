FROM python:3.13.13-alpine

ENV PATH="${PATH}:/root/.local/bin"
ENV PYTHONPATH=/app/src
WORKDIR /app

COPY requirements.txt /app/
RUN pip install -r ./requirements.txt

COPY alembic.ini /app/
COPY alembic /app/alembic
COPY ./src /app/src
RUN chmod +x ./src/start.sh
EXPOSE 8000
