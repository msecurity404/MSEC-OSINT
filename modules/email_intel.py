"""
MSEC.URITY - Email Intelligence module.
Passive checks: syntax validation, domain MX records, disposable-domain heuristic,
and optional Have I Been Pwned breach check (only if the operator supplies their own API key).
"""
import re
import requests

try:
    import dns.resolver
    HAS_DNS = True
except ImportError:
    HAS_DNS = False

EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}$")

# small illustrative list of common disposable-email domains
DISPOSABLE_DOMAINS = {
    "mailinator.com", "10minutemail.com", "guerrillamail.com",
    "tempmail.com", "yopmail.com", "trashmail.com",
}


def _mx_records(domain, timeout):
    if not HAS_DNS:
        return {"error": "dnspython not installed"}
    try:
        answers = dns.resolver.resolve(domain, "MX", lifetime=timeout)
        return {"records": sorted(str(r.exchange).rstrip(".") for r in answers)}
    except Exception as e:
        return {"records": [], "error": str(e)}


def _hibp_check(email, api_key, timeout):
    if not api_key:
        return {"skipped": "no HIBP API key configured in config.json"}
    try:
        resp = requests.get(
            f"https://haveibeenpwned.com/api/v3/breachedaccount/{email}",
            headers={"hibp-api-key": api_key, "user-agent": "MSEC-OSINT"},
            timeout=timeout,
        )
        if resp.status_code == 200:
            return {"breached": True, "breaches": [b["Name"] for b in resp.json()]}
        elif resp.status_code == 404:
            return {"breached": False, "breaches": []}
        else:
            return {"error": f"HIBP returned {resp.status_code}"}
    except Exception as e:
        return {"error": str(e)}


def run(email, config, ui):
    timeout = config.get("request_timeout", 8)
    result = {"target": email}

    valid = bool(EMAIL_RE.match(email))
    result["syntax_valid"] = valid
    ui.step_ok("Syntax Validation", found=valid)

    if not valid:
        result["summary"] = "invalid email format"
        return result

    domain = email.split("@", 1)[1].lower()
    disposable = domain in DISPOSABLE_DOMAINS
    result["disposable_domain"] = disposable
    ui.step_ok("Disposable Domain Check", found=disposable, extra="flagged" if disposable else "clean")

    ui.info(f"Checking MX records for {domain}...")
    mx = _mx_records(domain, timeout)
    result["mx"] = mx
    ui.step_ok("MX Records", found=bool(mx.get("records")))

    ui.info("Checking breach exposure (HIBP, optional)...")
    hibp = _hibp_check(email, config.get("hibp_api_key"), timeout)
    result["hibp"] = hibp
    if "breached" in hibp:
        ui.step_ok("Breach Exposure (HIBP)", found=hibp["breached"],
                   extra=f"{len(hibp['breaches'])} breaches" if hibp["breached"] else "")
    else:
        ui.info(f"  HIBP check skipped/failed: {hibp.get('skipped') or hibp.get('error')}")

    result["summary"] = (
        f"valid={valid}, disposable={disposable}, mx_records={len(mx.get('records', []))}"
    )
    return result
