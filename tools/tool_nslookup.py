"""Nslookup menu and commands."""

import os

from colorama import Fore, Style

from tools.command_utils import ensure_tool_installed, run_tool_command

NSLOOKUP_COMMANDS = {
    "1": [],
    "2": ["-type=A"],
    "3": ["-type=AAAA"],
    "4": ["-type=MX"],
    "5": ["-type=NS"],
    "6": ["-type=TXT"],
    "7": ["-type=CNAME"],
    "8": ["-type=SOA"],
    "10": [],
    "12": ["-type=ANY"],
}


def ChooseNsLookup():
    while True:
        print(
            f"""{Fore.WHITE}
[1] Basic Consultation
[2] Consult record A
[3] Consult record AAAA
[4] Consult record MX
[5] Consult record NS
[6] Consult record TXT
[7] Consult record CNAME
[8] Consult record SOA
[9] Consult an especific DNS
[10] Consult google DNS
[11] Reverse consult
[12] Consult all types
[13] Back to options{Style.RESET_ALL}"""
        )
        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")
        if choice == "13":
            return
        elif choice == "9":
            domain = input(f"{Fore.RED}{Style.BRIGHT}Enter an domain > {Style.RESET_ALL}")
            dns_address = input(f"{Fore.RED}{Style.BRIGHT}Enter an DNS > {Style.RESET_ALL}")
            print("\n")
            ConsultanespecificDNS(domain, dns_address)
        elif choice == "11":
            ip_address = input(f"{Fore.RED}{Style.BRIGHT}Enter an IP > {Style.RESET_ALL}")
            print("\n")
            ReverseDNS(ip_address)
        elif choice in NSLOOKUP_COMMANDS:
            domain = input(f"{Fore.RED}{Style.BRIGHT}Enter an domain > {Style.RESET_ALL}")
            print("\n")
            dns_address = "8.8.8.8" if choice == "10" else None
            run_nslookup(domain, NSLOOKUP_COMMANDS[choice], dns_address)
        else:
            os.system("clear")
            print(f"{Fore.RED}{Style.BRIGHT} Command invalid!{Style.RESET_ALL}")


def InstallNsLookup():
    return ensure_tool_installed("nslookup", "Nslookup", "nslookup")


def run_nslookup(domain, arguments=None, dns_address=None):
    if not InstallNsLookup():
        return False
    command = ["nslookup", *(arguments or []), domain]
    if dns_address:
        command.append(dns_address)
    return run_tool_command(command, "Nslookup")


def BasicConsult(domainuser):
    return run_nslookup(domainuser, NSLOOKUP_COMMANDS["1"])


def ConsultrecordA(domainuser):
    return run_nslookup(domainuser, NSLOOKUP_COMMANDS["2"])


def ConsultrecordAAAA(domainuser):
    return run_nslookup(domainuser, NSLOOKUP_COMMANDS["3"])


def ConsultrecordMX(domainuser):
    return run_nslookup(domainuser, NSLOOKUP_COMMANDS["4"])


def ConsultrecordNS(domainuser):
    return run_nslookup(domainuser, NSLOOKUP_COMMANDS["5"])


def ConsultrecordTXT(domainuser):
    return run_nslookup(domainuser, NSLOOKUP_COMMANDS["6"])


def ConsultrecordCNAME(domainuser):
    return run_nslookup(domainuser, NSLOOKUP_COMMANDS["7"])


def ConsultrecordSOA(domainuser):
    return run_nslookup(domainuser, NSLOOKUP_COMMANDS["8"])


def ConsultanespecificDNS(domainuser, dns_address):
    return run_nslookup(domainuser, dns_address=dns_address)


def Consultgoogledns(domainuser):
    return run_nslookup(domainuser, NSLOOKUP_COMMANDS["10"], "8.8.8.8")


def ReverseDNS(ip_address):
    return run_nslookup(ip_address, [])


def Consultalltypes(domainuser):
    return run_nslookup(domainuser, NSLOOKUP_COMMANDS["12"])
