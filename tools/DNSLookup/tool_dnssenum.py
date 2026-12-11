"""DNSenum menu and commands."""

import os

from colorama import Fore, Style

from tools.command_utils import ensure_tool_installed, run_tool_command


# Options that only need a domain plus fixed arguments.
DNSENUM_COMMANDS = {
    "1": [],
    "2": ["--enum"],
    "3": ["--noreverse"],
    "4": ["--dnsserver", "8.8.8.8"],
    "5": ["--nocolor"],
    "6": ["-w"],
    "7": ["--private"],
    "8": ["--threads", "10"],
}


def ChooseDNSenum():
    while True:
        print(
            f"""{Fore.WHITE}
[1] Default enumeration
[2] Enumeration shortcut (threads + Google scraping + whois)
[3] Enumeration without reverse lookups
[4] Enumeration using Google DNS
[5] Enumeration without colored output
[6] Enumeration with Whois queries on the netranges
[7] Enumeration saving private IPs to a file
[8] Enumeration using 10 threads
[9] Brute force subdomains with a wordlist
[10] Save the output to an XML file
[11] Back to options{Style.RESET_ALL}"""
        )

        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")

        if choice == "11":
            return
        elif choice == "9":
            domain = input(f"{Fore.RED}{Style.BRIGHT}Enter an domain > {Style.RESET_ALL}")
            wordlist = input(f"{Fore.RED}{Style.BRIGHT}Enter the wordlist path > {Style.RESET_ALL}")
            print("\n")
            BruteForce(domain, wordlist)
        elif choice == "10":
            domain = input(f"{Fore.RED}{Style.BRIGHT}Enter an domain > {Style.RESET_ALL}")
            output_file = input(f"{Fore.RED}{Style.BRIGHT}Enter the output file (e.g. out.xml) > {Style.RESET_ALL}")
            print("\n")
            SaveOutput(domain, output_file)
        elif choice in DNSENUM_COMMANDS:
            domain = input(f"{Fore.RED}{Style.BRIGHT}Enter an domain > {Style.RESET_ALL}")
            print("\n")
            run_dnsenum(domain, DNSENUM_COMMANDS[choice])
        else:
            os.system("clear")
            print(f"{Fore.RED}{Style.BRIGHT} Command invalid!{Style.RESET_ALL}")


def InstallDNSenum():
    return ensure_tool_installed("dnsenum", "DNSenum", "dnsenum")


def run_dnsenum(domain, arguments):
    if not InstallDNSenum():
        return False
    return run_tool_command(["dnsenum", *arguments, domain], "DNSenum")


def DefaultEnumeration(domainuser):
    return run_dnsenum(domainuser, DNSENUM_COMMANDS["1"])


def EnumerationShortcut(domainuser):
    return run_dnsenum(domainuser, DNSENUM_COMMANDS["2"])


def EnumerationNoReverse(domainuser):
    return run_dnsenum(domainuser, DNSENUM_COMMANDS["3"])


def QueryGoogleDNS(domainuser):
    return run_dnsenum(domainuser, DNSENUM_COMMANDS["4"])


def EnumerationNoColor(domainuser):
    return run_dnsenum(domainuser, DNSENUM_COMMANDS["5"])


def EnumerationWithWhois(domainuser):
    return run_dnsenum(domainuser, DNSENUM_COMMANDS["6"])


def EnumerationPrivateIPs(domainuser):
    return run_dnsenum(domainuser, DNSENUM_COMMANDS["7"])


def EnumerationWithThreads(domainuser):
    return run_dnsenum(domainuser, DNSENUM_COMMANDS["8"])


def BruteForce(domainuser, wordlist):
    return run_dnsenum(domainuser, ["-f", wordlist])


def SaveOutput(domainuser, output_file):
    return run_dnsenum(domainuser, ["-o", output_file])