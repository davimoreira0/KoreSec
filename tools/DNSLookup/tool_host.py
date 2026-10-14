"""Host menu and commands for DNS reconnaissance during authorized testing."""

import ipaddress
import os

from colorama import Fore, Style

from tools.command_utils import ensure_tool_installed, run_tool_command


HOST_COMMANDS = {
    "1": [],
    "2": ["-t", "A"],
    "3": ["-t", "AAAA"],
    "4": ["-t", "MX"],
    "5": ["-t", "NS"],
    "6": ["-t", "TXT"],
    "7": ["-t", "CNAME"],
    "8": ["-t", "SOA"],
    "9": ["-a"],
    "14": ["-v"],
}


def ChooseHost():
    """Display the host utility menu until the user returns to the main menu."""
    while True:
        print(
            f"""{Fore.WHITE}
[1] Basic DNS lookup
[2] Consult record A (IPv4)
[3] Consult record AAAA (IPv6)
[4] Consult record MX (mail servers)
[5] Consult record NS (name servers)
[6] Consult record TXT
[7] Consult record CNAME
[8] Consult record SOA
[9] Consult all available record types
[10] Use a specific DNS server
[11] Use Google DNS (8.8.8.8)
[12] Use Cloudflare DNS (1.1.1.1)
[13] Reverse DNS lookup (PTR)
[14] Verbose DNS lookup
[15] Back to options{Style.RESET_ALL}"""
        )
        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}").strip()

        if choice == "15":
            return
        elif choice == "10":
            target = _read_target("Enter a domain or IP > ")
            if target is None:
                continue
            dns_address = _read_dns_server()
            if dns_address is None:
                continue
            print("\n")
            ConsultSpecificDNS(target, dns_address)
        elif choice == "11":
            target = _read_target("Enter a domain or IP > ")
            if target is not None:
                print("\n")
                ConsultGoogleDNS(target)
        elif choice == "12":
            target = _read_target("Enter a domain or IP > ")
            if target is not None:
                print("\n")
                ConsultCloudflareDNS(target)
        elif choice == "13":
            ip_address = input(
                f"{Fore.RED}{Style.BRIGHT}Enter an IP address > {Style.RESET_ALL}"
            ).strip()
            if not _is_ip_address(ip_address):
                _show_invalid("Please enter a valid IPv4 or IPv6 address.")
                continue
            print("\n")
            ReverseDNS(ip_address)
        elif choice in HOST_COMMANDS:
            target = _read_target("Enter a domain or IP > ")
            if target is not None:
                print("\n")
                run_host(target, HOST_COMMANDS[choice])
        else:
            os.system("cls" if os.name == "nt" else "clear")
            print(f"{Fore.RED}{Style.BRIGHT} Command invalid!{Style.RESET_ALL}")


def InstallHost():
    """Ensure that the system's host DNS utility is installed."""
    return ensure_tool_installed("host", "Host", "bind9-host")


def run_host(target, arguments=None, dns_address=None):
    """Run host with argument-list execution, avoiding shell interpretation."""
    target = (target or "").strip()
    if not _is_valid_target(target):
        _show_invalid("Please enter a valid domain name or IP address.")
        return False

    if dns_address is not None and not _is_valid_dns_server(dns_address):
        _show_invalid("Please enter a valid DNS server address or hostname.")
        return False

    if not InstallHost():
        return False

    command = ["host", *(arguments or []), target]
    if dns_address:
        command.append(dns_address)
    return run_tool_command(command, "Host")


def _read_target(prompt):
    target = input(f"{Fore.RED}{Style.BRIGHT}{prompt}{Style.RESET_ALL}").strip()
    if not _is_valid_target(target):
        _show_invalid("Please enter a valid domain name or IP address.")
        return None
    return target


def _read_dns_server():
    server = input(
        f"{Fore.RED}{Style.BRIGHT}Enter DNS server IP or hostname > {Style.RESET_ALL}"
    ).strip()
    if not _is_valid_dns_server(server):
        _show_invalid("Please enter a valid DNS server IP or hostname.")
        return None
    return server


def _is_valid_target(target):
    """Basic input checks to prevent empty values and option injection."""
    return bool(target) and not target.startswith("-") and not any(
        character.isspace() for character in target
    )


def _is_valid_dns_server(server):
    return bool(server) and not server.startswith("-") and not any(
        character.isspace() for character in server
    )


def _is_ip_address(value):
    try:
        ipaddress.ip_address(value)
        return True
    except ValueError:
        return False


def _show_invalid(message):
    print(f"{Fore.RED}{Style.BRIGHT}{message}{Style.RESET_ALL}")


def BasicConsult(target):
    return run_host(target, HOST_COMMANDS["1"])


def ConsultrecordA(target):
    return run_host(target, HOST_COMMANDS["2"])


def ConsultrecordAAAA(target):
    return run_host(target, HOST_COMMANDS["3"])


def ConsultrecordMX(target):
    return run_host(target, HOST_COMMANDS["4"])


def ConsultrecordNS(target):
    return run_host(target, HOST_COMMANDS["5"])


def ConsultrecordTXT(target):
    return run_host(target, HOST_COMMANDS["6"])


def ConsultrecordCNAME(target):
    return run_host(target, HOST_COMMANDS["7"])


def ConsultrecordSOA(target):
    return run_host(target, HOST_COMMANDS["8"])


def Consultalltypes(target):
    return run_host(target, HOST_COMMANDS["9"])


def ConsultSpecificDNS(target, dns_address):
    return run_host(target, dns_address=dns_address)


def ConsultGoogleDNS(target):
    return run_host(target, dns_address="8.8.8.8")


def ConsultCloudflareDNS(target):
    return run_host(target, dns_address="1.1.1.1")


def ReverseDNS(ip_address):
    if not _is_ip_address(ip_address):
        _show_invalid("Please enter a valid IPv4 or IPv6 address.")
        return False
    return run_host(ip_address)


def VerboseConsult(target):
    return run_host(target, HOST_COMMANDS["14"])
