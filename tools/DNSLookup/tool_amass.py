"""Amass menu and commands."""

import os

from colorama import Fore, Style

from tools.command_utils import ensure_tool_installed, run_tool_command


# Options for "amass enum -d <domain>" plus fixed arguments.
AMASS_COMMANDS = {
    "1": [],
    "2": ["-passive"],
    "3": ["-active"],
    "4": ["-ip"],
    "5": ["-src"],
    "6": ["-brute"],
    "7": ["-alts"],
    "8": ["-passive", "-ip", "-src"],
}


def ChooseAmass():
    while True:
        print(
            f"""{Fore.WHITE}
[1] Default enumeration
[2] Passive enumeration (no DNS resolution)
[3] Active enumeration (zone transfers, certificate grabs)
[4] Enumeration showing the IP addresses
[5] Enumeration showing the data sources
[6] Enumeration with subdomain brute forcing
[7] Enumeration with altered names (alterations)
[8] Passive enumeration showing IPs and sources
[9] Brute force subdomains with a wordlist
[10] Save the output to a file
[11] Intel: find root domains by Whois
[12] Intel: find domains by IP range
[13] Intel: find domains by organization name
[14] Back to options{Style.RESET_ALL}"""
        )

        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")

        if choice == "14":
            return
        elif choice == "9":
            domain = input(f"{Fore.RED}{Style.BRIGHT}Enter an domain > {Style.RESET_ALL}")
            wordlist = input(f"{Fore.RED}{Style.BRIGHT}Enter the wordlist path > {Style.RESET_ALL}")
            print("\n")
            BruteForceWordlist(domain, wordlist)
        elif choice == "10":
            domain = input(f"{Fore.RED}{Style.BRIGHT}Enter an domain > {Style.RESET_ALL}")
            output_file = input(f"{Fore.RED}{Style.BRIGHT}Enter the output file (e.g. out.txt) > {Style.RESET_ALL}")
            print("\n")
            SaveOutput(domain, output_file)
        elif choice == "11":
            domain = input(f"{Fore.RED}{Style.BRIGHT}Enter an domain > {Style.RESET_ALL}")
            print("\n")
            IntelWhois(domain)
        elif choice == "12":
            ip_range = input(
                f"{Fore.RED}{Style.BRIGHT}Enter an IP range (e.g. 192.168.0.0/24) > {Style.RESET_ALL}"
            )
            print("\n")
            IntelRange(ip_range)
        elif choice == "13":
            organization = input(f"{Fore.RED}{Style.BRIGHT}Enter the organization name > {Style.RESET_ALL}")
            print("\n")
            IntelOrganization(organization)
        elif choice in AMASS_COMMANDS:
            domain = input(f"{Fore.RED}{Style.BRIGHT}Enter an domain > {Style.RESET_ALL}")
            print("\n")
            run_amass(domain, AMASS_COMMANDS[choice])
        else:
            os.system("clear")
            print(f"{Fore.RED}{Style.BRIGHT} Command invalid!{Style.RESET_ALL}")


def InstallAmass():
    return ensure_tool_installed("amass", "Amass", "amass")


def run_amass(domain, arguments):
    if not InstallAmass():
        return False
    return run_tool_command(["amass", "enum", "-d", domain, *arguments], "Amass")


def run_amass_intel(arguments):
    if not InstallAmass():
        return False
    return run_tool_command(["amass", "intel", *arguments], "Amass")


def DefaultEnumeration(domainuser):
    return run_amass(domainuser, AMASS_COMMANDS["1"])


def PassiveEnumeration(domainuser):
    return run_amass(domainuser, AMASS_COMMANDS["2"])


def ActiveEnumeration(domainuser):
    return run_amass(domainuser, AMASS_COMMANDS["3"])


def EnumerationShowIPs(domainuser):
    return run_amass(domainuser, AMASS_COMMANDS["4"])


def EnumerationShowSources(domainuser):
    return run_amass(domainuser, AMASS_COMMANDS["5"])


def EnumerationBruteForce(domainuser):
    return run_amass(domainuser, AMASS_COMMANDS["6"])


def EnumerationAlterations(domainuser):
    return run_amass(domainuser, AMASS_COMMANDS["7"])


def PassiveIPsAndSources(domainuser):
    return run_amass(domainuser, AMASS_COMMANDS["8"])


def BruteForceWordlist(domainuser, wordlist):
    return run_amass(domainuser, ["-brute", "-w", wordlist])


def SaveOutput(domainuser, output_file):
    return run_amass(domainuser, ["-o", output_file])


def IntelWhois(domainuser):
    return run_amass_intel(["-whois", "-d", domainuser])


def IntelRange(ip_range):
    return run_amass_intel(["-cidr", ip_range])


def IntelOrganization(organization):
    return run_amass_intel(["-org", organization])