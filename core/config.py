"""
MSEC.URITY - Configuration loader.

Optional API integrations are read from config.json.
All keys are optional and modules should degrade gracefully.

Compatible with:
- Kali Linux
- Debian / Ubuntu
- Termux / Android
"""

import json
import os


CONFIG_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "config.json"
)


DEFAULT_CONFIG = {
    "hibp_api_key": "",
    "shodan_api_key": "",
    "virustotal_api_key": "",

    # DNS servers used by MSEC-OSINT.
    # Explicit DNS servers are important on Termux because
    # /etc/resolv.conf may not exist.
    "dns_servers": [
        "1.1.1.1",
        "8.8.8.8"
    ],

    "request_timeout": 8,

    "user_agent": "MSEC-OSINT/1.0 (+authorized-recon)"
}


def load_config():
    """
    Load config.json.

    If config.json does not exist, create it automatically
    using DEFAULT_CONFIG.

    Missing keys are automatically filled from DEFAULT_CONFIG.
    """

    if not os.path.exists(CONFIG_PATH):
        try:
            with open(CONFIG_PATH, "w", encoding="utf-8") as f:
                json.dump(
                    DEFAULT_CONFIG,
                    f,
                    indent=2,
                    ensure_ascii=False
                )
        except Exception:
            pass

        return dict(DEFAULT_CONFIG)

    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            cfg = json.load(f)

        if not isinstance(cfg, dict):
            return dict(DEFAULT_CONFIG)

        merged = dict(DEFAULT_CONFIG)
        merged.update(cfg)

        # Make sure dns_servers is always a valid list.
        if not isinstance(merged.get("dns_servers"), list):
            merged["dns_servers"] = list(
                DEFAULT_CONFIG["dns_servers"]
            )

        # Remove empty DNS server entries.
        merged["dns_servers"] = [
            str(server).strip()
            for server in merged["dns_servers"]
            if str(server).strip()
        ]

        # If the list became empty, restore defaults.
        if not merged["dns_servers"]:
            merged["dns_servers"] = list(
                DEFAULT_CONFIG["dns_servers"]
            )

        return merged

    except Exception:
        return dict(DEFAULT_CONFIG)
