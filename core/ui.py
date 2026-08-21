"""
MSEC OSINT
Professional Terminal UI
Kali Linux • Debian • Ubuntu • Termux

UI rendering helpers:
- MSEC OSINT branding
- banners
- menus
- status panels
- progress bars
- module results
- reports
- terminal utilities

Pure stdlib + optional colorama.
"""

import os
import sys
import time
import shutil
import platform
from datetime import datetime


try:
    from colorama import init as _cinit, Fore, Back, Style

    _cinit(autoreset=True)

    C_CY = Fore.CYAN
    C_GR = Fore.GREEN
    C_YL = Fore.YELLOW
    C_RD = Fore.RED
    C_MG = Fore.MAGENTA
    C_BL = Fore.BLUE
    C_WH = Fore.WHITE
    C_BK = Fore.BLACK

    BG_CY = Back.CYAN
    BG_GR = Back.GREEN
    BG_YL = Back.YELLOW
    BG_RD = Back.RED
    BG_MG = Back.MAGENTA
    BG_BL = Back.BLUE
    BG_WH = Back.WHITE
    BG_BK = Back.BLACK

    C_DIM = Style.DIM
    C_RST = Style.RESET_ALL
    C_BOLD = Style.BRIGHT
    C_NORMAL = Style.NORMAL

except ImportError:

    C_CY = ""
    C_GR = ""
    C_YL = ""
    C_RD = ""
    C_MG = ""
    C_BL = ""
    C_WH = ""
    C_BK = ""

    BG_CY = ""
    BG_GR = ""
    BG_YL = ""
    BG_RD = ""
    BG_MG = ""
    BG_BL = ""
    BG_WH = ""
    BG_BK = ""

    C_DIM = ""
    C_RST = ""
    C_BOLD = ""
    C_NORMAL = ""


VERSION = "2.0.0"
CODENAME = "INTELLIGENCE CORE"

PROJECT_NAME = "MSEC OSINT"
TAGLINE = "OSINT • INTELLIGENCE • ANALYSIS"

ASCII_LOGO = r"""
███╗   ███╗███████╗███████╗ ██████╗
████╗ ████║██╔════╝██╔════╝██╔════╝
██╔████╔██║███████╗█████╗  ██║
██║╚██╔╝██║╚════██║██╔══╝  ██║
██║ ╚═╝ ██║███████║███████╗╚██████╗
╚═╝     ╚═╝╚══════╝╚══════╝ ╚═════╝
"""

ASCII_LOGO_SMALL = r"""
╔╦╗╔═╗╔═╗╔═╗  ╔═╗╔═╗╦╔╗╔╔╦╗
║║║╚═╗║╣ ║    ║ ║╚═╗║║║║ ║
╩ ╩╚═╝╚═╝╚═╝  ╚═╝╚═╝╩╝╚╝ ╩
"""


MENU_ITEMS = [
    ("1", "Username Intelligence", "USER", "🔍"),
    ("2", "Domain Intelligence", "DOMAIN", "🌐"),
    ("3", "IP Intelligence", "NETWORK", "📡"),
    ("4", "Email Intelligence", "EMAIL", "📧"),
    ("5", "DNS & WHOIS", "DNS", "🔎"),
    ("6", "Metadata Analysis", "FILE", "📄"),
    ("7", "Technology Detection", "TECH", "⚡"),
    ("8", "Report Generator", "REPORT", "📊"),
    ("9", "Scan History", "HISTORY", "📋"),
    ("0", "Exit", "EXIT", "🚪"),
]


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


def print_banner():
    terminal_title()

    width = min(term_width(), 100)

    print()

    logo_lines = ASCII_LOGO.splitlines()

    for i, line in enumerate(logo_lines):
        if i < 2:
            color = C_CY
        elif i < 4:
            color = C_GR
        else:
            color = C_MG

        print(C_BOLD + color + center(line, width) + C_RST)

    print()

    name_padding = " " * 4
    name_text = f"{name_padding}{PROJECT_NAME}{name_padding}"

    print(
        BG_CY
        + C_BK
        + C_BOLD
        + center(name_text, width)
        + C_RST
    )

    print()

    print(
        C_DIM
        + center(TAGLINE, width)
        + C_RST
    )

    print()

    divider("═")

    version_info = (
        f"  ⚡ Version {C_BOLD}{VERSION}{C_RST}{C_DIM}"
        f"  •  🎯 {CODENAME}"
        f"  •  💻 {platform.system()}"
    )

    print(
        C_DIM
        + center(version_info, width)
        + C_RST
    )

    divider("═")

    print()


