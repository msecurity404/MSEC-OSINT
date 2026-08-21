"""
MSEC OSINT
Professional Terminal UI
Kali Linux • Debian • Ubuntu • Termux

Brand: MSEC OSINT
Tagline: OSINT • INTELLIGENCE • ANALYSIS
"""

import os
import sys
import time
import shutil
import platform
from datetime import datetime


# ============================================================
# COLORS
# ============================================================

try:
    from colorama import init as _cinit, Fore, Style

    _cinit(autoreset=True)

    C_CY = Fore.CYAN
    C_GR = Fore.GREEN
    C_YL = Fore.YELLOW
    C_RD = Fore.RED
    C_MG = Fore.MAGENTA
    C_WH = Fore.WHITE

    C_DIM = Style.DIM
    C_RST = Style.RESET_ALL
    C_BOLD = Style.BRIGHT

except ImportError:
    C_CY = ""
    C_GR = ""
    C_YL = ""
    C_RD = ""
    C_MG = ""
    C_WH = ""

    C_DIM = ""
    C_RST = ""
    C_BOLD = ""


# ============================================================
# MSEC OSINT BRAND
# ============================================================

VERSION = "2.0.0"
CODENAME = "INTELLIGENCE CORE"

PROJECT_NAME = "MSEC OSINT"
TAGLINE = "OSINT • INTELLIGENCE • ANALYSIS"


# ============================================================
# ASCII BLOCK LOGO
# ============================================================

BANNER = r"""
███╗   ███╗███████╗███████╗ ██████╗
████╗ ████║██╔════╝██╔════╝██╔════╝
██╔████╔██║███████╗█████╗  ██║
██║╚██╔╝██║╚════██║██╔══╝  ██║
██║ ╚═╝ ██║███████║███████╗╚██████╗
╚═╝     ╚═╝╚══════╝╚══════╝ ╚═════╝

 ██████╗ ███████╗██╗███╗   ██╗████████╗
██╔═══██╗██╔════╝██║████╗  ██║╚══██╔══╝
██║   ██║███████╗██║██╔██╗ ██║   ██║
██║   ██║╚════██║██║██║╚██╗██║   ██║
╚██████╔╝███████║██║██║ ╚████║   ██║
 ╚═════╝ ╚══════╝╚═╝╚═╝  ╚═══╝   ╚═╝
"""


# ============================================================
# MENU
# ============================================================

MENU_ITEMS = [
    ("1", "Username Intelligence", "USER"),
    ("2", "Domain Intelligence", "DOMAIN"),
    ("3", "IP Intelligence", "NETWORK"),
    ("4", "Email Intelligence", "EMAIL"),
    ("5", "DNS & WHOIS", "DNS"),
    ("6", "Metadata Analysis", "FILE"),
    ("7", "Technology Detection", "TECH"),
    ("8", "Report Generator", "REPORT"),
    ("9", "Scan History", "HISTORY"),
    ("0", "Exit", "EXIT"),
]


# ============================================================
# TERMINAL HELPERS
# ============================================================

def term_width(default=80):
    try:
        return max(shutil.get_terminal_size().columns, 60)
    except Exception:
        return default


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def terminal_title(title=None):
    title = title or f"{PROJECT_NAME} v{VERSION}"

    try:
        sys.stdout.write(f"\033]0;{title}\007")
        sys.stdout.flush()
    except Exception:
        pass


def strip_ansi(text):
    import re

    return re.sub(
        r"\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])",
        "",
        str(text)
    )


def center(text, width=None):
    width = width or term_width()
    return str(text).center(width)


def timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# ============================================================
# BASIC UI
# ============================================================

def divider(char="─"):
    print(C_DIM + char * term_width() + C_RST)


def info(msg):
    print(f"{C_CY}[•]{C_RST} {msg}")


def success(msg):
    print(f"{C_GR}[✓]{C_RST} {msg}")


def warn(msg):
    print(f"{C_YL}[!]{C_RST} {msg}")


def err(msg):
    print(f"{C_RD}[✗]{C_RST} {msg}")


def debug(msg):
    print(f"{C_DIM}[DEBUG]{C_RST} {msg}")


# ============================================================
# MAIN MSEC OSINT BANNER
# ============================================================

def print_banner():

    terminal_title()

    width = min(term_width(), 100)

    print()

    # Top border
    print(
        C_CY
        + C_BOLD
        + "╔"
        + "═" * (width - 2)
        + "╗"
        + C_RST
    )

    # ASCII logo
    for line in BANNER.splitlines():

        if not line.strip():
            print(
                C_CY
                + "║"
                + " " * (width - 2)
                + "║"
                + C_RST
            )
            continue

        clean_line = strip_ansi(line)

        if len(clean_line) > width - 4:
            clean_line = clean_line[:width - 4]

        padding_left = (
            (width - 2 - len(clean_line)) // 2
        )

        padding_right = (
            width
            - 2
            - len(clean_line)
            - padding_left
        )

        print(
            C_CY
            + "║"
            + " " * padding_left
            + C_BOLD
            + clean_line
            + C_RST
            + " " * padding_right
            + C_CY
            + "║"
            + C_RST
        )

    # Bottom border
    print(
        C_CY
        + C_BOLD
        + "╚"
        + "═" * (width - 2)
        + "╝"
        + C_RST
    )

    print()

    print(
        C_MG
        + C_BOLD
        + center("MSEC OSINT", width)
        + C_RST
    )

    print(
        C_DIM
        + center(TAGLINE, width)
        + C_RST
    )

    print()

    print(
        C_DIM
        + center(
            f"Version {VERSION}  •  {CODENAME}  •  {platform.system()}",
            width
        )
        + C_RST
    )

    print()


