# TransIP DNS Add-on for Home Assistant

A Home Assistant add-on that keeps your TransIP DNS records in sync with your current public IP addresses. It automatically updates **A** (IPv4) and **AAAA** (IPv6) records when your internet connection's IP changes.

## Installation

1. In Home Assistant, go to **Settings → Add-ons → Add-on store**
2. Click the **⋮** menu (top right) and select **Repositories**
3. Add this repository URL:

   ```
   https://github.com/Peter-Slump/ha-transip-dns
   ```

4. Refresh the add-on store and install **TransIP DNS Updater**
5. Configure the add-on (see [DOCS.md](transip_dns/DOCS.md)) and start it

## Prerequisites

- A domain managed by [TransIP](https://www.transip.eu/)
- A TransIP API key pair (username + private key) from the [TransIP control panel](https://www.transip.nl/cp/account/api)
- If your key pair uses IP whitelisting, your Home Assistant host's public IP must be on the whitelist

## Configuration

| Option | Description |
|--------|-------------|
| `domain` | Your TransIP domain (e.g. `example.nl`) |
| `subdomain` | Record name (e.g. `home`). Use `@` or leave empty for apex |
| `username` | TransIP account login |
| `private_key` | PEM private key from API key pair |
| `ttl` | DNS TTL in seconds (default: 300) |
| `interval` | Check interval in seconds (default: 300) |

See [transip_dns/DOCS.md](transip_dns/DOCS.md) for detailed setup instructions.

## License

MIT
