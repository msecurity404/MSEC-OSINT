"""
MSEC.URITY - OSINT CORE
UI rendering helpers: banners, boxes, progress, colored status lines.
Pure-stdlib + colorama only (Termux/Kali friendly).
"""
import sys
import time
import shutil

try:
    from colorama import init as _cinit, Fore, Style
    _cinit(autoreset=True)
    C_CY = Fore.CYAN
    C_GR = Fore.GREEN
    C_YL = Fore.YELLOW
    C_RD = Fore.RED
    C_MG = Fore.MAGENTA
    C_DIM = Style.DIM
    C_RST = Style.RESET_ALL
    C_BOLD = Style.BRIGHT
except ImportError:  # graceful fallback with no colors
    C_CY = C_GR = C_YL = C_RD = C_MG = C_DIM = C_RST = C_BOLD = ""


BANNER = r"""
╔══════════════════════════════════════╗
║          MSEC.URITY                  ║
║        O S I N T   C O R E           ║
║                                       ║
║   Intelligence • Analysis • Insight   ║
╚══════════════════════════════════════╝
"""

MENU_ITEMS = [
    ("1", "Username Intelligence"),
    ("2", "Domain Intelligence"),
    ("3", "IP Intelligence"),
    ("4", "Email Intelligence"),
    ("5", "DNS & WHOIS"),
    ("6", "Metadata Analysis"),
    ("7", "Technology Detection"),
    ("8", "Report Generator"),
    ("9", "Scan History"),
    ("0", "Exit"),
]


def term_width(default=48):
    try:
        return max(shutil.get_terminal_size().columns, 40)
    except Exception:
        return default


def print_banner():
    print(C_CY + C_BOLD + BANNER + C_RST)


def print_menu():
    print(C_DIM + "─" * term_width() + C_RST)
    for key, label in MENU_ITEMS:
        print(f"  {C_YL}[{key}]{C_RST} {label}")
    print(C_DIM + "─" * term_width() + C_RST)


def status_box(target, status="ANALYZING", modules="00"):
    lines = [
        f"Target    : {target}",
        f"Status    : {status}",
        f"Modules   : {modules}",
    ]
    title = " MSEC INTELLIGENCE "
    inner_width = max(max(len(l) for l in lines) + 2, len(title))
    top = "╭" + title.center(inner_width, "─") + "╮"
    bot = "╰" + "─" * inner_width + "╯"
    print(C_MG + top + C_RST)
    for l in lines:
        pad = inner_width - 1 - len(l)
        print(C_MG + "│ " + C_RST + l + " " * pad + C_MG + "│" + C_RST)
    print(C_MG + bot + C_RST)


def step_ok(label, found=True, extra=""):
    dots = "." * max(2, 30 - len(label))
    tag = f"{C_GR}FOUND{C_RST}" if found else f"{C_RD}NOT FOUND{C_RST}"
    line = f"[{C_GR}+{C_RST}] {label} {C_DIM}{dots}{C_RST} {tag}"
    if extra:
        line += f"  {C_DIM}({extra}){C_RST}"
    print(line)


def step_fail(label, reason=""):
    dots = "." * max(2, 30 - len(label))
    print(f"[{C_RD}!{C_RST}] {label} {C_DIM}{dots}{C_RST} {C_RD}ERROR{C_RST} {reason}")


def info(msg):
    print(f"[{C_CY}*{C_RST}] {msg}")


def warn(msg):
    print(f"[{C_YL}!{C_RST}] {msg}")


def err(msg):
    print(f"[{C_RD}x{C_RST}] {msg}")


def progress_bar(duration=0.6, width=24):
    steps = 20
    for i in range(steps + 1):
        pct = int(i / steps * 100)
        filled = int(width * i / steps)
        bar = "█" * filled + "░" * (width - filled)
        sys.stdout.write(f"\r{bar} {pct:3d}%")
        sys.stdout.flush()
        time.sleep(duration / steps)
    print()


def report_ready_banner():
    print(C_GR + C_BOLD)
    print("MSEC.URITY")
    print("INTELLIGENCE REPORT READY")
    print(C_RST)


def divider():
    print(C_DIM + "─" * term_width() + C_RST)
