# Use an official lightweight Python image
FROM python:3.10-slim

# Set environment variables to prevent Python from writing .pyc files and buffering stdout/stderr
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PIP_NO_CACHE_DIR=1
ENV PIP_DISABLE_PIP_VERSION_CHECK=1

# Install curl for health checks (minimal install)
RUN apt-get update && \
    apt-get install -y --no-install-recommends curl && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# Create non-root user
RUN groupadd -r appuser && useradd -r -g appuser appuser

# Set working directory
WORKDIR /app

# Copy and install dependencies (as root for pip install)
COPY requirements.txt .
RUN pip install -r requirements.txt && \
    rm requirements.txt

# Copy the entire application
COPY . .

# Restrict file permissions for production
RUN chmod 640 /app/app/data/faqs.csv /app/app/data/services_faq.csv 2>/dev/null || true

# Change ownership to non-root user
RUN chown -R appuser:appuser /app

# Expose the port FastAPI will run on
EXPOSE 8002

# Switch to non-root user
USER appuser

# Run the FastAPI app using uvicorn
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8002"]

