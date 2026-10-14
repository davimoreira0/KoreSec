"""KoreSec command-line interface."""

import os

from colorama import Fore, Style

from tools.NetworkPortScanner.tool_masscan import ChooseMasscan
from tools.NetworkPortScanner.tool_nmap import ChooseNmap
from tools.NetworkPortScanner.tool_rustscan import ChooseRustScan
from tools.PasswordStrength.tool_pwscore import ChoosePwscore
from tools.IPTtracker.tool_koreseciptracker import ChooseKoreSecIPTracker
from tools.DNSLookup.tool_dig import ChooseDig
from tools.DNSLookup.tool_nslookup import ChooseNsLookup
from tools.DNSLookup.tool_host import ChooseHost

BANNER = rf"""{Fore.RED}{Style.BRIGHT}
                ██ ▄█▀ ▒█████   ██▀███  ▓█████   ██████ ▓█████  ▄████▄
                ██▄█▒ ▒██▒  ██▒▓██ ▒ ██▒▓█   ▀ ▒██    ▒ ▓█   ▀ ▒██▀ ▀█
                ▓███▄░ ▒██░  ██▒▓██ ░▄█ ▒▒███   ░ ▓██▄   ▒███   ▒▓█    ▄
                ▓██ █▄ ▒██   ██░▒██▀▀█▄  ▒▓█  ▄   ▒   ██▒▒▓█  ▄ ▒▓▓▄ ▄██▒
                ▒██▒ █▄░ ████▓▒░░██▓ ▒██▒░▒████▒▒██████▒▒░▒████▒▒ ▓███▀ ░
                ▒ ▒▒ ▓▒░ ▒░▒░▒░ ░ ▒▓ ░▒▓░░░ ▒░ ░▒ ▒▓▒ ▒ ░░░ ▒░ ░░ ░▒ ▒  ░
                ░ ░▒ ▒░  ░ ▒ ▒░   ░▒ ░ ▒░ ░ ░  ░░ ░▒  ░ ░ ░ ░  ░  ░  ▒
                ░ ░░ ░ ░ ░ ░ ▒    ░░   ░    ░   ░  ░  ░     ░   ░
                ░  ░       ░ ░     ░        ░  ░      ░     ░  ░░ ░
                ░        {Style.RESET_ALL}"""

INFORMATION = f"""{Fore.WHITE}
                          ----- Github: davimoreira0 -----
                               ---- Version: 2.0 ----{Style.RESET_ALL}"""

OPTIONS_PAGE = f"""{Fore.WHITE}
Categories:

[1] Recognition and OSINT
[2] Vulnerability discovery
[3] Network and security
[4] Passwords and authentication
[5] Web and content
[6] System and files
[7] Monitoring and privacy
[8] Discovery vulnerabilities
[9] Awareness

[00] Exit
{Style.RESET_ALL}"""










def RecongnitionAndOSINT():

    # INTERFACE DO NETWORK PORT SCANNER
    def network_port_scanner_menu():
        scanner_options = {
            "1": ChooseNmap,
            "2": ChooseRustScan,
            "3": ChooseMasscan,
        }
        while True:
            print(
            f"""{Fore.WHITE}
[1] Nmap Options
[2] RustScan Options
[3] Masscan Options
[4] Back to menu{Style.RESET_ALL}"""
                )
            choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")
            if choice in scanner_options:
                scanner_options[choice]()
            elif choice == "4":
                os.system("clear")
                return
            else:
                show_invalid_command()
    #-----------------------------------------

    #INterface do IP Tracker
    def iptracker_menu():
        iptracker_options = {
            "1": ChooseKoreSecIPTracker
        }
        while True:
            print(
            f"""{Fore.WHITE}
[1] KoreSec IP Tracker
[2] Back to menu{Style.RESET_ALL}"""
            )
            choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")
            if choice in iptracker_options:
                iptracker_options[choice]()
            elif choice == "2":
                os.system("clear")
                return
            else:
                show_invalid_command()

    #interface do dns lookup
    def dns_lookup_menu():
        dnslookup_options = {
            "1": ChooseDig,
            "2": ChooseNsLookup,
            "3": ChooseHost
        }
        while True:
            print(
                f"""{Fore.WHITE}
[1] Dig
[2] Nslookup
[3] Host
[4] DNS Recon
[5] DNS Senum
[6] Fierce
[7] Amass
[8] Back to menu""") 
            choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")
            if choice in dnslookup_options:
                dnslookup_options[choice]()
            elif choice == "8":
                os.system("clear")
                return
            else:
                show_invalid_command()
    #------------------------------

                
#INTERFACE PRINCIPAL DE RECONHECIMENTO
    while True:
        catalog_left = [
            "[1] Network Port Scanner",
            "[2] IP Tracker",
            "[3] DNS Lookup Tool",
            "[4] Subdomain Finder",
            "[5] OSINT Information Collector",
            "[6] Phone Number Information Tool",
            "[7] Social Media Username Checker",
            "[8] Website Login Page Detector",
            "[9] Cloud Storage Finder",
            "[10] Email Extractor",
            "[11] Virtual Host Finder",
            "[12] Brute Force Directory Finder",
        ]
        catalog_right = [
            "[13] Domain to IP Converter",
            "[14] Username Enumeration Tool",
            "[15] Social Media Profile Finder",
            "[16] Email Breach Checker",
            "[17] Pastebin Scraper",
            "[18] Reverse Image Search Tool",
            "[19] Website Technology Detector",
            "[20] API Endpoint Finder",
            "[21] Domain Availability Checker",
            "[22] Virtual Host Finder",
            "[23] Automated Recon Tool",
            "[24] Back to menu",
        ]
        column_width = max(map(len, catalog_left)) + 4
        catalog_rows = "\n".join(
            f"{left:<{column_width}}{right}"
            for left, right in zip(catalog_left, catalog_right)
        )
        OPTIONS_PAGE_RECONGNITION = (
            f"{Fore.WHITE}\nCatalog:\n\n{catalog_rows}\n\n{Style.RESET_ALL}"
        )
        print(OPTIONS_PAGE_RECONGNITION)

        RecongnitionAndOSINT_options = {
            "1": network_port_scanner_menu,
            "2": iptracker_menu,
            "3": dns_lookup_menu
        }
        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")

        if choice in RecongnitionAndOSINT_options:
            RecongnitionAndOSINT_options[choice]()
        elif choice == "24":
            os.system("clear")
            return
        else:
            show_invalid_command()

#----------------------------------------------------------------
























# ------------ ISSO É DE OUTRA CATEGORIA ----------------
def password_strength_menu():
    while True:
        print(
            f"""{Fore.WHITE}
[1] Pwscore
[2] Back to menu{Style.RESET_ALL}"""
        )
        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")
        if choice == "1":
            ChoosePwscore()
        elif choice == "2":
            os.system("clear")
            return
        else:
            show_invalid_command()
#--------------------------------------------------------
























def show_invalid_command():
    os.system("clear")
    print(f"{Fore.RED}{Style.BRIGHT} Command invalid!{Style.RESET_ALL}")


def interface():
    while True:
        print(BANNER)
        print(INFORMATION)
        print(OPTIONS_PAGE)
        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")
        interface_options = {
            "1": RecongnitionAndOSINT,
        }
        if choice in interface_options:
            interface_options[choice]()
        elif choice == "00":
            print(f"{Fore.RED}{Style.BRIGHT} bye{Style.RESET_ALL}")
            return
        else:
            show_invalid_command()


if __name__ == "__main__":
    interface()
