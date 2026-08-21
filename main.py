#!/usr/bin/env python3
"""
MSEC.URITY - OSINT CORE
Modular Open Source Intelligence Framework
Runs on Kali Linux, Debian, Ubuntu, and Termux (Android).

Legal notice: use only against targets you own or are explicitly authorized to assess.
"""
import sys
import os
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core import ui
from core.config import load_config
from core.logger import get_logger
from core import db, report

from modules import (
    username_intel,
    domain_intel,
    ip_intel,
    email_intel,
    dns_whois,
    metadata_intel,
    tech_detect,
)

logger = get_logger()

MODULE_MAP = {
    "1": ("Username Intelligence", username_intel, "Enter username"),
    "2": ("Domain Intelligence", domain_intel, "Enter domain (e.g. example.com)"),
    "3": ("IP Intelligence", ip_intel, "Enter IP address"),
    "4": ("Email Intelligence", email_intel, "Enter email address"),
    "5": ("DNS & WHOIS", dns_whois, "Enter domain"),
    "6": ("Metadata Analysis", metadata_intel, "Enter local file path (image/pdf)"),
    "7": ("Technology Detection", tech_detect, "Enter URL or domain"),
}


class Session:
    """Holds results collected across module runs for the current run of the tool."""

    def __init__(self):
        self.results = {}   # module_name -> result dict
        self.last_target = None


def run_module(key, session, config):
    label, module, prompt = MODULE_MAP[key]
    target = input(f"\n{prompt} > ").strip()
    if not target:
        ui.warn("No target provided, returning to menu.")
        return

    session.last_target = target
    ui.divider()
    ui.status_box(target, status="ANALYZING", modules=f"{len(MODULE_MAP):02d}")
    print()

    start = time.time()
    try:
        result = module.run(target, config, ui)
    except Exception as e:
        ui.err(f"Module crashed: {e}")
        logger.exception(f"{label} failed for target={target}")
        return
    elapsed = time.time() - start

    ui.info("Generating intelligence summary...")
    ui.progress_bar(duration=0.5)

    session.results[label] = result
    summary = result.get("summary", "completed")
    db.save_scan(label, target, summary, result)
    logger.info(f"{label} | target={target} | {summary} | {elapsed:.2f}s")

    print()
    ui.info(f"Summary: {summary}")
    ui.divider()


def generate_report(session):
    if not session.results:
        ui.warn("No results collected yet this session. Run at least one module first.")
        return

    target = session.last_target or "session"
    ui.divider()
    ui.info(f"Compiling intelligence report for '{target}' "
            f"({len(session.results)} module(s))...")
    ui.progress_bar(duration=0.8)

    json_path = report.generate_json(target, session.results)
    html_path = report.generate_html(target, session.results)

    ui.report_ready_banner()
    print(f"  JSON  : {json_path}")
    print(f"  HTML  : {html_path}")
    ui.divider()


def show_history():
    ui.divider()
    rows = db.fetch_history(limit=15)
    if not rows:
        ui.info("No scan history yet.")
    else:
        print(f"{'ID':<4}{'Timestamp':<21}{'Module':<24}{'Target':<25}Summary")
        for r_id, ts, mod, tgt, summ in rows:
            print(f"{r_id:<4}{ts:<21}{mod[:22]:<24}{tgt[:23]:<25}{summ}")
    ui.divider()


def main():
    config = load_config()
    session = Session()

    ui.print_banner()
    print("  Intelligence • Analysis • Insight".center(ui.term_width()))
    ui.divider()
    ui.warn("Authorized use only — scan targets you own or have explicit permission to assess.")

    while True:
        ui.print_menu()
        choice = input("\nSelect module > ").strip()

        if choice == "0":
            ui.info("Exiting MSEC-OSINT. Stay authorized, stay sharp.")
            break
        elif choice in MODULE_MAP:
            run_module(choice, session, config)
        elif choice == "8":
            generate_report(session)
        elif choice == "9":
            show_history()
        else:
            ui.warn("Invalid selection.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print()
        ui.info("Interrupted. Exiting.")
        sys.exit(0)
