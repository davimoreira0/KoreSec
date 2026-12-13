<div align="center">
  <img src="Images/KoreSecLogo.png" alt="KoreSec logo" width="600">
</div>

# KoreSec

<div align="center">

**A modular reconnaissance and security automation toolkit written in Python.**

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

- **Network port scanner**
  - Nmap: SYN, service and OS detection, aggressive, UDP, ping sweep, and NSE script scans
  - RustScan: basic, specific-port, and all-port scans
  - Masscan: basic, specific-port, and full-range scans
- **IP tracker**
  - Geolocation and network lookup through the public ipinfo.io API
- **DNS lookup**
  - Dig: common records, alternate DNS, trace, reverse lookup, and TXT
  - Nslookup: basic lookup, record types, custom DNS, Google DNS, and reverse lookup
  - Host: A/AAAA/MX/NS/TXT/CNAME/SOA records, custom DNS, and reverse lookup
  - DNSRecon: standard and SRV enumeration, zone transfers, reverse lookups, brute force, cache snooping, and subdomain discovery
  - DNSenum: reverse lookup, brute force, zone transfer, WHOIS, and configurable DNS servers
  - Fierce: domain search, range search, top-level domain search, and wildcard detection
  - Amass: passive and active enumeration, IP/source output, brute force, alteration discovery, and intelligence queries
- **Subdomain finder**
  - Subfinder: source, IP, thread, rate-limit, resolver, file, and JSON enumeration options
  - Findomain: default, quiet, rate-limited, monitor, and custom-resolver enumeration
  - Amass and DNSRecon are also available from this menu

### Passwords and authentication

- Password-strength verification with `pwscore`
- Password validation associated with a username

## Features under construction

The menu also presents several planned categories, including vulnerability discovery, network security, web tools, file utilities, monitoring, and awareness.

These categories are part of the project's visual roadmap, but many entries still display **“Feature not implemented yet!”**. Contributions are welcome to turn each module into a real and secure implementation.

## Installation

### Prerequisites

- Linux
- Python 3.10 or newer
- `pip`
- `sudo`, for tools that require elevated privileges
- External utilities, installed as needed:
  - `nmap`
  - `rustscan`
  - `masscan`
  - `dig`
  - `nslookup`
  - `host`
  - `pwscore`
  - `dnsrecon`
  - `dnsenum`
  - `fierce`
  - `amass`
  - `subfinder`
  - `findomain`

KoreSec attempts to install missing binaries when a supported tool is first used. Automatic installation supports package managers based on `apt` or `pacman`.

### Setup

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

### KoreSec interface

![KoreSec main interface](Images/Screenshot_principal_interface.png)

### Example output

![Example Nmap scan log](Images/Screenshot_nmap.png)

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
│   ├── Screenshot_nmap.png
│   └── Screenshot_principal_interface.png
├── tools/
│   ├── command_utils.py
│   ├── DNSLookup/
│   │   ├── tool_amass.py
│   │   ├── tool_dig.py
│   │   ├── tool_dnsrecon.py
│   │   ├── tool_dnssenum.py
│   │   ├── tool_fierce.py
│   │   ├── tool_host.py
│   │   └── tool_nslookup.py
│   ├── IPTtracker/
│   │   └── tool_koreseciptracker.py
│   ├── NetworkPortScanner/
│   │   ├── tool_masscan.py
│   │   ├── tool_nmap.py
│   │   └── tool_rustscan.py
│   ├── OsintInformationCollector/
│   │   ├── tool_assetfinder.py
│   │   ├── tool_dmitry.py
│   │   ├── tool_dnsmap.py
│   │   ├── tool_dnstwist.py
│   │   ├── tool_exiftool.py
│   │   ├── tool_gobuster.py
│   │   ├── tool_maltego.py
│   │   ├── tool_metagoofil.py
│   │   ├── tool_netdiscover.py
│   │   ├── tool_pdfinfo.py
│   │   ├── tool_recon-ng.py
│   │   ├── tool_sherlock.py
│   │   ├── tool_sn0int.py
│   │   ├── tool_spiderfoot.py
│   │   ├── tool_sslscan.py
│   │   ├── tool_tcpdump.py
│   │   ├── tool_theharvester.py
│   │   ├── tool_whatweb.py
│   │   ├── tool_whois.py
│   │   └── tool_wireshark.py
│   ├── PasswordStrength/
│   │   └── tool_pwscore.py
│   └── SubDomainFinder/
│       ├── tool_findomain.py
│       └── tool_subfinder.py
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
