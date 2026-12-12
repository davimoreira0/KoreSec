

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
from tools.DNSLookup.tool_dnsrecon import ChooseDNSRecon
from tools.DNSLookup.tool_dnssenum import ChooseDNSenum
from tools.DNSLookup.tool_fierce import ChooseFierce
from tools.DNSLookup.tool_amass import ChooseAmass
from tools.SubDomainFinder.tool_subfinder import ChooseSubfinder
from tools.SubDomainFinder.tool_findomain import ChooseFindomain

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
[8] Awareness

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
            catalog = [
                "[1] Nmap Options",
                "[2] RustScan Options",
                "[3] Masscan Options",
                "[4] Back to menu",
            ]
            print(f"{Fore.WHITE}\nCatalog:\n\n" + "\n".join(catalog) + f"\n\n{Style.RESET_ALL}")
            choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")
            if choice in scanner_options:
                scanner_options[choice]()
            elif choice == "4":
                os.system("clear")
                return
            else:
                show_invalid_command()

    #INterface do IP Tracker
    def iptracker_menu():
        iptracker_options = {
            "1": ChooseKoreSecIPTracker
        }
        while True:
            catalog = ["[1] KoreSec IP Tracker", "[2] Back to menu"]
            print(f"{Fore.WHITE}\nCatalog:\n\n" + "\n".join(catalog) + f"\n\n{Style.RESET_ALL}")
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
            "3": ChooseHost,
            "4": ChooseDNSRecon,
            "5": ChooseDNSenum,
            "6": ChooseFierce,
            "7": ChooseAmass
        }
        while True:
            catalog = [
                "[1] Dig", "[2] Nslookup", "[3] Host", "[4] DNS Recon",
                "[5] DNS Senum", "[6] Fierce", "[7] Amass", "[8] Back to menu",
            ]
            print(f"{Fore.WHITE}\nCatalog:\n\n" + "\n".join(catalog) + f"\n\n{Style.RESET_ALL}")
            choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")
            if choice in dnslookup_options:
                dnslookup_options[choice]()
            elif choice == "8":
                os.system("clear")
                return
            else:
                show_invalid_command()

    #interface do subdomainfinder
    def subdomain_finder_menu():
        subdomainfinder_options = {
            "1": ChooseSubfinder,
            "2": ChooseFindomain,
            "3": ChooseAmass,
            "4": ChooseDNSRecon
        }
        while True:
            catalog = [
                "[1] SubFinder", "[2] FinDomain", "[3] Amass",
                "[4] DNS Recon", "[5] Back to menu",
            ]
            print(f"{Fore.WHITE}\nCatalog:\n\n" + "\n".join(catalog) + f"\n\n{Style.RESET_ALL}")
            choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")
            if choice in subdomainfinder_options:
                subdomainfinder_options[choice]()
            elif choice == "5":
                os.system("clear")
                return
            else:
                show_invalid_command()
        
    #interface do osint information collector
    def osint_information_collector_menu():
        osintinformationcollector_options = {
            "1": ChooseAmass,
            "2": ...,
            "3": ...,
            "4": ...,
            "5": ChooseDNSRecon,
            "6": ChooseDNSenum,
            "7": ...,
            "8": ...,
            "9": ChooseFierce,
            "10": ChooseFindomain,
            "11": ...,
            "12": ...,
            "13": ...,
            "14": ...,
            "15": ChooseNmap,
            "16": ...,
            "17": ...,
            "18": ...,
            "19": ...,
            "20": ...,
            "21": ...,
            "22": ChooseSubfinder,
            "23": ...,
            "24": ...,
            "25": ...,
            "26": ...,
            "27": ...
        }
        while True:
            catalog_left = [
                "[1] Amass",
                "[2] Assetfinder",
                "[3] DMitry",
                "[4] DNS Map",
                "[5] DNS Recon",
                "[6] DNS Senum",
                "[7] DNS Twist",
                "[8] ExifTool",
                "[9] Fierce",
                "[10] Findomain",
                "[11] Gobuster",
                "[12] Maltego",
                "[13] Metagoofil",
                "[14] Netdiscover",
            ]
            catalog_right = [
                "[15] Nmap",
                "[16] PDF info",
                "[17] Recon-ng",
                "[18] Sherlock",
                "[19] Sn0int",
                "[20] SpiderFoot",
                "[21] SSL Scan",
                "[22] Subfinder",
                "[23] TCP Dump",
                "[24] TheHarvester",
                "[25] Whatweb",
                "[26] Whois",
                "[27] Wireshark",
                "[28] Back to menu",
            ]
            column_width = max(map(len, catalog_left)) + 4
            catalog_rows = "\n".join(
                f"{left:<{column_width}}{right}"
                for left, right in zip(catalog_left, catalog_right)
            )
            OPTIONS_PAGE_OSINT = (
                f"{Fore.WHITE}\nCatalog:\n\n{catalog_rows}\n\n{Style.RESET_ALL}"
            )
            print(OPTIONS_PAGE_OSINT)
            choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")
            if choice in osintinformationcollector_options:
                osintinformationcollector_options[choice]()
            elif choice == "28":
                os.system("clear")
                return
            else:
                show_invalid_command()
    

                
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
            "3": dns_lookup_menu,
            "4": subdomain_finder_menu,
            "5": osint_information_collector_menu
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


