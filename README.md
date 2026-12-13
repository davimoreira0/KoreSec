<div align="center">
  <img src="Images/KoreSecLogo.png" alt="KoreSec logo" width="600">
</div>

# KoreSec

<div align="center">

**A modular reconnaissance and security automation toolkit written in Python.**

![Version](https://img.shields.io/badge/version-3.0%20alpha-orange)
![Status](https://img.shields.io/badge/status-under%20development-yellow)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Platform](https://img.shields.io/badge/platform-Linux-lightgrey)

</div>

> [!WARNING]
> **KoreSec is under active development.** The interface is available, but several categories and features shown in the catalog are not implemented yet. Only use available features and make sure you have explicit authorization before analyzing a network or target.

KoreSec provides an interactive terminal interface for well-known command-line security and reconnaissance tools. Its goal is to make common authorized assessment tasks faster while retaining direct control over the commands executed.

## Available features

### Reconnaissance and OSINT

#### Network scanning and IP tracking

- **Nmap** — host and port discovery, service and OS detection, UDP and script scans, and saving or resuming scan output.
- **RustScan** — basic, selected-port, all-port, and service/OS detection scans.
- **Masscan** — basic, selected-port, and all-port scans.
- **KoreSec IP Tracker** — retrieves IP geolocation and network information through the ipinfo.io API.

#### DNS and domain reconnaissance

- **Amass** — passive and active domain enumeration, IP/source display, brute force, name alterations, and intelligence lookups.
- **Dig** — DNS record queries, custom DNS servers, reverse lookups, TXT queries, authoritative-server queries, and DNS trace.
- **DNSRecon** — DNS record and SRV enumeration, reverse lookups, zone-transfer checks, brute force, DNSSEC walking, and cache snooping.
- **DNSenum** — domain enumeration with reverse lookups, Google DNS, WHOIS, private-IP output, threading, brute force, and saved results.
- **Fierce** — domain and IP-range discovery with DNS, HTTP connection, TCP, subdomain, and brute-force options.
- **Host** — A, AAAA, MX, NS, TXT, CNAME, and SOA lookups, custom DNS servers, and reverse DNS.
- **Nslookup** — common DNS record queries, custom or Google DNS, and reverse lookups.
- **Findomain** — subdomain enumeration, resolution, IP and HTTP-status checks, threading, and input/output files.
- **Subfinder** — subdomain enumeration with source, resolver, rate, thread, IP, and file options.

#### Web reconnaissance and automated scanning

- **AutoRecon** — automates reconnaissance against a target, with port, directory, subdomain, and virtual-host scan options.
- **Katana** — crawls websites to discover URLs and endpoints, including JavaScript and form extraction, with scope, depth, rate, and output controls.
- **Nikto** — scans web servers for common issues, misconfigurations, and information disclosure, with configurable scan options.
- **SpiderFoot** — runs OSINT scans using selectable scan types, modules, and event types, with CSV or JSON output.
- **theHarvester** — gathers publicly available domain-related information from selected sources, with DNS, source, limit, and output options.
- **WhatWeb** — identifies web technologies and server details, with configurable aggression, plugins, redirects, and output.
- **WPScan** — assesses WordPress sites, including enumeration of plugins, themes, users, and media, with configurable scan and reporting options.

### Passwords and authentication

- **pwscore** — checks password strength, optionally considering an associated username.

## Features under construction

The interface also includes planned categories and options for vulnerability discovery, network security, additional web tools, file utilities, monitoring, and awareness.

Only the tools listed above have implemented scripts; other entries in the catalog may still display **“Feature not implemented yet!”**. Contributions are welcome to implement them securely.

## Installation

### Prerequisites

- Linux
- Python 3.10 or newer
- `sudo`, for installing missing tools and running commands that require elevated privileges

### Setup

External command-line tools do not need to be installed in advance. When a tool is first used, KoreSec checks for its executable and attempts to install it using `apt` or `pacman` if it is missing. Automatic installation requires one of these package managers.

```bash
git clone https://github.com/davimoreira0/KoreSec.git
cd KoreSec

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
```

## Usage

Run the application:

```bash
python3 koresec.py
```

From the interface:

1. Choose a category.
2. Select a tool.
3. Enter the target or requested information.
4. Review the command and wait for terminal output.

```text
[1] Recognition and OSINT
[2] Vulnerability discovery
[3] Network and security
[4] Passwords and authentication
[5] Web and content
[6] System and files
[7] Monitoring and privacy
[8] Awareness

[00] Exit
```

## Screenshots

### Main interface

![KoreSec main interface](Images/Screenshot_principal_interface.png)

### Recognition and OSINT

The screenshot shows the Recognition and OSINT interface, including the Automated Recon catalog and Amass options.

![Recognition and OSINT interface, Automated Recon catalog, and Amass options](Images/Screenshot_recongnition_osint.png)

### Nmap catalog and execution output

![Nmap catalog and real execution output](Images/Screenshot_nmap.png)

## Project structure

```text
.
├── koresec.py
├── requirements.txt
├── README.md
├── LICENSE
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── SECURITY.md
├── Images/
│   ├── KoreSecLogo.png
│   ├── Screenshot_principal_interface.png
│   ├── Screenshot_recongnition_osint.png
│   └── Screenshot_nmap.png
├── tools/
│   ├── command_utils.py
│   ├── tool_amass.py
│   ├── tool_assetfinder.py
│   ├── tool_autorecon.py
│   ├── tool_dig.py
│   ├── tool_dmitry.py
│   ├── tool_dnsmap.py
│   ├── tool_dnsrecon.py
│   ├── tool_dnssenum.py
│   ├── tool_dnstwist.py
│   ├── tool_exiftool.py
│   ├── tool_fierce.py
│   ├── tool_findomain.py
│   ├── tool_gobuster.py
│   ├── tool_host.py
│   ├── tool_katana.py
│   ├── tool_koreseciptracker.py
│   ├── tool_maltego.py
│   ├── tool_masscan.py
│   ├── tool_metagoofil.py
│   ├── tool_netdiscover.py
│   ├── tool_nikto.py
│   ├── tool_nmap.py
│   ├── tool_nslookup.py
│   ├── tool_pdfinfo.py
│   ├── tool_pwscore.py
│   ├── tool_recon-ng.py
│   ├── tool_rustscan.py
│   ├── tool_sherlock.py
│   ├── tool_sn0int.py
│   ├── tool_spiderfoot.py
│   ├── tool_sslscan.py
│   ├── tool_subfinder.py
│   ├── tool_tcpdump.py
│   ├── tool_theharvester.py
│   ├── tool_whatweb.py
│   ├── tool_whois.py
│   ├── tool_wireshark.py
│   └── tool_wpscan.py
```

## Dependencies

- [Colorama](https://github.com/tartley/colorama) — terminal colors and styles
- [Requests](https://requests.readthedocs.io/) — HTTP queries
- [python-nmap](https://xael.org/pages/python-nmap-en.html) — Python integration with Nmap

External tools are detected at runtime and installed automatically when a compatible package manager is found.

## Responsible use

This project is intended for educational purposes, authorized assessments, and defensive administration. Scans, enumeration, and security tests must only be performed against systems you own or are explicitly permitted to evaluate.

Do not use KoreSec to disrupt services, access private data, or exploit environments without authorization. You are responsible for how you use its features and for the consequences of your actions.

## Contributing

Contributions are welcome. See the [Contributing guide](CONTRIBUTING.md) for the workflow and pull request expectations.

Priority ideas:

- Implement modules currently marked as unavailable
- Improve input validation
- Add automated tests
- Improve support for additional Linux distributions
- Enhance the interface and user experience
- Separate defensive options from potentially abusive features

## License

Distributed under the MIT License. See [LICENSE](LICENSE) for details.

Please read the [Code of Conduct](CODE_OF_CONDUCT.md) before participating, and follow the [Security Policy](SECURITY.md) when reporting vulnerabilities.

---

<div align="center">

Developed by [Davi Moreira](https://github.com/davimoreira0)

</div>
