# TransIP DNS Updater

This add-on automatically updates your TransIP DNS **A** and **AAAA** records with your current public IPv4 and IPv6 addresses.

## Setup

### 1. Create a TransIP API key pair

1. Log in to the [TransIP control panel](https://www.transip.nl/cp/account/api)
2. Go to **API** → **Key Pair**
3. Click **Add Key Pair**
4. Choose a label and decide whether to use IP whitelisting:
   - **Whitelisted IP**: Only requests from listed IPs are allowed. Add your Home Assistant host's public IP.
   - **No whitelist**: The key pair works from any IP (less secure, but simpler for dynamic IPs).
5. Copy the **private key** shown after creation. It is only displayed once.

### 2. Install the add-on

1. Add the repository URL in Home Assistant:

   ```
   https://github.com/Peter-Slump/ha-transip-dns
   ```

2. Install **TransIP DNS Updater** from the add-on store
3. Open the **Configuration** tab and fill in:

   ```json
   {
     "domain": "example.nl",
     "subdomain": "home",
     "username": "your-transip-username",
     "private_key": "-----BEGIN PRIVATE KEY-----\n...\n-----END PRIVATE KEY-----",
     "ttl": 300,
     "interval": 300
   }
   ```

4. Start the add-on

### 3. Verify

Check the add-on logs. You should see messages like:

```
Detected public IPv4: 203.0.113.42
Detected public IPv6: 2001:db8::1
DNS records updated successfully
```

Confirm the records in the TransIP control panel under **Domain & Hosting → DNS**.

## Configuration options

| Option | Required | Default | Description |
|--------|----------|---------|-------------|
| `domain` | Yes | — | TransIP-managed domain |
| `subdomain` | Yes | — | DNS record name (`@` or empty for apex) |
| `username` | Yes | — | TransIP account login |
| `private_key` | Yes | — | API private key (PEM format) |
| `ttl` | No | 300 | DNS record TTL in seconds |
| `interval` | No | 300 | How often to check for IP changes |
| `ipv4_check_url` | No | api.ipify.org | Custom URL to detect IPv4 |
| `ipv6_check_url` | No | api6.ipify.org | Custom URL to detect IPv6 |

## Troubleshooting

- **Authentication failed**: Check username and private key. Ensure the key pair is active and your IP is whitelisted if required.
- **IPv6 unavailable**: Normal on IPv4-only connections. The add-on still updates the A record.
- **Record not updating**: Restart the add-on to force a check, or delete `/data/last_ip.json` via the add-on's data directory.
