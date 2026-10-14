"""Dig menu and commands."""

import os

from colorama import Fore, Style

from tools.command_utils import ensure_tool_installed, run_tool_command


DIG_COMMANDS = {
    "1": [],
    "2": ["A"],
    "3": ["AAAA"],
    "4": ["MX"],
    "5": ["NS"],
    "6": ["@8.8.8.8"],
    "7": ["ANY"],
    "8": ["+trace"],
    "10": ["+noall", "+answer"],
    "11": ["TXT"],
}


def ChooseDig():
    while True:
        print(
            f"""{Fore.WHITE}
[1] Queries the default DNS record
[2] Query the IPv4 address
[3] Query the IPv6 address
[4] Shows the servers for receiving emails
[5] Shows the domain's authoritative DNS servers
[6] Query Google DNS
[7] View all available records
[8] Figure out the DNS resolution path
[9] Reverse Query
[10] See only the answer
[11] Query TXT records
[12] Back to options{Style.RESET_ALL}"""
        )

        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")

        if choice == "12":
            return
        elif choice == "9":
            ip_address = input(f"{Fore.RED}{Style.BRIGHT}Enter an DNS > {Style.RESET_ALL}")
            print("\n")
            ReverseQuery(ip_address)
        elif choice in DIG_COMMANDS:
            domain = input(f"{Fore.RED}{Style.BRIGHT}Enter an domain > {Style.RESET_ALL}")
            print("\n")
            run_dig(domain, DIG_COMMANDS[choice])
        else:
            os.system("clear")
            print(f"{Fore.RED}{Style.BRIGHT} Command invalid!{Style.RESET_ALL}")


def InstallDig():
    return ensure_tool_installed("dig", "Dig", "dig")


def run_dig(domain, arguments):
    if not InstallDig():
        return False
    return run_tool_command(["dig", *arguments, domain], "Dig")


def QueriesthedefaultDNSrecord(domainuser):
    return run_dig(domainuser, DIG_COMMANDS["1"])


def QuerytheIPv4address(domainuser):
    return run_dig(domainuser, DIG_COMMANDS["2"])


def QuerytheIPv6address(domainuser):
    return run_dig(domainuser, DIG_COMMANDS["3"])


def ShowsTheServersforReceivingEmails(domainuser):
    return run_dig(domainuser, DIG_COMMANDS["4"])


def ShowsthedomainsauthoritativeDNSservers(domainuser):
    return run_dig(domainuser, DIG_COMMANDS["5"])


def QueryGoogleDNS(domainuser):
    return run_dig(domainuser, DIG_COMMANDS["6"])


def Viewallavailablerecords(domainuser):
    return run_dig(domainuser, DIG_COMMANDS["7"])


def FigureouttheDNSresolutionpath(domainuser):
    return run_dig(domainuser, DIG_COMMANDS["8"])


def ReverseQuery(ip_address):
    return run_dig(ip_address, ["-x"])


def SeeOnlyTheAnswer(domainuser):
    return run_dig(domainuser, DIG_COMMANDS["10"])


def QueryTXTrecords(domainuser):
    return run_dig(domainuser, DIG_COMMANDS["11"])
