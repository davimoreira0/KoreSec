"""Fierce menu and commands."""

import os

from colorama import Fore, Style

from tools.command_utils import ensure_tool_installed, run_tool_command


# Options that only need a domain (--domain <domain>) plus fixed arguments.
FIERCE_COMMANDS = {
    "1": [],
    "2": ["--dns-servers", "8.8.8.8"],
    "3": ["--connect"],
    "4": ["--wide"],
    "5": ["--traverse", "10"],
    "6": ["--tcp"],
    "7": ["--delay", "2"],
}


def ChooseFierce():
    while True:
        print(
            f"""{Fore.WHITE}
[1] Default scan
[2] Scan using Google DNS
[3] Scan and try HTTP connections to the discovered hosts
[4] Wide scan (entire class C of discovered records)
[5] Scan 10 IPs around each discovered record
[6] Scan using TCP instead of UDP
[7] Scan with a 2 second delay between lookups
[8] Brute force subdomains with a wordlist
[9] Scan an internal IP range
[10] Scan using specific subdomains
[11] Back to options{Style.RESET_ALL}"""
        )

        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")

        if choice == "11":
            return
        elif choice == "8":
            domain = input(f"{Fore.RED}{Style.BRIGHT}Enter an domain > {Style.RESET_ALL}")
            wordlist = input(f"{Fore.RED}{Style.BRIGHT}Enter the wordlist path > {Style.RESET_ALL}")
            print("\n")
            BruteForce(domain, wordlist)
        elif choice == "9":
            ip_range = input(
                f"{Fore.RED}{Style.BRIGHT}Enter an IP range (e.g. 192.168.0.0/24) > {Style.RESET_ALL}"
            )
            print("\n")
            ScanInternalRange(ip_range)
        elif choice == "10":
            domain = input(f"{Fore.RED}{Style.BRIGHT}Enter an domain > {Style.RESET_ALL}")
            subdomains = input(
                f"{Fore.RED}{Style.BRIGHT}Enter the subdomains separated by space (e.g. www mail ftp) > {Style.RESET_ALL}"
            )
            print("\n")
            ScanSubdomains(domain, subdomains.split())
        elif choice in FIERCE_COMMANDS:
            domain = input(f"{Fore.RED}{Style.BRIGHT}Enter an domain > {Style.RESET_ALL}")
            print("\n")
            run_fierce(domain, FIERCE_COMMANDS[choice])
        else:
            os.system("clear")
            print(f"{Fore.RED}{Style.BRIGHT} Command invalid!{Style.RESET_ALL}")


def InstallFierce():
    return ensure_tool_installed("fierce", "Fierce", "fierce")


def run_fierce(domain, arguments):
    if not InstallFierce():
        return False
    return run_tool_command(["fierce", "--domain", domain, *arguments], "Fierce")


def DefaultScan(domainuser):
    return run_fierce(domainuser, FIERCE_COMMANDS["1"])


def QueryGoogleDNS(domainuser):
    return run_fierce(domainuser, FIERCE_COMMANDS["2"])


def ScanWithConnect(domainuser):
    return run_fierce(domainuser, FIERCE_COMMANDS["3"])


def WideScan(domainuser):
    return run_fierce(domainuser, FIERCE_COMMANDS["4"])


def ScanTraverse(domainuser):
    return run_fierce(domainuser, FIERCE_COMMANDS["5"])


def ScanTCP(domainuser):
    return run_fierce(domainuser, FIERCE_COMMANDS["6"])


def ScanWithDelay(domainuser):
    return run_fierce(domainuser, FIERCE_COMMANDS["7"])


def BruteForce(domainuser, wordlist):
    return run_fierce(domainuser, ["--subdomain-file", wordlist])


def ScanSubdomains(domainuser, subdomains):
    return run_fierce(domainuser, ["--subdomains", *subdomains])


def ScanInternalRange(ip_range):
    if not InstallFierce():
        return False
    return run_tool_command(["fierce", "--range", ip_range], "Fierce")