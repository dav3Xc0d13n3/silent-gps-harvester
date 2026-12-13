FROM python:3.12-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY main.py .
COPY ip_geolocate_v2.py .
COPY debug_harvester.py .
COPY tracking_page.html .

# Expose port
EXPOSE 8080

# Run the application
CMD ["python", "main.py"]
