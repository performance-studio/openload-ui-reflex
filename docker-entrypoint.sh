#!/bin/sh
set -eu

exec reflex run \
    --env prod \
    --backend-host 0.0.0.0 \
    --frontend-port 8180 \
    --backend-port 8180 \
    --loglevel "${REFLEX_LOGLEVEL:-info}"
