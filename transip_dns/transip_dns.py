#!/usr/bin/env python3
"""TransIP DNS updater for Home Assistant add-on."""

import json
import logging
import sys
import time
from pathlib import Path

import requests
import transip

OPTIONS_FILE = Path("/data/options.json")
STATE_FILE = Path("/data/last_ip.json")

DEFAULT_IPV4_URL = "https://api.ipify.org"
DEFAULT_IPV6_URL = "https://api6.ipify.org"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    stream=sys.stdout,
)
log = logging.getLogger("transip_dns")


def load_options() -> dict:
    with OPTIONS_FILE.open(encoding="utf-8") as f:
        return json.load(f)


def normalize_subdomain(subdomain: str) -> str:
    if subdomain in ("@", ""):
        return ""
    return subdomain


def load_state() -> dict:
    if not STATE_FILE.exists():
        return {}
    try:
        with STATE_FILE.open(encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError) as exc:
        log.warning("Could not read state file: %s", exc)
        return {}


def save_state(ipv4: str | None, ipv6: str | None) -> None:
    state = {}
    if ipv4:
        state["ipv4"] = ipv4
    if ipv6:
        state["ipv6"] = ipv6
    with STATE_FILE.open("w", encoding="utf-8") as f:
        json.dump(state, f)


def fetch_public_ip(url: str, timeout: int = 10) -> str | None:
    try:
        response = requests.get(url, timeout=timeout)
        response.raise_for_status()
        ip = response.text.strip()
        if ip:
            return ip
    except requests.RequestException as exc:
        log.warning("Failed to fetch IP from %s: %s", url, exc)
    return None


def find_record(records, name: str, record_type: str):
    for record in records:
        if record.name == name and record.type == record_type:
            return record
    return None


def upsert_dns_record(
    domain, records, name: str, record_type: str, content: str, ttl: int
) -> None:
    existing = find_record(records, name, record_type)
    expire = existing.expire if existing else ttl

    entry = {
        "name": name,
        "expire": expire,
        "type": record_type,
        "content": content,
    }

    if existing:
        if existing.content == content:
            log.info(
                "DNS %s record for %r already set to %s",
                record_type,
                name or "@",
                content,
            )
            return
        log.info(
            "Updating %s record %r: %s -> %s",
            record_type,
            name or "@",
            existing.content,
            content,
        )
        domain.dns.update(entry)
    else:
        log.info("Creating %s record %r -> %s", record_type, name or "@", content)
        domain.dns.create(entry)


def update_transip_dns(
    username: str,
    private_key: str,
    domain_name: str,
    subdomain: str,
    ttl: int,
    ipv4: str | None,
    ipv6: str | None,
) -> None:
    client = transip.TransIP(login=username, private_key=private_key, global_key=True)
    domain = client.domains.get(domain_name)
    records = domain.dns.list()

    if ipv4:
        upsert_dns_record(domain, records, subdomain, "A", ipv4, ttl)
    if ipv6:
        upsert_dns_record(domain, records, subdomain, "AAAA", ipv6, ttl)


def run_once(options: dict) -> None:
    domain_name = options["domain"]
    subdomain = normalize_subdomain(options.get("subdomain", ""))
    username = options["username"]
    private_key = options["private_key"]
    ttl = options.get("ttl", 300)
    ipv4_url = options.get("ipv4_check_url") or DEFAULT_IPV4_URL
    ipv6_url = options.get("ipv6_check_url") or DEFAULT_IPV6_URL

    ipv4 = fetch_public_ip(ipv4_url)
    ipv6 = fetch_public_ip(ipv6_url)

    if not ipv4 and not ipv6:
        log.error("Could not determine any public IP address")
        return

    log.info("Detected public IPv4: %s", ipv4 or "unavailable")
    log.info("Detected public IPv6: %s", ipv6 or "unavailable")

    state = load_state()
    ipv4_changed = ipv4 and ipv4 != state.get("ipv4")
    ipv6_changed = ipv6 and ipv6 != state.get("ipv6")

    if not ipv4_changed and not ipv6_changed:
        log.info("IP addresses unchanged, skipping DNS update")
        return

    for attempt in range(2):
        try:
            update_transip_dns(
                username, private_key, domain_name, subdomain, ttl, ipv4, ipv6
            )
            save_state(ipv4, ipv6)
            log.info("DNS records updated successfully")
            return
        except Exception as exc:
            if attempt == 0:
                log.warning("DNS update failed, retrying: %s", exc)
                time.sleep(5)
            else:
                log.error("DNS update failed: %s", exc)


def main() -> None:
    options = load_options()
    interval = options.get("interval", 300)

    log.info(
        "TransIP DNS updater started for %s (record: %s, interval: %ds)",
        options["domain"],
        normalize_subdomain(options.get("subdomain", "")) or "@",
        interval,
    )

    while True:
        try:
            run_once(options)
        except Exception as exc:
            log.error("Unexpected error: %s", exc)
        time.sleep(interval)


if __name__ == "__main__":
    main()
