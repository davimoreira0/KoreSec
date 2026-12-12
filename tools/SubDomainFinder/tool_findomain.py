"""Findomain menu and commands."""

import os

from colorama import Fore, Style

from tools.command_utils import ensure_tool_installed, run_tool_command


# Options that only need a domain (-t <domain>) plus fixed arguments.
FINDOMAIN_COMMANDS = {
    "1": [],
    "2": ["-r"],
    "3": ["-i"],
    "4": ["-r", "-i"],
    "5": ["-q"],
    "6": ["--http-status"],
    "7": ["--threads", "50"],
    "8": ["-o"],
}


def ChooseFindomain():
    while True:
        print(
            f"""{Fore.WHITE}
[1] Default enumeration
[2] Enumeration resolving the subdomains
[3] Enumeration showing the IP addresses
[4] Enumeration resolving and showing the IP addresses
[5] Enumeration showing only the subdomains
[6] Enumeration checking the HTTP status
[7] Enumeration using 50 threads
[8] Save the output to a file named after the domain
[9] Save the output to a custom file
[10] Enumeration of multiple domains from a file
[11] Back to options{Style.RESET_ALL}"""
        )

        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")

        if choice == "11":
            return
        elif choice == "9":
            domain = input(f"{Fore.RED}{Style.BRIGHT}Enter an domain > {Style.RESET_ALL}")
            output_file = input(f"{Fore.RED}{Style.BRIGHT}Enter the output file (e.g. out.txt) > {Style.RESET_ALL}")
            print("\n")
            SaveOutput(domain, output_file)
        elif choice == "10":
            domain_file = input(f"{Fore.RED}{Style.BRIGHT}Enter the domains file path > {Style.RESET_ALL}")
            print("\n")
            EnumerateFromFile(domain_file)
        elif choice in FINDOMAIN_COMMANDS:
            domain = input(f"{Fore.RED}{Style.BRIGHT}Enter an domain > {Style.RESET_ALL}")
            print("\n")
            run_findomain(domain, FINDOMAIN_COMMANDS[choice])
        else:
            os.system("clear")
            print(f"{Fore.RED}{Style.BRIGHT} Command invalid!{Style.RESET_ALL}")


def InstallFindomain():
    return ensure_tool_installed("findomain", "Findomain", "findomain")


def run_findomain(domain, arguments):
    if not InstallFindomain():
        return False
    return run_tool_command(["findomain", "-t", domain, *arguments], "Findomain")


def DefaultEnumeration(domainuser):
    return run_findomain(domainuser, FINDOMAIN_COMMANDS["1"])


def EnumerationResolved(domainuser):
    return run_findomain(domainuser, FINDOMAIN_COMMANDS["2"])


def EnumerationShowIPs(domainuser):
    return run_findomain(domainuser, FINDOMAIN_COMMANDS["3"])


def EnumerationResolvedWithIPs(domainuser):
    return run_findomain(domainuser, FINDOMAIN_COMMANDS["4"])


def EnumerationQuiet(domainuser):
    return run_findomain(domainuser, FINDOMAIN_COMMANDS["5"])


def EnumerationHTTPStatus(domainuser):
    return run_findomain(domainuser, FINDOMAIN_COMMANDS["6"])


def EnumerationWithThreads(domainuser):
    return run_findomain(domainuser, FINDOMAIN_COMMANDS["7"])


def SaveOutputDomainName(domainuser):
    return run_findomain(domainuser, FINDOMAIN_COMMANDS["8"])


def SaveOutput(domainuser, output_file):
    return run_findomain(domainuser, ["-u", output_file])


def EnumerateFromFile(domain_file):
    if not InstallFindomain():
        return False
    return run_tool_command(["findomain", "-f", domain_file], "Findomain")