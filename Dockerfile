FROM python:3.9-slim
WORKDIR /app
RUN pip install prometheus_client
COPY main.py .
CMD ["python", "-u", "main.py"]