def status_header(status="ONLINE"):
    width = min(term_width(), 100)

    normalized = status.upper()

    status_map = {
        "ONLINE": (C_GR, BG_GR, "●"),
        "READY": (C_GR, BG_GR, "●"),
        "COMPLETE": (C_GR, BG_GR, "●"),
        "COMPLETED": (C_GR, BG_GR, "●"),
        "SUCCESS": (C_GR, BG_GR, "●"),
        "ERROR": (C_RD, BG_RD, "●"),
        "FAILED": (C_RD, BG_RD, "●"),
        "OFFLINE": (C_RD, BG_RD, "●"),
        "ANALYZING": (C_YL, BG_YL, "◐"),
        "SCANNING": (C_YL, BG_YL, "◐"),
    }

    fg_color, bg_color, dot = status_map.get(
        normalized,
        (C_YL, BG_YL, "●")
    )

    print(
        C_CY
        + C_BOLD
        + "╭"
        + "═" * (width - 2)
        + "╮"
        + C_RST
    )

    left_text = f"  {C_BOLD}{PROJECT_NAME}{C_RST}"

    status_text = (
        f"{fg_color}{C_BOLD}{dot} STATUS: "
        f"{normalized}{C_RST}"
    )

    left_len = len(strip_ansi(left_text))
    status_len = len(strip_ansi(status_text))

    padding = width - left_len - status_len - 4

    print(
        C_CY
        + "║"
        + C_RST
        + left_text
        + " " * max(1, padding)
        + status_text
        + C_CY
        + "║"
        + C_RST
    )

    print(
        C_CY
        + C_BOLD
        + "╰"
        + "═" * (width - 2)
        + "╯"
        + C_RST
    )


def print_menu():
    width = min(term_width(), 100)

    print(
        C_CY
        + C_BOLD
        + "╭"
        + "═" * (width - 2)
        + "╮"
        + C_RST
    )

    title = "  🔥 MSEC OSINT INTELLIGENCE MODULES 🔥"

    print(
        C_CY
        + "║"
        + C_RST
        + C_BOLD
        + C_CY
        + title
        + " " * max(1, width - len(strip_ansi(title)) - 4)
        + C_CY
        + "║"
        + C_RST
    )

    print(
        C_CY
        + "╠"
        + "═" * (width - 2)
        + "╣"
        + C_RST
    )

    for key, label, category, icon in MENU_ITEMS:

        if key == "0":
            color = C_RD
            bg = BG_RD
        elif key in ("8", "9"):
            color = C_MG
            bg = BG_MG
        else:
            color = C_CY
            bg = BG_CY

        line = (
            f"  {bg}{C_BK}{C_BOLD} [{key}] {C_RST} "
            f"{icon} {label:<27}"
            f"{C_DIM}[{category}]{C_RST}"
        )

        padding = max(1, width - len(strip_ansi(line)) - 2)

        print(
            C_CY
            + "║"
            + C_RST
            + line
            + " " * padding
            + C_CY
            + "║"
            + C_RST
        )

        if key != "0":
            print(
                C_DIM
                + "╟"
                + "─" * (width - 2)
                + "╢"
                + C_RST
            )

    print(
        C_CY
        + "╰"
        + "═" * (width - 2)
        + "╯"
        + C_RST
    )

    print()


