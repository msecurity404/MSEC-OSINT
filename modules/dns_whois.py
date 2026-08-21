"""
MSEC.URITY - DNS & WHOIS deep-dive module.
Broader record set than domain_intel (SOA, CNAME, PTR-ready) plus raw WHOIS text.
"""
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

RECORD_TYPES = ["A", "AAAA", "MX", "NS", "TXT", "SOA", "CNAME"]


def run(domain, config, ui):
    result = {"target": domain, "records": {}}

    if not HAS_DNS:
        ui.step_fail("DNS Resolver", "dnspython not installed (pip install dnspython)")
        result["records"]["error"] = "dnspython not installed"
    else:
        for rtype in RECORD_TYPES:
            try:
                answers = dns.resolver.resolve(domain, rtype, lifetime=6)
                values = [str(r).strip('"') for r in answers]
                result["records"][rtype] = values
                ui.step_ok(f"{rtype} Record", found=bool(values))
            except Exception:
                result["records"][rtype] = []
                ui.step_ok(f"{rtype} Record", found=False)

    ui.info("Fetching raw WHOIS text...")
    if not HAS_WHOIS:
        result["whois_raw"] = None
        ui.step_fail("WHOIS Raw", "python-whois not installed (pip install python-whois)")
    else:
        try:
            w = whois_lib.whois(domain)
            result["whois_raw"] = {k: str(v) for k, v in dict(w).items()}
            ui.step_ok("WHOIS Raw", found=True)
        except Exception as e:
            result["whois_raw"] = None
            ui.step_fail("WHOIS Raw", str(e))

    total_records = sum(len(v) for v in result["records"].values() if isinstance(v, list))
    result["summary"] = f"{total_records} DNS records collected"
    return result
