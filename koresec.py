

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
from tools.APIEndpointFinder.tool_katana import ChooseKatana
from tools.AutomatedRecon.tool_autorecon import ChooseAutoRecon
from tools.AutomatedRecon.tool_nikto import ChooseNikto
from tools.OsintInformationCollector.tool_spiderfoot import ChooseSpiderFoot
from tools.OsintInformationCollector.tool_theharvester import ChooseTheHarvester
from tools.OsintInformationCollector.tool_whatweb import ChooseWhatweb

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
            "1": ChooseMasscan,
            "2": ChooseNmap,
            "3": ChooseRustScan,
        }
        while True:
            catalog = [
                "[1] Masscan Options",
                "[2] Nmap Options",
                "[3] RustScan Options",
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
            "1": ChooseAmass,
            "2": ChooseDig,
            "3": ChooseDNSRecon,
            "4": ChooseDNSenum,
            "5": ChooseFierce,
            "6": ChooseHost,
            "7": ChooseNsLookup
        }
        while True:
            catalog = [
                "[1] Amass", "[2] Dig", "[3] DNS Recon", "[4] DNS Senum",
                "[5] Fierce", "[6] Host", "[7] Nslookup", "[8] Back to menu",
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
            "1": ChooseAmass,
            "2": ChooseDNSRecon,
            "3": ChooseFindomain,
            "4": ChooseSubfinder
        }
        while True:
            catalog = [
                "[1] Amass", "[2] DNS Recon", "[3] FinDomain",
                "[4] SubFinder", "[5] Back to menu",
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
    #Depois devo finalizar ela, pois vou dar prioridades em outras funções.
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
            "20": ChooseSpiderFoot,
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

    #interface do api endpoint finder
    def api_endpoint_finder_menu():
        apiendpointfinder_options = {
            "1": ChooseKatana
        }
        while True:
            catalog = [
                "[1] Katana", "[2] Back to menu"
            ]
            print(f"{Fore.WHITE}\nCatalog:\n\n" + "\n".join(catalog) + f"\n\n{Style.RESET_ALL}")
            choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")
            if choice in apiendpointfinder_options:
                apiendpointfinder_options[choice]()
            elif choice == "2":
                os.system("clear")
                return
            else:
                show_invalid_command()

    #interface do automated recon
    def automated_recon_menu():
        automatedrecon_options = {
            "1": ChooseAmass,
            "2": ChooseAutoRecon,
            "3": ChooseDNSRecon,
            "4": ChooseKatana,
            "5": ChooseNikto,
            "6": ChooseNmap,
            "7": ..., #esse vai ser mais complexo, então vou deixar de lado por enquanto.
            "8": ChooseSpiderFoot,
            "9": ChooseTheHarvester,
            "10": ChooseWhatweb,
            "11": ...
        }
        while True:
            catalog = [
                "[1] Amass", "[2] AutoRecon", "[3] DNS Recon", "[4] Katana",
                "[5] Nikto", "[6] Nmap", "[7] Recon-ng", "[8] SpiderFoot",
                "[9] TheHarvester", "[10] Whatweb", "[11] WPS Scan", "[12] Back to menu"
            ]
            print(f"{Fore.WHITE}\nCatalog:\n\n" + "\n".join(catalog) + f"\n\n{Style.RESET_ALL}")
            choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")
            if choice in automatedrecon_options:
                automatedrecon_options[choice]()
            elif choice == "12":
                os.system("clear")
                return
            else:
                show_invalid_command()
                
#INTERFACE PRINCIPAL DE RECONHECIMENTO
    while True:
        catalog_left = [
            "[1] API Endpoint Finder",
            "[2] Automated Recon",
            "[3] Brute Force Directory Finder",
            "[4] Cloud Storage Finder",
            "[5] DNS Lookup",
            "[6] Domain Availability Checker",
            "[7] Domain to IP Converter",
            "[8] Email Breach Checker",
            "[9] Email Extractor",
            "[10] IP Tracker",
            "[11] Network Port Scanner",
            "[12] OSINT Information Collector",
        ]
        catalog_right = [
            "[13] Pastebin Scraper",
            "[14] Phone Number Information Tool",
            "[15] Reverse Image Search Tool",
            "[16] Social Media Profile Finder",
            "[17] Social Media Username Checker",
            "[18] Subdomain Finder",
            "[19] Username Enumeration Tool",
            "[20] Virtual Host Finder",
            "[21] Virtual Host Finder",
            "[22] Website Login Page Detector",
            "[23] Website Technology Detector",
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
            "1": api_endpoint_finder_menu,
            "2": automated_recon_menu,
            "5": dns_lookup_menu,
            "10": iptracker_menu,
            "11": network_port_scanner_menu,
            "12": osint_information_collector_menu,
            "18": subdomain_finder_menu,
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
            "[1] CMS Scanner",
            "[2] Directory Brute Forcer",
            "[3] Malware Scanner",
            "[4] SQL Injection Scanner",
            "[5] Subdomain Takeover Checker",
            "[6] Website Defacement Datector",
            "[7] Website Vulnerability Scanner",
            "[8] XSS Scanner",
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
            "[1] ARP Spoofing Tool",
            "[2] Bluetooth Scanner",
            "[3] DDoS Attack Tool",
            "[4] MAC Address Changer",
            "[5] Metasploit Payload Generator",
            "[6] Packet Sniffer",
            "[7] Port Forwarding Tool",
            "[8] Port Knock Sequence Tool",
            "[9] Real-Time Traffic Monitor",
            "[10] Remote Access Tool (RAT)",
            "[11] Reverse Shell",
            "[12] Rogue Access Point Detector",
            "[13] SSL Certificate Information Tool",
            "[14] VPN Creator",
            "[15] Wi-Fi Jammer (Deauthentication)",
            "[16] Wi-Fi Password Cracker",
            "[17] Wi-Fi Signal Analyzer",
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
            "[1] Brute Force Login Tool",
            "[2] Hash Generator and Cracker",
            "[3] Hash Identifier Tool",
            "[4] Password Generator",
            "[5] Password Strength",
            "[6] ZIP Password Cracker",
            "[7] Back to menu",
        ]
        OPTIONS_PAGE_PASSWORDS = (
            f"{Fore.WHITE}\nCatalog:\n\n" +
            "\n".join(catalog) +
            f"\n\n{Style.RESET_ALL}"
        )
        print(OPTIONS_PAGE_PASSWORDS)

        password_options = {
            "5": password_strength_menu,
        }
        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")
        if choice in password_options:
            password_options[choice]()
        elif choice == "7":
            os.system("clear")
            return
        elif choice in {"1", "2", "3", "4", "6"}:
            show_unavailable_feature()
        else:
            show_invalid_command()
#----------------------------------------------------------------------------

def WebAndContent():
    while True:
        catalog = [
            "[1] Email Spoofer",
            "[2] Phishing Page",
            "[3] QR Code Generator and Reader",
            "[4] Steganography Tool",
            "[5] URL Shortener",
            "[6] Web Scraper",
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
            "[1] Basic Data Recovery Tool",
            "[2] Data Exfiltration Tool",
            "[3] File Encryption and Decryption",
            "[4] File Integrity Checker",
            "[5] File Metadata Cleaner",
            "[6] File Splitter and Merger",
            "[7] File Transfer Tool",
            "[8] Hidden File Finder",
            "[9] Image to Text (OCR Tool)",
            "[10] Metadata Extractor",
            "[11] PDF Information Tool",
            "[12] Process Monitor",
            "[13] Ransomware Simulator",
            "[14] Stealth File Hider",
            "[15] System Cleaner Tool",
            "[16] System Information Tool",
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
            "[1] Audio Recorder Tool",
            "[2] Browser History Viewer",
            "[3] CCTV Camera Finder",
            "[4] Cookie Extractor",
            "[5] Dark Web Link Finder",
            "[6] IMEI Tracker",
            "[7] Keylogger",
            "[8] Keylogger Detector",
            "[9] Live Camera Stream Viewer",
            "[10] Location Tracker",
            "[11] Log Analyzer Tool",
            "[12] Screen Recorder Tool",
            "[13] Screenshot Capture Tool",
            "[14] Telegram Notification Bot",
            "[15] Tor Setup Tool",
            "[16] Webcam Access Tool",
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
