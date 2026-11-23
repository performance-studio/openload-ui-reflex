FROM python:3.14-slim

ARG VCS_REF=""
ARG SOURCE_URL="https://github.com/performance-studio/openload-ui-reflex"
LABEL org.opencontainers.image.source="${SOURCE_URL}" \
      org.opencontainers.image.revision="${VCS_REF}"

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    unzip \
    curl \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --no-cache-dir --require-hashes -r requirements.txt

COPY rxconfig.py .
COPY docker-entrypoint.sh .
COPY openload/ openload/

RUN chmod +x docker-entrypoint.sh \
    && rm -rf /app/.web /app/.states /app/__pycache__ \
    && reflex init --template blank \
    && reflex compile

EXPOSE 8180 8181

# BACKEND_URL is the only coupling to openload-core. It is read at runtime by
# openload/core/api/_base.py and defaults to http://openload-backend:8182.
CMD ["./docker-entrypoint.sh"]
