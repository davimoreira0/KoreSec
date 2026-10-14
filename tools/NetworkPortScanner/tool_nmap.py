"""Nmap menu and scan commands."""

import os

from colorama import Fore, Style

from tools.command_utils import ensure_tool_installed, run_tool_command


NMAP_COMMANDS = {
    "1": ["-sS"],
    "2": ["-sV", "-O"],
    "3": ["-A"],
    "4": ["-F"],
    "5": ["-sU"],
    "6": ["-Pn"],
    "7": ["--script=vuln"],
    "8": ["-sn"],
    "9": ["-p", "139,445", "--script", "smb-os-discovery,smb-enum-shares"],
    "10": ["-p", "80,443", "--script", "http-enum,http-title"],
    "11": ["-p", "53", "--script", "dns-brute"],
    "12": ["-p", "443", "--script", "ssl-enum-ciphers"],
    "13": ["-p", "21", "--script", "ftp-anon"],
}


def ChooseNmap():
    while True:
        print(
            f"""{Fore.WHITE}
[1] SYN Scan (Stealth)
[2] Service & OS Detection
[3] Aggressive Scan
[4] Quick Port Scan
[5] UDP Scan
[6] Skip Host Discovery
[7] NSE Vulnerability Scan
[8] Ping Sweep
[9] SMB Enumeration
[10] HTTP Enumeration
[11] DNS Subdomain Brute Force
[12] SSL/TLS Cipher Check
[13] FTP Anonymous Login Check
[14] Back to options{Style.RESET_ALL}"""
        )

        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")
        if choice == "14":
            return

        arguments = NMAP_COMMANDS.get(choice)
        if arguments:
            ip_address = input(f"{Fore.RED}{Style.BRIGHT}Enter an IP > {Style.RESET_ALL}")
            print("\n")
            run_nmap_scan(ip_address, arguments)
        else:
            os.system("clear")
            print(f"{Fore.RED}{Style.BRIGHT} Command invalid!{Style.RESET_ALL}")


def InstallNmap():
    return ensure_tool_installed("nmap", "Nmap", "nmap")


def run_nmap_scan(ip_address, arguments):
    if not InstallNmap():
        return False
    return run_tool_command(["sudo", "nmap", *arguments, ip_address], "Nmap")


def SYNScanStealth(ip):
    return run_nmap_scan(ip, ["-sS"])


def ServiceOSDetection(ip):
    return run_nmap_scan(ip, ["-sV", "-O"])


def AggressiveScan(ip):
    return run_nmap_scan(ip, ["-A"])


def QuickPortScan(ip):
    return run_nmap_scan(ip, ["-F"])


def UDPScan(ip):
    return run_nmap_scan(ip, ["-sU"])


def SkipHostDiscovery(ip):
    return run_nmap_scan(ip, ["-Pn"])


def NSEVulnScan(ip):
    return run_nmap_scan(ip, ["--script=vuln"])


def PingSweep(ip):
    return run_nmap_scan(ip, ["-sn"])


def SMBEnumeration(ip):
    return run_nmap_scan(ip, NMAP_COMMANDS["9"])


def HTTPEnumeration(ip):
    return run_nmap_scan(ip, NMAP_COMMANDS["10"])


def DNSSubdomainBruteForce(ip):
    return run_nmap_scan(ip, NMAP_COMMANDS["11"])


def SSLTLSCipherCheck(ip):
    return run_nmap_scan(ip, NMAP_COMMANDS["12"])


def FTPAnonymousLoginCheck(ip):
    return run_nmap_scan(ip, NMAP_COMMANDS["13"])
