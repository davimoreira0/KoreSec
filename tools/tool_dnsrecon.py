"""DNSRecon menu and commands."""

import os

from colorama import Fore, Style

from tools.command_utils import ensure_tool_installed, run_tool_command


# Options that only need a domain (-d <domain>) plus fixed arguments.
DNSRECON_COMMANDS = {
    "1": ["-t", "std"],
    "2": ["-t", "axfr"],
    "3": ["-t", "std", "-n", "8.8.8.8"],
    "4": ["-t", "srv"],
    "7": ["-t", "crt"],
    "8": ["-t", "bing"],
    "9": ["-t", "tld"],
    "10": ["-t", "zonewalk"],
    "11": ["-w"],
    "12": ["-s"],
    "13": ["-a"],
}


def ChooseDNSRecon():
    while True:
        print(
            f"""{Fore.WHITE}
[1] Standard enumeration (SOA, NS, A, AAAA, MX, TXT, SPF)
[2] Try a zone transfer (AXFR)
[3] Standard enumeration using Google DNS
[4] Enumerate SRV records
[5] Reverse lookup of an IP range
[6] Brute force subdomains with a wordlist
[7] Find subdomains via crt.sh
[8] Find subdomains via Bing
[9] Top level domain expansion
[10] DNSSEC zone walking
[11] Standard enumeration + Whois on the IP ranges
[12] Standard enumeration + reverse lookup of SPF ranges
[13] Standard enumeration + zone transfer attempt
[14] DNS cache snooping
[15] Back to options{Style.RESET_ALL}"""
        )

        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")

        if choice == "15":
            return
        elif choice == "5":
            ip_range = input(
                f"{Fore.RED}{Style.BRIGHT}Enter an IP range (e.g. 192.168.0.0/24) > {Style.RESET_ALL}"
            )
            print("\n")
            ReverseLookup(ip_range)
        elif choice == "6":
            domain = input(f"{Fore.RED}{Style.BRIGHT}Enter an domain > {Style.RESET_ALL}")
            wordlist = input(f"{Fore.RED}{Style.BRIGHT}Enter the wordlist path > {Style.RESET_ALL}")
            print("\n")
            BruteForce(domain, wordlist)
        elif choice == "14":
            domain = input(f"{Fore.RED}{Style.BRIGHT}Enter an domain > {Style.RESET_ALL}")
            nameserver = input(f"{Fore.RED}{Style.BRIGHT}Enter the nameserver > {Style.RESET_ALL}")
            wordlist = input(f"{Fore.RED}{Style.BRIGHT}Enter the wordlist path > {Style.RESET_ALL}")
            print("\n")
            CacheSnooping(domain, nameserver, wordlist)
        elif choice in DNSRECON_COMMANDS:
            domain = input(f"{Fore.RED}{Style.BRIGHT}Enter an domain > {Style.RESET_ALL}")
            print("\n")
            run_dnsrecon(domain, DNSRECON_COMMANDS[choice])
        else:
            os.system("clear")
            print(f"{Fore.RED}{Style.BRIGHT} Command invalid!{Style.RESET_ALL}")


def InstallDNSRecon():
    return ensure_tool_installed("dnsrecon", "DNSRecon", "dnsrecon")


def run_dnsrecon(domain, arguments):
    if not InstallDNSRecon():
        return False
    return run_tool_command(["dnsrecon", "-d", domain, *arguments], "DNSRecon")


def StandardEnumeration(domainuser):
    return run_dnsrecon(domainuser, DNSRECON_COMMANDS["1"])


def ZoneTransfer(domainuser):
    return run_dnsrecon(domainuser, DNSRECON_COMMANDS["2"])


def QueryGoogleDNS(domainuser):
    return run_dnsrecon(domainuser, DNSRECON_COMMANDS["3"])


def EnumerateSRVrecords(domainuser):
    return run_dnsrecon(domainuser, DNSRECON_COMMANDS["4"])


def ReverseLookup(ip_range):
    if not InstallDNSRecon():
        return False
    return run_tool_command(["dnsrecon", "-r", ip_range], "DNSRecon")


def BruteForce(domainuser, wordlist):
    return run_dnsrecon(domainuser, ["-t", "brt", "-D", wordlist])


def FindSubdomainsCrtsh(domainuser):
    return run_dnsrecon(domainuser, DNSRECON_COMMANDS["7"])


def FindSubdomainsBing(domainuser):
    return run_dnsrecon(domainuser, DNSRECON_COMMANDS["8"])


def TLDExpansion(domainuser):
    return run_dnsrecon(domainuser, DNSRECON_COMMANDS["9"])


def DNSSECZoneWalk(domainuser):
    return run_dnsrecon(domainuser, DNSRECON_COMMANDS["10"])


def EnumerationWithWhois(domainuser):
    return run_dnsrecon(domainuser, DNSRECON_COMMANDS["11"])


def EnumerationWithSPFReverse(domainuser):
    return run_dnsrecon(domainuser, DNSRECON_COMMANDS["12"])


def EnumerationWithZoneTransfer(domainuser):
    return run_dnsrecon(domainuser, DNSRECON_COMMANDS["13"])


def CacheSnooping(domainuser, nameserver, wordlist):
    return run_dnsrecon(domainuser, ["-t", "snoop", "-n", nameserver, "-D", wordlist])