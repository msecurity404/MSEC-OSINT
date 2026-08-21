"""
MSEC.URITY - Domain Intelligence module.
Passive collection only: WHOIS, DNS records, subdomains via Certificate Transparency (crt.sh).
"""
import requests

try:
    import dns.resolver
    HAS_DNS = True
except ImportError:
    HAS_DNS = False

try:
    import whois as whois_lib
    HAS_WHOIS = True
except ImportError:
    HAS_WHOIS = False


def _get_whois(domain):
    if not HAS_WHOIS:
        return {"error": "python-whois not installed"}
    try:
        w = whois_lib.whois(domain)
        return {
            "registrar": str(w.registrar) if w.registrar else None,
            "creation_date": str(w.creation_date),
            "expiration_date": str(w.expiration_date),
            "name_servers": list(w.name_servers) if w.name_servers else [],
            "org": str(w.get("org")) if hasattr(w, "get") else None,
            "country": str(w.get("country")) if hasattr(w, "get") else None,
        }
    except Exception as e:
        return {"error": str(e)}


def _get_dns(domain):
    if not HAS_DNS:
        return {"error": "dnspython not installed"}
    records = {}
    for rtype in ["A", "AAAA", "MX", "NS", "TXT"]:
        try:
            answers = dns.resolver.resolve(domain, rtype, lifetime=6)
            records[rtype] = [str(r).strip('"') for r in answers]
        except Exception:
            records[rtype] = []
    return records


def _get_subdomains(domain, timeout):
    try:
        resp = requests.get(
            f"https://crt.sh/?q=%25.{domain}&output=json",
            timeout=timeout,
        )
        if resp.status_code != 200:
            return {"error": f"crt.sh returned {resp.status_code}", "subdomains": []}
        data = resp.json()
        names = set()
        for entry in data:
            for n in entry.get("name_value", "").split("\n"):
                n = n.strip().lower()
                if n and "*" not in n:
                    names.add(n)
        return {"subdomains": sorted(names)}
    except Exception as e:
        return {"error": str(e), "subdomains": []}


def run(domain, config, ui):
    timeout = config.get("request_timeout", 8)
    result = {}

    ui.info("Querying WHOIS registry...")
    result["whois"] = _get_whois(domain)
    ui.step_ok("WHOIS Record", found="error" not in result["whois"])

    ui.info("Resolving DNS records...")
    result["dns"] = _get_dns(domain)
    ui.step_ok("DNS Records", found=any(result["dns"].values()) if isinstance(result["dns"], dict) and "error" not in result["dns"] else False)

    ui.info("Querying certificate transparency logs (crt.sh)...")
    sub = _get_subdomains(domain, timeout)
    result["subdomains"] = sub
    ui.step_ok("Subdomains (CT logs)", found=bool(sub.get("subdomains")),
               extra=f"{len(sub.get('subdomains', []))} found")

    summary = (
        f"WHOIS {'OK' if 'error' not in result['whois'] else 'N/A'}, "
        f"{len(sub.get('subdomains', []))} subdomains, "
        f"{sum(len(v) for v in result['dns'].values()) if 'error' not in result['dns'] else 0} DNS records"
    )
    result["summary"] = summary
    result["target"] = domain
    return result
