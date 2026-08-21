"""
MSEC.URITY - Technology Detection module.
Sends ONE standard HTTP GET (same as any browser visiting the site) and fingerprints
the response headers + HTML body against known technology signatures.
"""
import re
import requests

SIGNATURES = {
    "WordPress": [r"wp-content", r"wp-includes", r'name="generator" content="WordPress'],
    "Joomla": [r"/media/jui/", r'name="generator" content="Joomla'],
    "Drupal": [r"Drupal.settings", r'name="generator" content="Drupal'],
    "Shopify": [r"cdn\.shopify\.com", r"Shopify\.theme"],
    "Wix": [r"static\.wixstatic\.com", r"wix-code"],
    "Squarespace": [r"static1\.squarespace\.com"],
    "React": [r"data-reactroot", r"__REACT_DEVTOOLS"],
    "Vue.js": [r"__vue__", r"data-v-"],
    "Angular": [r"ng-version", r"angular\.js"],
    "jQuery": [r"jquery(\.min)?\.js"],
    "Bootstrap": [r"bootstrap(\.min)?\.css"],
    "Cloudflare": [r"cloudflare"],
    "Nginx": [r"nginx"],
    "Apache": [r"apache"],
    "PHP": [r"\.php"],
    "Google Analytics": [r"google-analytics\.com", r"gtag\("],
    "Google Tag Manager": [r"googletagmanager\.com"],
    "Next.js": [r"__NEXT_DATA__"],
    "Laravel": [r"laravel_session"],
    "Django": [r"csrfmiddlewaretoken"],
}

HEADER_TECH_HINTS = {
    "server": "Server Header",
    "x-powered-by": "X-Powered-By Header",
    "x-generator": "X-Generator Header",
}


def run(url, config, ui):
    timeout = config.get("request_timeout", 8)
    ua = config.get("user_agent", "MSEC-OSINT/1.0")
    if not url.startswith("http"):
        url = "https://" + url

    result = {"target": url, "detected": {}}

    ui.info(f"Fetching {url} ...")
    try:
        resp = requests.get(url, timeout=timeout, headers={"User-Agent": ua}, allow_redirects=True)
    except requests.RequestException as e:
        ui.step_fail("HTTP Request", str(e))
        result["error"] = str(e)
        result["summary"] = "unreachable"
        return result

    body = resp.text
    headers = {k.lower(): v for k, v in resp.items()} if hasattr(resp, "items") else dict(resp.headers)
    headers = {k.lower(): v for k, v in resp.headers.items()}

    result["http_status"] = resp.status_code
    result["headers"] = headers
    ui.step_ok("HTTP Response", found=True, extra=f"status {resp.status_code}")

    for header_key, label in HEADER_TECH_HINTS.items():
        if header_key in headers:
            result["detected"][label] = headers[header_key]
            ui.step_ok(label, found=True, extra=headers[header_key])

    matched = []
    haystack = body + " " + " ".join(headers.values())
    for tech, patterns in SIGNATURES.items():
        for pat in patterns:
            if re.search(pat, haystack, re.IGNORECASE):
                matched.append(tech)
                break
    result["detected"]["technologies"] = matched
    ui.step_ok("Technology Fingerprints", found=bool(matched),
               extra=", ".join(matched) if matched else "")

    result["summary"] = f"{len(matched)} technologies detected, HTTP {resp.status_code}"
    return result
