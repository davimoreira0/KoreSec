"""Subfinder menu and commands."""

import os

from colorama import Fore, Style

from tools.command_utils import ensure_tool_installed, run_tool_command


# Options that only need a domain (-d <domain>) plus fixed arguments.
SUBFINDER_COMMANDS = {
    "1": [],
    "2": ["-all"],
    "3": ["-silent"],
    "4": ["-recursive"],
    "5": ["-nW"],
    "6": ["-oI"],
    "7": ["-cs"],
    "8": ["-t", "50"],
    "9": ["-rl", "10"],
    "10": ["-r", "8.8.8.8,1.1.1.1"],
}


def ChooseSubfinder():
    while True:
        print(
            f"""{Fore.WHITE}
[1] Default enumeration
[2] Enumeration using all sources (slower)
[3] Enumeration showing only the subdomains
[4] Enumeration using only recursive sources
[5] Show only active subdomains
[6] Enumeration showing the IP addresses
[7] Enumeration showing the data sources
[8] Enumeration using 50 threads
[9] Enumeration limited to 10 requests per second
[10] Enumeration using Google and Cloudflare DNS resolvers
[11] Save the output to a file
[12] Save the output as JSON
[13] Enumeration of multiple domains from a file
[14] List the available sources
[15] Back to options{Style.RESET_ALL}"""
        )

        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")

        if choice == "15":
            return
        elif choice == "11":
            domain = input(f"{Fore.RED}{Style.BRIGHT}Enter an domain > {Style.RESET_ALL}")
            output_file = input(f"{Fore.RED}{Style.BRIGHT}Enter the output file (e.g. out.txt) > {Style.RESET_ALL}")
            print("\n")
            SaveOutput(domain, output_file)
        elif choice == "12":
            domain = input(f"{Fore.RED}{Style.BRIGHT}Enter an domain > {Style.RESET_ALL}")
            output_file = input(f"{Fore.RED}{Style.BRIGHT}Enter the output file (e.g. out.json) > {Style.RESET_ALL}")
            print("\n")
            SaveJSON(domain, output_file)
        elif choice == "13":
            domain_file = input(f"{Fore.RED}{Style.BRIGHT}Enter the domains file path > {Style.RESET_ALL}")
            print("\n")
            EnumerateFromFile(domain_file)
        elif choice == "14":
            print("\n")
            ListSources()
        elif choice in SUBFINDER_COMMANDS:
            domain = input(f"{Fore.RED}{Style.BRIGHT}Enter an domain > {Style.RESET_ALL}")
            print("\n")
            run_subfinder(domain, SUBFINDER_COMMANDS[choice])
        else:
            os.system("clear")
            print(f"{Fore.RED}{Style.BRIGHT} Command invalid!{Style.RESET_ALL}")


def InstallSubfinder():
    return ensure_tool_installed("subfinder", "Subfinder", "subfinder")


def run_subfinder(domain, arguments):
    if not InstallSubfinder():
        return False
    return run_tool_command(["subfinder", "-d", domain, *arguments], "Subfinder")


def DefaultEnumeration(domainuser):
    return run_subfinder(domainuser, SUBFINDER_COMMANDS["1"])


def EnumerationAllSources(domainuser):
    return run_subfinder(domainuser, SUBFINDER_COMMANDS["2"])


def EnumerationSilent(domainuser):
    return run_subfinder(domainuser, SUBFINDER_COMMANDS["3"])


def EnumerationRecursive(domainuser):
    return run_subfinder(domainuser, SUBFINDER_COMMANDS["4"])


def EnumerationActiveOnly(domainuser):
    return run_subfinder(domainuser, SUBFINDER_COMMANDS["5"])


def EnumerationShowIPs(domainuser):
    return run_subfinder(domainuser, SUBFINDER_COMMANDS["6"])


def EnumerationShowSources(domainuser):
    return run_subfinder(domainuser, SUBFINDER_COMMANDS["7"])


def EnumerationWithThreads(domainuser):
    return run_subfinder(domainuser, SUBFINDER_COMMANDS["8"])


def EnumerationRateLimit(domainuser):
    return run_subfinder(domainuser, SUBFINDER_COMMANDS["9"])


def EnumerationCustomResolvers(domainuser):
    return run_subfinder(domainuser, SUBFINDER_COMMANDS["10"])


def SaveOutput(domainuser, output_file):
    return run_subfinder(domainuser, ["-o", output_file])


def SaveJSON(domainuser, output_file):
    return run_subfinder(domainuser, ["-oJ", "-o", output_file])


def EnumerateFromFile(domain_file):
    if not InstallSubfinder():
        return False
    return run_tool_command(["subfinder", "-dL", domain_file], "Subfinder")


def ListSources():
    if not InstallSubfinder():
        return False
    return run_tool_command(["subfinder", "-ls"], "Subfinder")