def status_box(target, status="ANALYZING", modules="00"):
    width = min(term_width(), 100)

    title = " 🎯 MSEC OSINT INTELLIGENCE 🎯 "

    print(
        C_MG
        + C_BOLD
        + "╭"
        + "═" * 3
        + title
        + "═" * max(1, width - len(strip_ansi(title)) - 7)
        + "╮"
        + C_RST
    )

    rows = [
        ("🎯 TARGET", str(target), C_CY),
        ("📊 STATUS", str(status), C_YL if status == "ANALYZING" else C_GR),
        ("🔧 MODULES", str(modules), C_WH),
    ]

    for label, value, color in rows:

        line = (
            f"  {label:<10}: "
            f"{color}{C_BOLD}{value}{C_RST}"
        )

        padding = max(1, width - len(strip_ansi(line)) - 2)

        print(
            C_MG
            + "║"
            + C_RST
            + line
            + " " * padding
            + C_MG
            + "║"
            + C_RST
        )

    print(
        C_MG
        + C_BOLD
        + "╰"
        + "═" * (width - 2)
        + "╯"
        + C_RST
    )


def module_start(name, target=None):
    print()

    divider("═")

    print(
        BG_CY
        + C_BK
        + C_BOLD
        + f"  [ MSEC OSINT MODULE ]  {name}  "
        + C_RST
    )

    if target:
        print(
            C_DIM
            + f"  🎯 Target: {C_CY}{target}{C_RST}"
        )

    print()


def step_ok(label, found=True, extra=""):
    dots = "." * max(3, 34 - len(label))

    if found:
        tag = f"{BG_GR}{C_BK} FOUND {C_RST}"
        symbol = f"{C_GR}✓{C_RST}"
    else:
        tag = f"{BG_YL}{C_BK} NOT FOUND {C_RST}"
        symbol = f"{C_YL}~{C_RST}"

    line = (
        f"  [{symbol}] "
        f"{label} "
        f"{C_DIM}{dots}{C_RST} "
        f"{tag}"
    )

    if extra:
        line += f"  {C_DIM}({extra}){C_RST}"

    print(line)


def step_fail(label, reason=""):
    dots = "." * max(3, 34 - len(label))

    suffix = f" - {reason}" if reason else ""

    print(
        f"  [{C_RD}✗{C_RST}] "
        f"{label} "
        f"{C_DIM}{dots}{C_RST} "
        f"{BG_RD}{C_BK} ERROR {C_RST}"
        f"{suffix}"
    )


def step_skip(label, reason=""):
    dots = "." * max(3, 34 - len(label))

    suffix = f" - {reason}" if reason else ""

    print(
        f"  [{C_YL}→{C_RST}] "
        f"{label} "
        f"{C_DIM}{dots}{C_RST} "
        f"{BG_YL}{C_BK} SKIPPED {C_RST}"
        f"{suffix}"
    )


def progress_bar(duration=0.6, width=30):
    steps = 24

    for i in range(steps + 1):

        pct = int((i / steps) * 100)

        filled = int(width * i / steps)

        if pct < 30:
            bar_color = C_RD
        elif pct < 70:
            bar_color = C_YL
        else:
            bar_color = C_GR

        bar = (
            bar_color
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

        time.sleep(max(duration / steps, 0))

    print()


def spinner(message="Processing", duration=1.0):
    frames = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]

    end = time.time() + duration
    index = 0

    while time.time() < end:

        frame = frames[index % len(frames)]

        sys.stdout.write(
            f"\r{C_CY}{frame}{C_RST} "
            f"{C_BOLD}{message}{C_RST}..."
        )

        sys.stdout.flush()

        time.sleep(0.08)

        index += 1

    sys.stdout.write(
        f"\r{C_GR}✓{C_RST} "
        f"{message} complete.   \n"
    )


def summary_box(title, values):
    width = min(term_width(), 100)

    print()

    print(
        C_CY
        + C_BOLD
        + "╭── "
        + "📋 "
        + title
        + " "
        + "─" * max(1, width - len(strip_ansi(title)) - 10)
        + "╮"
        + C_RST
    )

    for key, value in values.items():

        line = f"  {C_BOLD}{key:<18}{C_RST}: {value}"

        padding = max(1, width - len(strip_ansi(line)) - 2)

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
        + C_BOLD
        + "╰"
        + "─" * (width - 2)
        + "╯"
        + C_RST
    )


