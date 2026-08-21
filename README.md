# MSEC OSINT

<div align="center">

```text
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
```

### OSINT • INTELLIGENCE • ANALYSIS

**Modular Open Source Intelligence Framework** built by the **MSEC.URITY Team**.

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Linux](https://img.shields.io/badge/Linux-Kali%20%7C%20Debian%20%7C%20Ubuntu-FCC624?style=for-the-badge&logo=linux&logoColor=black)](https://www.linux.org/)
[![Termux](https://img.shields.io/badge/Android-Termux-000000?style=for-the-badge&logo=android&logoColor=white)](https://termux.dev/)
[![License](https://img.shields.io/badge/License-Educational-blue?style=for-the-badge)](#-legal--ethical-use)

</div>

---

## 🔥 About

**MSEC OSINT** is a modular command-line framework developed by the **MSEC.URITY Team** for authorized Open Source Intelligence collection, analysis, and reporting.

The project is designed to bring several common intelligence workflows into one clean terminal interface while keeping the architecture modular and easy to extend.

> **Collect • Analyze • Correlate • Report**

MSEC OSINT is intended for cybersecurity education, defensive security research, authorized assessments, digital investigations, and controlled laboratory environments.

---

## ⚡ Core Modules

| # | Module | Purpose |
|---|---|---|
| 01 | **Username Intelligence** | Analyze username/handle presence across supported sources. |
| 02 | **Domain Intelligence** | Collect and summarize publicly available domain information. |
| 03 | **IP Intelligence** | Analyze public IP-related intelligence and context. |
| 04 | **Email Intelligence** | Analyze an email address and available public indicators. |
| 05 | **DNS & WHOIS** | DNS records and WHOIS-oriented intelligence gathering. |
| 06 | **Metadata Analysis** | Inspect metadata from authorized local files such as images and PDFs. |
| 07 | **Technology Detection** | Identify publicly exposed technologies from an authorized URL/domain. |
| 08 | **Report Generator** | Generate structured JSON and HTML intelligence reports. |
| 09 | **Scan History** | Review previously saved module results. |

---

## 🧠 Architecture

```text
MSEC-OSINT/
│
├── main.py                 # Application controller / CLI
├── config.json             # Runtime configuration
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
│
├── core/
│   ├── ui.py               # Terminal UI / MSEC OSINT branding
│   ├── config.py           # Configuration loader
│   ├── logger.py           # Logging subsystem
│   ├── db.py               # Scan history / persistence
│   └── report.py            # JSON / HTML reporting
│
└── modules/
    ├── username_intel.py   # Username intelligence
    ├── domain_intel.py     # Domain intelligence
    ├── ip_intel.py         # IP intelligence
    ├── email_intel.py      # Email intelligence
    ├── dns_whois.py        # DNS / WHOIS
    ├── metadata_intel.py   # File metadata analysis
    └── tech_detect.py      # Technology detection
```

---

## 🖥️ Interface

MSEC OSINT uses a lightweight terminal interface designed for Kali Linux, Debian, Ubuntu, and Termux.

```text
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║                     MSEC OSINT                               ║
║                                                              ║
║              OSINT • INTELLIGENCE • ANALYSIS                 ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝

[1] Username Intelligence
[2] Domain Intelligence
[3] IP Intelligence
[4] Email Intelligence
[5] DNS & WHOIS
[6] Metadata Analysis
[7] Technology Detection
[8] Report Generator
[9] Scan History
[0] Exit
```

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/msecurity404/MSEC-OSINT.git
cd MSEC-OSINT
```

### 2. Install Python

On Debian / Ubuntu / Kali:

```bash
sudo apt update
sudo apt install python3 python3-pip -y
```

On Termux:

```bash
pkg update
pkg install python git -y
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run MSEC OSINT

```bash
python main.py
```

> On systems where `python` is mapped differently, use `python3 main.py`.

---

## ⚙️ Configuration

Runtime settings are stored in:

```text
config.json
```

Keep API keys, tokens, and other secrets out of Git. Use environment variables or a local configuration file that is excluded from version control when required.

---

## 📊 Reporting

MSEC OSINT can combine results collected during the current session into structured reports.

Supported output formats:

```text
JSON  → machine-readable intelligence data
HTML  → human-readable intelligence report
```

Reports are intended to make findings easier to review, archive, and share within an authorized investigation or security workflow.

---

## 🛡️ Legal & Ethical Use

MSEC OSINT is a cybersecurity and OSINT research project. **Use it responsibly.**

You may use the framework only against:

- Systems, domains, accounts, files, or infrastructure you own.
- Targets for which you have explicit authorization.
- Controlled labs, CTFs, educational environments, or approved security assessments.
- Publicly available information collected for legitimate research purposes.

Do **not** use MSEC OSINT for unauthorized surveillance, harassment, credential theft, privacy violations, unauthorized access, or other unlawful activity.

The **MSEC.URITY Team** is not responsible for misuse of this software.

---

## 🔐 Privacy & Data Handling

MSEC OSINT should be operated with appropriate data-minimization practices.

- Do not commit credentials, API keys, private reports, or sensitive datasets.
- Review generated reports before sharing them.
- Treat collected intelligence as potentially sensitive.
- Use test data when developing or demonstrating modules.

---

## 🧩 Development Philosophy

MSEC OSINT follows a modular approach:

```text
Input
  ↓
Validation
  ↓
Intelligence Module
  ↓
Normalization
  ↓
Session Storage
  ↓
Analysis / Summary
  ↓
JSON + HTML Report
```

Each module should remain focused on one intelligence category and return structured results that can be consumed by the reporting layer.

---

## 🛠️ Roadmap

- [x] Modular CLI architecture
- [x] Terminal UI
- [x] Username intelligence module
- [x] Domain intelligence module
- [x] IP intelligence module
- [x] Email intelligence module
- [x] DNS / WHOIS module
- [x] Metadata analysis module
- [x] Technology detection module
- [x] JSON reporting
- [x] HTML reporting
- [x] Scan history
- [ ] Expanded source integrations
- [ ] Improved module registry
- [ ] Advanced session management
- [ ] Extended report templates
- [ ] Automated test suite
- [ ] CI quality checks

---

## 🤝 Contributing

Contributions, ideas, bug reports, and improvements are welcome.

Before submitting changes:

1. Keep modules focused and modular.
2. Avoid hard-coded secrets.
3. Document new dependencies.
4. Keep the CLI compatible with supported environments.
5. Test changes in an isolated environment.
6. Respect the project's authorized-use policy.

---

## 👥 Team

### MSEC.URITY Team

**MSEC OSINT** is developed and maintained as part of the **MSEC.URITY** cybersecurity initiative.

> **وعي • معرفة • حماية**
>
> **Awareness • Knowledge • Protection**

---

## 🌐 Project

Repository:

```text
https://github.com/msecurity404/MSEC-OSINT
```

Organization / Team:

```text
https://github.com/msecurity404
```

---

## ⭐ Support the Project

If you find MSEC OSINT useful for learning, research, or authorized security work, consider giving the repository a ⭐ and sharing constructive feedback.

---

<div align="center">

**MSEC OSINT**

`OSINT • INTELLIGENCE • ANALYSIS`

**Built by MSEC.URITY Team 🔥**

</div>
