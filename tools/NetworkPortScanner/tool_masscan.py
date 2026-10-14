"""Masscan menu and scan commands."""

import os

from colorama import Fore, Style

from tools.command_utils import ensure_tool_installed, run_tool_command


def ChooseMasscan():
    while True:
        print(
            f"""{Fore.WHITE}
[1] Basic Scan
[2] Specific Port Scan
[3] All Ports Scan
[4] Back to options{Style.RESET_ALL}"""
        )

        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")
        scans = {"1": BasicScan, "3": AllPortsScan}
        scan = scans.get(choice)

        if scan:
            ip_address = input(f"{Fore.RED}{Style.BRIGHT}Enter an IP > {Style.RESET_ALL}")
            print("\n")
            scan(ip_address)
        elif choice == "2":
            ip_address = input(f"{Fore.RED}{Style.BRIGHT}Enter an IP > {Style.RESET_ALL}")
            ports = input(f"{Fore.RED}{Style.BRIGHT}Enter specific ports (e.g., 1-1000) > {Style.RESET_ALL}")
            print("\n")
            SpecificPortScan(ip_address, ports)
        elif choice == "4":
            return
        else:
            os.system("clear")
            print(f"{Fore.RED}{Style.BRIGHT} Command invalid!{Style.RESET_ALL}")


def InstallMasscan():
    return ensure_tool_installed("masscan", "Masscan", "masscan")


def run_masscan(ip_address, ports):
    if not InstallMasscan():
        return False
    return run_tool_command(
        ["sudo", "masscan", ip_address, "-p", ports],
        "Masscan",
    )


def BasicScan(ip):
    return run_masscan(ip, "22,53,80,443,445")


def SpecificPortScan(ip, ports):
    return run_masscan(ip, ports)


def AllPortsScan(ip):
    return run_masscan(ip, "0-65535")