def report_ready_banner():
    width = min(term_width(), 80)

    print()

    print(
        C_GR
        + C_BOLD
        + "╔"
        + "═" * (width - 2)
        + "╗"
        + C_RST
    )

    line1 = "🎉 " + PROJECT_NAME + " 🎉"
    line2 = "📊 INTELLIGENCE REPORT READY 📊"

    print(
        C_GR
        + "║"
        + C_RST
        + C_BOLD
        + center(line1, width - 2)
        + C_RST
        + C_GR
        + "║"
        + C_RST
    )

    print(
        C_GR
        + "║"
        + C_RST
        + center(line2, width - 2)
        + C_GR
        + "║"
        + C_RST
    )

    print(
        C_GR
        + C_BOLD
        + "╚"
        + "═" * (width - 2)
        + "╝"
        + C_RST
    )

    print()


def footer():
    divider("═")

    print(
        C_DIM
        + center(
            f"{PROJECT_NAME} v{VERSION} • {TAGLINE}",
            term_width()
        )
        + C_RST
    )

    print()


def startup():
    clear()

    print_banner()

    status_header("ONLINE")

    print()

    info("Initializing MSEC OSINT intelligence core...")

    progress_bar(0.5)

    print()

    success("Core initialized")
    success("Module registry loaded")
    success("Reporting engine ready")
    success("Database connection ready")

    print()

    divider()

    warning_box = (
        f"{BG_RD}{C_BK} ⚠️  AUTHORIZED USE ONLY  ⚠️ {C_RST}"
    )

    print(center(warning_box, term_width()))

    print()

    footer()


def error_box(message):
    width = min(term_width(), 80)

    print()

    print(
        C_RD
        + C_BOLD
        + "╔"
        + "═" * (width - 2)
        + "╗"
        + C_RST
    )

    print(
        C_RD
        + "║"
        + C_RST
        + center(f"❌ {message}", width - 2)
        + C_RD
        + "║"
        + C_RST
    )

    print(
        C_RD
        + C_BOLD
        + "╚"
        + "═" * (width - 2)
        + "╝"
        + C_RST
    )

    print()


def input_prompt(prompt, default=None):
    if default:
        prompt_text = f"{C_CY}❯ {prompt} [{default}]: {C_RST}"
    else:
        prompt_text = f"{C_CY}❯ {prompt}: {C_RST}"

    try:
        user_input = input(prompt_text)

        if not user_input and default:
            return default

        return user_input

    except KeyboardInterrupt:
        print("\n")
        warn("Operation cancelled by user")
        return None


def confirm(prompt="Continue?", default="y"):
    valid = {"y": True, "n": False}

    if default.lower() == "y":
        prompt_text = f"{C_YL}❯ {prompt} [Y/n]: {C_RST}"
    else:
        prompt_text = f"{C_YL}❯ {prompt} [y/N]: {C_RST}"

    try:
        user_input = input(prompt_text).lower()

        if not user_input:
            return valid[default.lower()]

        if user_input in valid:
            return valid[user_input]

        return False

    except KeyboardInterrupt:
        print("\n")
        warn("Operation cancelled by user")
        return False


__all__ = [
    "C_CY", "C_GR", "C_YL", "C_RD", "C_MG", "C_BL", "C_WH", "C_BK",
    "BG_CY", "BG_GR", "BG_YL", "BG_RD", "BG_MG", "BG_BL", "BG_WH", "BG_BK",
    "C_DIM", "C_RST", "C_BOLD", "C_NORMAL",

    "VERSION", "CODENAME", "PROJECT_NAME", "TAGLINE",
    "ASCII_LOGO", "ASCII_LOGO_SMALL",

    "MENU_ITEMS",

    "term_width", "clear", "terminal_title",

    "strip_ansi", "center", "timestamp",

    "divider", "info", "success", "warn", "err", "debug",

    "print_banner", "status_header", "print_menu",

    "status_box", "module_start",

    "step_ok", "step_fail", "step_skip",

    "progress_bar", "spinner",

    "summary_box", "report_ready_banner",

    "footer", "startup",

    "error_box",

    "input_prompt", "confirm",
              ]