# ============================================================
# STATUS HEADER
# ============================================================

def status_header(status="ONLINE"):

    width = min(term_width(), 90)

    normalized = status.upper()

    if normalized in (
        "ONLINE",
        "READY",
        "COMPLETE",
        "COMPLETED",
        "SUCCESS",
    ):
        status_color = C_GR
    elif normalized in (
        "ERROR",
        "FAILED",
        "OFFLINE",
    ):
        status_color = C_RD
    else:
        status_color = C_YL

    content = (
        f"  {PROJECT_NAME}"
        f"   STATUS: {normalized}"
    )

    print(
        C_CY
        + "╭"
        + "─" * (width - 2)
        + "╮"
        + C_RST
    )

    print(
        C_CY
        + "│"
        + C_RST
        + C_BOLD
        + f"  {PROJECT_NAME}"
        + C_RST
        + f"   STATUS: "
        + status_color
        + C_BOLD
        + normalized
        + C_RST
        + " " * max(
            1,
            width - len(strip_ansi(content)) - 2
        )
        + C_CY
        + "│"
        + C_RST
    )

    print(
        C_CY
        + "╰"
        + "─" * (width - 2)
        + "╯"
        + C_RST
    )


# ============================================================
# MENU
# ============================================================

def print_menu():

    width = min(term_width(), 90)

    print(
        C_CY
        + C_BOLD
        + "╭"
        + "─" * (width - 2)
        + "╮"
        + C_RST
    )

    title = "  MSEC OSINT INTELLIGENCE MODULES"

    print(
        C_CY
        + "│"
        + C_RST
        + C_BOLD
        + title
        + " " * max(
            1,
            width - len(title) - 2
        )
        + C_CY
        + "│"
        + C_RST
    )

    print(
        C_CY
        + "├"
        + "─" * (width - 2)
        + "┤"
        + C_RST
    )

    for key, label, category in MENU_ITEMS:

        if key == "0":
            color = C_RD
        elif key in ("8", "9"):
            color = C_MG
        else:
            color = C_CY

        line = (
            f"  {color}{C_BOLD}[{key}]{C_RST} "
            f"{label:<27}"
            f"{C_DIM}{category}{C_RST}"
        )

        padding = max(
            1,
            width - len(strip_ansi(line)) - 2
        )

        print(
            C_CY
            + "│"
            + C_RST
            + line
            + " " * padding
            + C_CY
            + "│"
            + C_RST
        )

    print(
        C_CY
        + "╰"
        + "─" * (width - 2)
        + "╯"
        + C_RST
    )

    print()


# ============================================================
# INTELLIGENCE STATUS BOX
# ============================================================

def status_box(target, status="ANALYZING", modules="00"):

    width = min(term_width(), 90)

    title = " MSEC OSINT INTELLIGENCE "

    print(
        C_MG
        + "╭──"
        + title
        + "─" * max(
            1,
            width - len(title) - 5
        )
        + "╮"
        + C_RST
    )

    rows = [
        ("TARGET", str(target)),
        ("STATUS", str(status)),
        ("MODULES", str(modules)),
    ]

    for label, value in rows:

        if label == "STATUS":
            value_display = (
                C_YL
                + C_BOLD
                + value
                + C_RST
            )
        elif label == "TARGET":
            value_display = (
                C_CY
                + value
                + C_RST
            )
        else:
            value_display = value

        raw = f"  {label:<9}: {value}"

        padding = max(
            1,
            width - len(raw) - 2
        )

        print(
            C_MG
            + "│"
            + C_RST
            + f"  {label:<9}: "
            + value_display
            + " " * padding
            + C_MG
            + "│"
            + C_RST
        )

    print(
        C_MG
        + "╰"
        + "─" * (width - 2)
        + "╯"
        + C_RST
    )


# ============================================================
# MODULE HEADER
# ============================================================

def module_start(name, target=None):

    print()

    divider()

    print(
        C_CY
        + C_BOLD
        + f"  [ MSEC OSINT MODULE ]  {name}"
        + C_RST
    )

    if target:
        print(
            C_DIM
            + f"  Target: {target}"
            + C_RST
        )

    print()


# ============================================================
# MODULE RESULTS
# ============================================================

