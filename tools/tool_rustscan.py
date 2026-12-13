"""RustScan menu and scan commands."""

import os

from colorama import Fore, Style

from tools.command_utils import ensure_tool_installed, run_tool_command


def ChooseRustScan():
    while True:
        print(
            f"""{Fore.WHITE}
[1] Basic Scan
[2] Specific Port Scan
[3] All Ports Scan
[4] Service & OS Detection With Nmap
[5] Back to options{Style.RESET_ALL}"""
        )

        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")
        scan_options = {
            "1": BasicScan,
            "3": AllPortsScan,
            "4": ServiceOSDetection,
        }
        scan = scan_options.get(choice)

        if scan:
            ip_address = input(f"{Fore.RED}{Style.BRIGHT}Enter an IP > {Style.RESET_ALL}")
            print("\n")
            scan(ip_address)
        elif choice == "2":
            ip_address = input(f"{Fore.RED}{Style.BRIGHT}Enter an IP > {Style.RESET_ALL}")
            ports = input(f"{Fore.RED}{Style.BRIGHT}Enter specific ports (e.g., 1-1000) > {Style.RESET_ALL}")
            print("\n")
            SpecificPortScan(ip_address, ports)
        elif choice == "5":
            return
        else:
            os.system("clear")
            print(f"{Fore.RED}{Style.BRIGHT} Command invalid!{Style.RESET_ALL}")


def InstallRustScan():
    return ensure_tool_installed("rustscan", "RustScan", "rustscan")


def run_rustscan(command):
    if not InstallRustScan():
        return False
    return run_tool_command(["sudo", "rustscan", *command], "RustScan")


def BasicScan(ip):
    return run_rustscan(["-a", ip])


def SpecificPortScan(ip, ports):
    return run_rustscan(["-a", ip, "-p", ports])


def AllPortsScan(ip):
    return run_rustscan(["-a", ip, "-p", "1-65535"])


def ServiceOSDetection(ip):
    return run_rustscan(["-a", ip, "--", "-sV", "-O", "-sC"])
