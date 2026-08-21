"""
MSEC.URITY - Domain Intelligence module.

Passive collection only:
- WHOIS
- DNS records
- Certificate Transparency (crt.sh)

Compatible with Kali Linux and Termux.
"""

import requests

try:
    import dns.resolver
    import dns.exception

    HAS_DNS = True
except ImportError:
    HAS_DNS = False


try:
    import whois as whois_lib

    HAS_WHOIS = True
except ImportError:
    HAS_WHOIS = False


# ============================================================
# WHOIS
# ============================================================

def _get_whois(domain):
    if not HAS_WHOIS:
        return {
            "error": "python-whois not installed"
        }

    try:
        w = whois_lib.whois(domain)

        return {
            "registrar": str(w.registrar)
            if w.registrar else None,

            "creation_date": str(w.creation_date),

            "expiration_date": str(w.expiration_date),

            "name_servers": list(w.name_servers)
            if w.name_servers else [],

            "org": str(w.get("org"))
            if hasattr(w, "get") else None,

            "country": str(w.get("country"))
            if hasattr(w, "get") else None,
        }

    except Exception as e:
        return {
            "error": str(e)
        }


# ============================================================
# DNS Resolver
# ============================================================

def _build_resolver(config):
    """
    Build an explicit DNS resolver.

    Termux may not have /etc/resolv.conf,
    so we use DNS servers from config.json.
    """

    resolver = dns.resolver.Resolver(
        configure=False
    )

    default_servers = [
        "1.1.1.1",
        "8.8.8.8"
    ]

    dns_servers = default_servers

    if isinstance(config, dict):

        configured = config.get(
            "dns_servers"
        )

        if isinstance(configured, list):

            valid_servers = [
                str(server).strip()
                for server in configured
                if str(server).strip()
            ]

            if valid_servers:
                dns_servers = valid_servers

    resolver.nameservers = dns_servers

    resolver.timeout = 3
    resolver.lifetime = 6

    return resolver


# ============================================================
# DNS
# ============================================================

def _get_dns(domain, config):

    if not HAS_DNS:
        return {
            "error": "dnspython not installed"
        }

    records = {}

    try:
        resolver = _build_resolver(config)

    except Exception as e:
        return {
            "error": str(e)
        }

    for rtype in [
        "A",
        "AAAA",
        "MX",
        "NS",
        "TXT"
    ]:

        try:

            answers = resolver.resolve(
                domain,
                rtype,
                lifetime=6
            )

            records[rtype] = [
                str(r).strip('"')
                for r in answers
            ]

        except (
            dns.resolver.NXDOMAIN,
            dns.resolver.NoAnswer,
            dns.resolver.NoNameservers,
            dns.exception.Timeout
        ):

            records[rtype] = []

        except Exception:

            records[rtype] = []

    return records


# ============================================================
# Certificate Transparency
# ============================================================

def _get_subdomains(domain, timeout):

    try:

        resp = requests.get(
            f"https://crt.sh/?q=%25.{domain}&output=json",
            timeout=timeout
        )

        if resp.status_code != 200:

            return {
                "error": (
                    f"crt.sh returned "
                    f"{resp.status_code}"
                ),
                "subdomains": []
            }

        data = resp.json()

        names = set()

        for entry in data:

            for n in entry.get(
                "name_value",
                ""
            ).split("\n"):

                n = n.strip().lower()

                if n and "*" not in n:
                    names.add(n)

        return {
            "subdomains": sorted(names)
        }

    except Exception as e:

        return {
            "error": str(e),
            "subdomains": []
        }


# ============================================================
# Main
# ============================================================

def run(domain, config, ui):

    domain = str(domain).strip().lower()

    timeout = config.get(
        "request_timeout",
        8
    )

    result = {}

    # --------------------------------------------------------
    # WHOIS
    # --------------------------------------------------------

    ui.info(
        "Querying WHOIS registry..."
    )

    result["whois"] = _get_whois(
        domain
    )

    ui.step_ok(
        "WHOIS Record",
        found=(
            "error"
            not in result["whois"]
        )
    )

    # --------------------------------------------------------
    # DNS
    # --------------------------------------------------------

    ui.info(
        "Resolving DNS records..."
    )

    result["dns"] = _get_dns(
        domain,
        config
    )

    dns_ok = (
        isinstance(
            result["dns"],
            dict
        )
        and "error"
        not in result["dns"]
    )

    if dns_ok:

        dns_servers = config.get(
            "dns_servers",
            ["1.1.1.1", "8.8.8.8"]
        )

        ui.info(
            "DNS Servers: "
            + ", ".join(
                str(server)
                for server in dns_servers
            )
        )

    ui.step_ok(
        "DNS Records",
        found=(
            any(result["dns"].values())
            if dns_ok
            else False
        )
    )

    # --------------------------------------------------------
    # Certificate Transparency
    # --------------------------------------------------------

    ui.info(
        "Querying certificate transparency logs (crt.sh)..."
    )

    sub = _get_subdomains(
        domain,
        timeout
    )

    result["subdomains"] = sub

    ui.step_ok(
        "Subdomains (CT logs)",
        found=bool(
            sub.get(
                "subdomains",
                []
            )
        ),
        extra=(
            f"{len(sub.get('subdomains', []))} found"
        )
    )

    # --------------------------------------------------------
    # Summary
    # --------------------------------------------------------

    dns_count = 0

    if dns_ok:

        dns_count = sum(
            len(value)
            for value in result["dns"].values()
            if isinstance(value, list)
        )

    summary = (
        f"WHOIS "
        f"{'OK' if 'error' not in result['whois'] else 'N/A'}, "
        f"{len(sub.get('subdomains', []))} subdomains, "
        f"{dns_count} DNS records"
    )

    result["summary"] = summary

    result["target"] = domain

    return result
