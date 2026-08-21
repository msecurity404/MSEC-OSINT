"""
MSEC.URITY - Email Intelligence module.

Passive checks:
- Syntax validation
- Domain MX records
- Disposable-domain heuristic
- Optional Have I Been Pwned breach check

DNS is configured explicitly so the module works on
Kali Linux and Termux even when /etc/resolv.conf is unavailable.
"""

import re
import requests

try:
    import dns.resolver
    import dns.exception

    HAS_DNS = True
except ImportError:
    HAS_DNS = False


EMAIL_RE = re.compile(
    r"^[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}$"
)


# Small illustrative list of common disposable-email domains.
DISPOSABLE_DOMAINS = {
    "mailinator.com",
    "10minutemail.com",
    "guerrillamail.com",
    "tempmail.com",
    "yopmail.com",
    "trashmail.com",
}


DEFAULT_DNS_SERVERS = [
    "1.1.1.1",
    "8.8.8.8",
]


def _build_resolver(config):
    """
    Build an explicit DNS resolver.

    Termux may not provide /etc/resolv.conf,
    therefore we configure the DNS servers manually.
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


def _mx_records(domain, config, timeout):

    if not HAS_DNS:
        return {
            "records": [],
            "error": "dnspython not installed"
        }

    try:

        resolver = _build_resolver(config)

        # Keep the module timeout under control.
        resolver.timeout = min(
            float(timeout),
            6
        )

        resolver.lifetime = min(
            float(timeout),
            6
        )

        answers = resolver.resolve(
            domain,
            "MX",
            lifetime=resolver.lifetime
        )

        records = sorted(
            str(r.exchange).rstrip(".")
            for r in answers
        )

        return {
            "records": records,
            "dns_servers": resolver.nameservers
        }

    except dns.resolver.NXDOMAIN:

        return {
            "records": [],
            "error": "domain does not exist"
        }

    except dns.resolver.NoAnswer:

        return {
            "records": [],
            "error": "no MX record"
        }

    except dns.resolver.NoNameservers:

        return {
            "records": [],
            "error": "no DNS nameservers available"
        }

    except dns.exception.Timeout:

        return {
            "records": [],
            "error": "DNS query timeout"
        }

    except Exception as e:

        return {
            "records": [],
            "error": str(e)
        }


def _hibp_check(email, api_key, timeout):

    if not api_key:

        return {
            "skipped":
            "no HIBP API key configured in config.json"
        }

    try:

        resp = requests.get(
            f"https://haveibeenpwned.com/api/v3/"
            f"breachedaccount/{email}",

            headers={
                "hibp-api-key": api_key,
                "user-agent": "MSEC-OSINT"
            },

            timeout=timeout,
        )

        if resp.status_code == 200:

            data = resp.json()

            return {
                "breached": True,
                "breaches": [
                    b["Name"]
                    for b in data
                ]
            }

        elif resp.status_code == 404:

            return {
                "breached": False,
                "breaches": []
            }

        else:

            return {
                "error":
                f"HIBP returned {resp.status_code}"
            }

    except Exception as e:

        return {
            "error": str(e)
        }


def run(email, config, ui):

    email = str(email).strip()

    timeout = config.get(
        "request_timeout",
        8
    )

    result = {
        "target": email
    }

    # ========================================================
    # Syntax Validation
    # ========================================================

    valid = bool(
        EMAIL_RE.match(email)
    )

    result["syntax_valid"] = valid

    ui.step_ok(
        "Syntax Validation",
        found=valid
    )

    if not valid:

        result["summary"] = (
            "invalid email format"
        )

        return result

    # ========================================================
    # Disposable Domain
    # ========================================================

    domain = email.split(
        "@",
        1
    )[1].lower()

    disposable = (
        domain in DISPOSABLE_DOMAINS
    )

    result["disposable_domain"] = (
        disposable
    )

    ui.step_ok(
        "Disposable Domain Check",
        found=disposable,
        extra=(
            "flagged"
            if disposable
            else "clean"
        )
    )

    # ========================================================
    # MX Records
    # ========================================================

    ui.info(
        f"Checking MX records for {domain}..."
    )

    mx = _mx_records(
        domain,
        config,
        timeout
    )

    result["mx"] = mx

    if mx.get("dns_servers"):

        ui.info(
            "DNS Servers: "
            + ", ".join(
                mx["dns_servers"]
            )
        )

    ui.step_ok(
        "MX Records",
        found=bool(
            mx.get("records")
        )
    )

    # ========================================================
    # HIBP
    # ========================================================

    ui.info(
        "Checking breach exposure (HIBP, optional)..."
    )

    hibp = _hibp_check(
        email,
        config.get(
            "hibp_api_key"
        ),
        timeout
    )

    result["hibp"] = hibp

    if "breached" in hibp:

        ui.step_ok(
            "Breach Exposure (HIBP)",
            found=hibp["breached"],
            extra=(
                f"{len(hibp['breaches'])} breaches"
                if hibp["breached"]
                else ""
            )
        )

    else:

        ui.info(
            "  HIBP check skipped/failed: "
            + str(
                hibp.get("skipped")
                or hibp.get("error")
            )
        )

    # ========================================================
    # Summary
    # ========================================================

    result["summary"] = (
        f"valid={valid}, "
        f"disposable={disposable}, "
        f"mx_records="
        f"{len(mx.get('records', []))}"
    )

    return result