def VulnerabilityDiscovery():
#INTERFACE PRICIPAL DE DESCOBERTAS DE VULNERABILIDADES.
    while True:
        catalog_left = [
            "[1] Website Vulnerability Scanner",
            "[2] Directory Brute Forcer",
            "[3] CMS Scanner",
            "[4] SQL Injection Scanner",
            "[5] XSS Scanner",
            "[6] Website Defacement Datector",
            "[7] Malware Scanner",
            "[8] Subdomain Takeover Checker",
            "[9] Back to menu",
        ]
    
        catalog_rows = "\n".join(catalog_left)
        OPTIONS_PAGE_VULNERABILITYDISCOVERY = (
            f"{Fore.WHITE}\nCatalog:\n\n{catalog_rows}\n\n{Style.RESET_ALL}"
        )
        print(OPTIONS_PAGE_VULNERABILITYDISCOVERY)

        VulnerabilityDiscovery_options = {
        }
        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")

        if choice in VulnerabilityDiscovery_options:
            VulnerabilityDiscovery_options[choice]()
        elif choice == "9":
            os.system("clear")
            return
        else:
            show_invalid_command()


#----------------------------------------------------------------


def NetworkAndSecurity():
    while True:
        catalog = [
            "[1] Wi-Fi Jammer (Deauthentication)",
            "[2] MAC Address Changer",
            "[3] DDoS Attack Tool",
            "[4] Reverse Shell",
            "[5] Remote Access Tool (RAT)",
            "[6] Bluetooth Scanner",
            "[7] ARP Spoofing Tool",
            "[8] Packet Sniffer",
            "[9] Metasploit Payload Generator",
            "[10] Port Forwarding Tool",
            "[11] VPN Creator",
            "[12] Wi-Fi Password Cracker",
            "[13] Port Knock Sequence Tool",
            "[14] Wi-Fi Signal Analyzer",
            "[15] Real-Time Traffic Monitor",
            "[16] Rogue Access Point Detector",
            "[17] SSL Certificate Information Tool",
            "[18] Back to menu",
        ]
        OPTIONS_PAGE_NETWORK = (
            f"{Fore.WHITE}\nCatalog:\n\n" +
            "\n".join(catalog) +
            f"\n\n{Style.RESET_ALL}"
        )
        print(OPTIONS_PAGE_NETWORK)

        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")
        if choice == "18":
            os.system("clear")
            return
        elif choice in {str(number) for number in range(1, 18)}:
            show_unavailable_feature()
        else:
            show_invalid_command()

#----------------------------------------------------------------------
#PASSWORDS AND AUTHENTICATION
def password_strength_menu():
    while True:
        catalog = ["[1] Pwscore", "[2] Back to menu"]
        print(f"{Fore.WHITE}\nCatalog:\n\n" + "\n".join(catalog) + f"\n\n{Style.RESET_ALL}")
        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")
        if choice == "1":
            ChoosePwscore()
        elif choice == "2":
            os.system("clear")
            return
        else:
            show_invalid_command()

#INTERFACE PRINCIPAL
def PasswordsAndAuthentication():
    while True:
        catalog = [
            "[1] Password Strength",
            "[2] Brute Force Login Tool",
            "[3] Hash Generator and Cracker",
            "[4] Password Generator",
            "[5] ZIP Password Cracker",
            "[6] Hash Identifier Tool",
            "[7] Back to menu",
        ]
        OPTIONS_PAGE_PASSWORDS = (
            f"{Fore.WHITE}\nCatalog:\n\n" +
            "\n".join(catalog) +
            f"\n\n{Style.RESET_ALL}"
        )
        print(OPTIONS_PAGE_PASSWORDS)

        password_options = {
            "1": password_strength_menu,
        }
        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")
        if choice in password_options:
            password_options[choice]()
        elif choice == "7":
            os.system("clear")
            return
        elif choice in {"2", "3", "4", "5", "6"}:
            show_unavailable_feature()
        else:
            show_invalid_command()
