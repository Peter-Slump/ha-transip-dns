#!/usr/bin/with-contenv bashio
bashio::log.info "Starting TransIP DNS updater..."
exec python3 /app/transip_dns.py
