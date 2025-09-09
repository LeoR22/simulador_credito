FROM bitnami/python:3.10

WORKDIR /app
COPY src/ .
RUN pip install -r requirements.txt
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]