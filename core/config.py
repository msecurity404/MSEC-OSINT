"""
MSEC.URITY - Configuration loader.
Optional API integrations are read from config.json (never hardcoded).
Every key is optional; modules degrade gracefully to free/no-key sources when absent.
"""
import json
import os

CONFIG_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "config.json"
)

DEFAULT_CONFIG = {
    "hibp_api_key": "",
    "shodan_api_key": "",
    "virustotal_api_key": "",
    "request_timeout": 8,
    "user_agent": "MSEC-OSINT/1.0 (+authorized-recon)"
}


def load_config():
    if not os.path.exists(CONFIG_PATH):
        with open(CONFIG_PATH, "w", encoding="utf-8") as f:
            json.dump(DEFAULT_CONFIG, f, indent=2)
        return dict(DEFAULT_CONFIG)
    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            cfg = json.load(f)
        merged = dict(DEFAULT_CONFIG)
        merged.update(cfg)
        return merged
    except Exception:
        return dict(DEFAULT_CONFIG)
