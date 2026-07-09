#!/usr/bin/with-contenv bashio
bashio::log.info "Starting TransIP DNS updater..."
exec /opt/venv/bin/python3 /app/transip_dns.py
