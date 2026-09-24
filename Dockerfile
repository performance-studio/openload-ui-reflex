FROM python:3.14-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    unzip \
    curl \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY rxconfig.py .
COPY openload/ openload/

RUN rm -rf /app/.web /app/.states /app/__pycache__

RUN reflex init --template blank

RUN reflex compile

EXPOSE 8180 8181

# BACKEND_URL is the only coupling to openload-core. It is read at runtime by
# openload/core/api/_base.py and defaults to http://openload-backend:8182, which
# is the service name inside the compose project this image is deployed into.
CMD ["reflex", "run", "--env", "prod", "--backend-host", "0.0.0.0", "--frontend-port", "8180", "--backend-port", "8180", "--loglevel", "debug"]