#----------------------------------------------------------------------------

def WebAndContent():
    while True:
        catalog = [
            "[1] QR Code Generator and Reader",
            "[2] URL Shortener",
            "[3] Phishing Page",
            "[4] Steganography Tool",
            "[5] Web Scraper",
            "[6] Email Spoofer",
            "[7] Website Cloner",
            "[8] Back to menu",
        ]
        OPTIONS_PAGE_WEB = (
            f"{Fore.WHITE}\nCatalog:\n\n" +
            "\n".join(catalog) +
            f"\n\n{Style.RESET_ALL}"
        )
        print(OPTIONS_PAGE_WEB)

        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")
        if choice == "8":
            os.system("clear")
            return
        elif choice in {str(number) for number in range(1, 8)}:
            show_unavailable_feature()
        else:
            show_invalid_command()

#-----------------------------------------------------------------------------
def SystemAndFiles():
    while True:
        catalog = [
            "[1] File Encryption and Decryption",
            "[2] File Transfer Tool",
            "[3] System Information Tool",
            "[4] Process Monitor",
            "[5] Stealth File Hider",
            "[6] Metadata Extractor",
            "[7] PDF Information Tool",
            "[8] Image to Text (OCR Tool)",
            "[9] System Cleaner Tool",
            "[10] Data Exfiltration Tool",
            "[11] File Integrity Checker",
            "[12] Ransomware Simulator",
            "[13] Hidden File Finder",
            "[14] Basic Data Recovery Tool",
            "[15] File Splitter and Merger",
            "[16] File Metadata Cleaner",
            "[17] Back to menu",
        ]
        OPTIONS_PAGE_SYSTEM = (
            f"{Fore.WHITE}\nCatalog:\n\n" +
            "\n".join(catalog) +
            f"\n\n{Style.RESET_ALL}"
        )
        print(OPTIONS_PAGE_SYSTEM)

        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")
        if choice == "17":
            os.system("clear")
            return
        elif choice in {str(number) for number in range(1, 17)}:
            show_unavailable_feature()
        else:
            show_invalid_command()
#---------------------------------------------------------------------------------

def MonitoringAndPrivacy():
    while True:
        catalog = [
            "[1] Keylogger",
            "[2] Screenshot Capture Tool",
            "[3] Webcam Access Tool",
            "[4] Telegram Notification Bot",
            "[5] IMEI Tracker",
            "[6] CCTV Camera Finder",
            "[7] Location Tracker",
            "[8] Dark Web Link Finder",
            "[9] Tor Setup Tool",
            "[10] Keylogger Detector",
            "[11] Live Camera Stream Viewer",
            "[12] Screen Recorder Tool",
            "[13] Audio Recorder Tool",
            "[14] Browser History Viewer",
            "[15] Cookie Extractor",
            "[16] Log Analyzer Tool",
            "[17] Back to menu",
        ]
        OPTIONS_PAGE_MONITORING = (
            f"{Fore.WHITE}\nCatalog:\n\n" +
            "\n".join(catalog) +
            f"\n\n{Style.RESET_ALL}"
        )
        print(OPTIONS_PAGE_MONITORING)

        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")
        if choice == "17":
            os.system("clear")
            return
        elif choice in {str(number) for number in range(1, 17)}:
            show_unavailable_feature()
        else:
            show_invalid_command()

#-----------------------------------------------------------------------------------------------
def Awareness():
    while True:
        catalog = [
            "[1] Social Engineering Awareness Tool",
            "[2] Back to menu",
        ]
        print(f"{Fore.WHITE}\nCatalog:\n\n" + "\n".join(catalog) + f"\n\n{Style.RESET_ALL}")
        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")
        if choice == "1":
            show_unavailable_feature()
        elif choice == "2":
            os.system("clear")
            return
        else:
            show_invalid_command()
#------------------------------------------------------------------------------

def show_invalid_command():
    os.system("clear")
    print(f"{Fore.RED}{Style.BRIGHT} Command invalid!{Style.RESET_ALL}")


def show_unavailable_feature():
    os.system("clear")
    print(f"{Fore.RED}{Style.BRIGHT} Feature not implemented yet!{Style.RESET_ALL}")


def interface():
    while True:
        print(BANNER)
        print(INFORMATION)
        print(OPTIONS_PAGE)
        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")
        interface_options = {
            "1": RecongnitionAndOSINT,
            "2": VulnerabilityDiscovery,
            "3": NetworkAndSecurity,
            "4": PasswordsAndAuthentication,
            "5": WebAndContent,
            "6": SystemAndFiles,
            "7": MonitoringAndPrivacy,
            "8": Awareness,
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
