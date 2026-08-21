"""
MSEC.URITY - DNS & WHOIS deep-dive module.

Features:
- A
- AAAA
- MX
- NS
- TXT
- SOA
- CNAME
- Raw WHOIS

Designed to work on:
- Kali Linux
- Debian / Ubuntu
- Termux / Android

Termux compatibility:
dnspython normally attempts to read /etc/resolv.conf.
Termux may not provide that file, so MSEC-OSINT uses
explicit DNS servers from config.json.
"""

# ============================================================
# Optional DNS dependency
# ============================================================

try:
    import dns.resolver
    import dns.exception

    HAS_DNS = True

except ImportError:
    HAS_DNS = False


# ============================================================
# Optional WHOIS dependency
# ============================================================

try:
    import whois as whois_lib

    HAS_WHOIS = True

except ImportError:
    HAS_WHOIS = False


# ============================================================
# DNS record types
# ============================================================

RECORD_TYPES = [
    "A",
    "AAAA",
    "MX",
    "NS",
    "TXT",
    "SOA",
    "CNAME"
]


# ============================================================
# Fallback DNS servers
# ============================================================

DEFAULT_DNS_SERVERS = [
    "1.1.1.1",
    "8.8.8.8"
]


# ============================================================
# DNS Resolver
# ============================================================

def build_resolver(config):
    """
    Build an explicit DNS resolver.

    This avoids relying on /etc/resolv.conf,
    which may not exist in Termux.
    """

    resolver = dns.resolver.Resolver(
        configure=False
    )

    dns_servers = DEFAULT_DNS_SERVERS

    if isinstance(config, dict):

        configured = config.get(
            "dns_servers"
        )

        if isinstance(configured, list):

            valid_servers = []

            for server in configured:

                server = str(server).strip()

                if server:
                    valid_servers.append(server)

            if valid_servers:
                dns_servers = valid_servers

    resolver.nameservers = dns_servers

    resolver.timeout = 3
    resolver.lifetime = 6

    return resolver


# ============================================================
# DNS Query
# ============================================================

def query_dns(resolver, domain, record_type):
    """
    Query one DNS record type.

    Returns:
        list[str]
    """

    try:

        answers = resolver.resolve(
            domain,
            record_type,
            lifetime=6
        )

        values = []

        for answer in answers:

            value = str(answer).strip('"')

            if value:
                values.append(value)

        return values, None

    except dns.resolver.NXDOMAIN:

        return [], "NXDOMAIN"

    except dns.resolver.NoAnswer:

        return [], "NO_ANSWER"

    except dns.resolver.NoNameservers:

        return [], "NO_NAMESERVERS"

    except dns.exception.Timeout:

        return [], "TIMEOUT"

    except Exception as e:

        return [], str(e)


# ============================================================
# Main module
# ============================================================

def run(domain, config, ui):

    domain = str(domain).strip().lower()

    result = {
        "target": domain,
        "records": {},
        "whois_raw": None
    }

    # ========================================================
    # DNS
    # ========================================================

    if not HAS_DNS:

        ui.step_fail(
            "DNS Resolver",
            "dnspython not installed"
        )

        result["records"]["error"] = (
            "dnspython not installed"
        )

    else:

        try:

            resolver = build_resolver(config)

            ui.info(
                "DNS Servers: "
                + ", ".join(
                    resolver.nameservers
                )
            )

            for record_type in RECORD_TYPES:

                values, error = query_dns(
                    resolver,
                    domain,
                    record_type
                )

                result["records"][
                    record_type
                ] = values

                if values:

                    ui.step_ok(
                        f"{record_type} Record",
                        found=True
                    )

                else:

                    # A missing record is normal.
                    # It should not be treated as a module crash.
                    ui.step_ok(
                        f"{record_type} Record",
                        found=False
                    )

        except Exception as e:

            result["records"]["error"] = str(e)

            ui.step_fail(
                "DNS Resolver",
                str(e)
            )

    # ========================================================
    # WHOIS
    # ========================================================

    ui.info(
        "Fetching raw WHOIS text..."
    )

    if not HAS_WHOIS:

        result["whois_raw"] = None

        ui.step_fail(
            "WHOIS Raw",
            "python-whois not installed"
        )

    else:

        try:

            whois_result = whois_lib.whois(
                domain
            )

            if hasattr(
                whois_result,
                "items"
            ):

                result["whois_raw"] = {
                    str(key): str(value)
                    for key, value
                    in whois_result.items()
                }

            else:

                result["whois_raw"] = str(
                    whois_result
                )

            ui.step_ok(
                "WHOIS Raw",
                found=bool(
                    result["whois_raw"]
                )
            )

        except Exception as e:

            result["whois_raw"] = None

            ui.step_fail(
                "WHOIS Raw",
                str(e)
            )

    # ========================================================
    # Summary
    # ========================================================

    total_records = sum(
        len(value)
        for value in result["records"].values()
        if isinstance(value, list)
    )

    result["summary"] = (
        f"{total_records} DNS records collected"
    )

    return result
