# Use the official lightweight Python image.
# https://hub.docker.com/_/python
FROM python:3.11-slim

# Prevent python from writing pyc files to disc
# Allow statements and log messages to immediately appear in the Knative logs
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Set working directory
WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy ONLY the necessary application code and models
COPY app ./app
COPY run.py .

# Create a non-root user and switch to it for better security
# This is a critical production-grade security practice
RUN adduser --disabled-password --gecos '' appuser && \
    chown -R appuser:appuser /app

USER appuser

# Expose port 8000 for FastAPI
EXPOSE 8000

# Run the web service on container startup using uvicorn.
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
