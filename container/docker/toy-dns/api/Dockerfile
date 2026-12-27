FROM python:3.11-slim

WORKDIR /app

RUN pip install psycopg[binary]

COPY app.py ./

CMD ["python", "app.py"]
