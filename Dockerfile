FROM python:3.11-slim

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc python3-dev && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app

# 1. Copy requirements first for better caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 2. Copy the rest of your files (analytics.py, dataset.csv)
COPY . .

# 3. Create the output folder
RUN mkdir -p output

# 4. FIXED: Run the script, THEN wait 30 seconds before the container exits
CMD python analytics.py && sleep 30