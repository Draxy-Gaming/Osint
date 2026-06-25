FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Expose API port
EXPOSE 8000

# Start both FastAPI and Ingestion Engine
CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port 8000 & python ingestion_engine.py"]