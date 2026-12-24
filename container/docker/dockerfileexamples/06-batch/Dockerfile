# Batch job: train a tiny model, save it and stop
FROM python:3.12-slim
WORKDIR /app
COPY train.py data.csv ./
ENTRYPOINT ["python", "train.py"]
CMD ["data.csv"]
