# Changelog

## 1.0.2

- Authenticate with TransIP using a global API key (`global_key=True`) so the key works without IP whitelist restrictions

## 1.0.1

- Fix Docker build: install Python dependencies in a virtual environment (PEP 668)

## 1.0.0

- Initial release
- Automatic A and AAAA record updates via TransIP REST API
- Configurable check interval and TTL
- IPv4/IPv6 detection via ipify (with optional custom URLs)
- State persistence to avoid unnecessary API calls
