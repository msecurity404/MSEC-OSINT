"""
MSEC.URITY - IP Intelligence module.
Uses ip-api.com (free, no key, rate-limited) for geolocation/ASN, plus stdlib reverse DNS.
"""
import socket
import requests


def _reverse_dns(ip):
    try:
        host, _, _ = socket.gethostbyaddr(ip)
        return host
    except Exception:
        return None


def _geolocate(ip, timeout):
    try:
        resp = requests.get(
            f"http://ip-api.com/json/{ip}?fields=status,message,country,regionName,city,zip,"
            f"lat,lon,isp,org,as,proxy,hosting,query",
            timeout=timeout,
        )
        data = resp.json()
        if data.get("status") != "success":
            return {"error": data.get("message", "lookup failed")}
        return data
    except Exception as e:
        return {"error": str(e)}


def run(ip, config, ui):
    timeout = config.get("request_timeout", 8)
    result = {"target": ip}

    ui.info("Resolving reverse DNS (PTR)...")
    ptr = _reverse_dns(ip)
    result["reverse_dns"] = ptr
    ui.step_ok("Reverse DNS", found=bool(ptr), extra=ptr or "")

    ui.info("Querying geolocation / ASN data...")
    geo = _geolocate(ip, timeout)
    result["geolocation"] = geo
    ui.step_ok("Geolocation / ASN", found="error" not in geo,
               extra=f"{geo.get('city','?')}, {geo.get('country','?')}" if "error" not in geo else "")

    if "error" not in geo:
        flag_proxy = geo.get("proxy") or geo.get("hosting")
        ui.step_ok("VPN/Hosting Flag", found=bool(flag_proxy), extra="likely datacenter/proxy" if flag_proxy else "residential/ISP")
        result["is_proxy_or_hosting"] = bool(flag_proxy)

    summary = (
        f"{geo.get('city','?')}, {geo.get('country','?')} | ISP: {geo.get('isp','?')}"
        if "error" not in geo else "geolocation unavailable"
    )
    result["summary"] = summary
    return result