def step_ok(label, found=True, extra=""):

    dots = "." * max(
        3,
        34 - len(label)
    )

    if found:
        tag = f"{C_GR}FOUND{C_RST}"
        symbol = f"{C_GR}+{C_RST}"
    else:
        tag = f"{C_DIM}NOT FOUND{C_RST}"
        symbol = f"{C_YL}-{C_RST}"

    line = (
        f"[{symbol}] "
        f"{label} "
        f"{C_DIM}{dots}{C_RST} "
        f"{tag}"
    )

    if extra:
        line += (
            f"  {C_DIM}"
            f"({extra})"
            f"{C_RST}"
        )

    print(line)


def step_fail(label, reason=""):

    dots = "." * max(
        3,
        34 - len(label)
    )

    suffix = (
        f" - {reason}"
        if reason
        else ""
    )

    print(
        f"[{C_RD}!{C_RST}] "
        f"{label} "
        f"{C_DIM}{dots}{C_RST} "
        f"{C_RD}ERROR{C_RST}"
        f"{suffix}"
    )


def step_skip(label, reason=""):

    dots = "." * max(
        3,
        34 - len(label)
    )

    suffix = (
        f" - {reason}"
        if reason
        else ""
    )

    print(
        f"[{C_YL}~{C_RST}] "
        f"{label} "
        f"{C_DIM}{dots}{C_RST} "
        f"{C_YL}SKIPPED{C_RST}"
        f"{suffix}"
    )


# ============================================================
# PROGRESS BAR
# ============================================================

def progress_bar(duration=0.6, width=30):

    steps = 24

    for i in range(steps + 1):

        pct = int(
            (i / steps) * 100
        )

        filled = int(
            width * i / steps
        )

        bar = (
            C_CY
            + "█" * filled
            + C_DIM
            + "░" * (width - filled)
            + C_RST
        )

        sys.stdout.write(
            f"\r  {bar} "
            f"{C_BOLD}{pct:3d}%{C_RST}"
        )

        sys.stdout.flush()

        time.sleep(
            max(
                duration / steps,
                0
            )
        )

    print()


# ============================================================
# SPINNER
# ============================================================

def spinner(message="Processing", duration=1.0):

    frames = [
        "⠋",
        "⠙",
        "⠹",
        "⠸",
        "⠼",
        "⠴",
        "⠦",
        "⠧",
        "⠇",
        "⠏",
    ]

    end = time.time() + duration
    index = 0

    while time.time() < end:

        frame = frames[
            index % len(frames)
        ]

        sys.stdout.write(
            f"\r{C_CY}{frame}{C_RST} "
            f"{message}..."
        )

        sys.stdout.flush()

        time.sleep(0.08)

        index += 1

    sys.stdout.write(
        f"\r{C_GR}✓{C_RST} "
        f"{message} complete.   \n"
    )


# ============================================================
# SUMMARY BOX
# ============================================================

def summary_box(title, values):

    width = min(term_width(), 90)

    print()

    print(
        C_CY
        + "╭── "
        + title
        + " "
        + "─" * max(
            1,
            width - len(title) - 6
        )
        + "╮"
        + C_RST
    )

    for key, value in values.items():

        line = (
            f"  {key:<18}: "
            f"{value}"
        )

        padding = max(
            1,
            width - len(strip_ansi(line)) - 2
        )

        print(
            C_CY
            + "│"
            + C_RST
            + line
            + " " * padding
            + C_CY
            + "│"
            + C_RST
        )

    print(
        C_CY
        + "╰"
        + "─" * (width - 2)
        + "╯"
        + C_RST
    )


# ============================================================
# REPORT READY
# ============================================================

def report_ready_banner():

    width = min(term_width(), 76)

    print()

    print(
        C_GR
        + C_BOLD
        + "╭"
        + "─" * (width - 2)
        + "╮"
        + C_RST
    )

    print(
        C_GR
        + "│"
        + C_RST
        + C_BOLD
        + center(
            "MSEC OSINT",
            width - 2
        )
        + C_RST
        + C_GR
        + "│"
        + C_RST
    )

    print(
        C_GR
        + "│"
        + C_RST
        + center(
            "INTELLIGENCE REPORT READY",
            width - 2
        )
        + C_GR
        + "│"
        + C_RST
    )

    print(
        C_GR
        + "╰"
        + "─" * (width - 2)
        + "╯"
        + C_RST
    )

    print()


# ============================================================
# FOOTER
# ============================================================

def footer():

    divider()

    print(
        C_DIM
        + center(
            f"{PROJECT_NAME} v{VERSION}"
            f" • {TAGLINE}",
            term_width()
        )
        + C_RST
    )

    print()


# ============================================================
# STARTUP
# ============================================================

def startup():

    clear()

    print_banner()

    status_header("ONLINE")

    info(
        "Initializing MSEC OSINT intelligence core..."
    )

    progress_bar(0.5)

    success("Core initialized")
    success("Module registry loaded")
    success("Reporting engine ready")
    success("Database connection ready")

    print()

    divider()

    print(
        C_YL
        + "  Authorized use only."
        + C_RST
    )

    print()

    footer()
