"""AutoRecon menu and commands."""

import os

from colorama import Fore, Style

from tools.command_utils import ensure_tool_installed, format_menu_columns, run_tool_command


# Options that only need a target plus fixed arguments.
AUTORECON_COMMANDS = {
    "1": [],
    "3": ["-v"],
    "4": ["-vv"],
    "5": ["--single-target"],
    "6": ["--only-scans-dir"],
    "9": ["-m", "10", "-mp", "5"],
    "10": ["-p", "T:1-65535"],
    "15": ["--dirbuster.recursive"],
    "20": ["--proxychains"],
    "21": ["--disable-keyboard-control"],
    "22": ["--redirect-host-discovery.update-hosts"],
}

# Options that need a target plus one extra value: choice -> (prompt, flag).
AUTORECON_VALUE_COMMANDS = {
    "2": ("Enter the ports (e.g. 80,443,T:1-1000,U:53)", "-p"),
    "8": ("Enter the output directory (e.g. results)", "-o"),
    "11": ("Enter the extra nmap options (e.g. -sV)", "--nmap-append"),
    "12": ("Enter the tool (feroxbuster, gobuster, dirsearch, ffuf, dirb)", "--dirbuster.tool"),
    "13": ("Enter the wordlist path", "--dirbuster.wordlist"),
    "14": ("Enter the extensions separated by comma (e.g. php,html,txt)", "--dirbuster.ext"),
    "16": ("Enter the base domain (e.g. example.com)", "--subdomain-enum.domain"),
    "17": ("Enter the base hostname (e.g. example.com)", "--vhost-enum.hostname"),
    "18": ("Enter the domain (e.g. example.local)", "--global.domain"),
    "19": ("Enter the maximum time in minutes", "--timeout"),
}

DIRBUSTER_TOOLS = ["feroxbuster", "gobuster", "dirsearch", "ffuf", "dirb"]


def ChooseAutoRecon():
    while True:
        menu_options = [
            "[1] Default scan",
            "[2] Scan specific ports",
            "[3] Default scan with verbose output",
            "[4] Default scan with more verbose output",
            "[5] Scan a single target (no directory named after the target)",
            "[6] Create only the scans directory",
            "[7] Scan multiple targets from a file",
            "[8] Scan saving the results in a custom directory",
            "[9] Scan limited to 10 concurrent scans (5 port scans)",
            "[10] Scan all TCP ports",
            "[11] Scan appending extra nmap options",
            "[12] Scan choosing the directory busting tool",
            "[13] Scan using a custom directory busting wordlist",
            "[14] Scan using custom directory busting extensions",
            "[15] Scan with recursive directory busting",
            "[16] Scan enumerating the subdomains of a domain",
            "[17] Scan enumerating the virtual hosts of a hostname",
            "[18] Scan using a domain (DNS / Active Directory)",
            "[19] Scan with a maximum time (minutes)",
            "[20] Scan through proxychains",
            "[21] Scan without keyboard control (SSH / Docker)",
            "[22] Scan adding the redirect hostnames to /etc/hosts",
            "[23] List the available plugins",
            "[24] Show the AutoRecon version",
            "[25] Back to options",
        ]
        print(f"{Fore.WHITE}\n{format_menu_columns(menu_options)}\n{Style.RESET_ALL}")

        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")

        if choice == "25":
            return
        elif choice == "7":
            target_file = input(f"{Fore.RED}{Style.BRIGHT}Enter the targets file path > {Style.RESET_ALL}")
            print("\n")
            ScanFromFile(target_file)
        elif choice == "23":
            print("\n")
            ListPlugins()
        elif choice == "24":
            print("\n")
            ShowVersion()
        elif choice in AUTORECON_VALUE_COMMANDS:
            prompt, flag = AUTORECON_VALUE_COMMANDS[choice]
            target = input(f"{Fore.RED}{Style.BRIGHT}Enter an IP, CIDR or hostname > {Style.RESET_ALL}")
            value = input(f"{Fore.RED}{Style.BRIGHT}{prompt} > {Style.RESET_ALL}")
            if choice == "12" and value not in DIRBUSTER_TOOLS:
                os.system("clear")
                print(f"{Fore.RED}{Style.BRIGHT} Tool invalid!{Style.RESET_ALL}")
                continue
            print("\n")
            run_autorecon(target, [flag, value])
        elif choice in AUTORECON_COMMANDS:
            target = input(f"{Fore.RED}{Style.BRIGHT}Enter an IP, CIDR or hostname > {Style.RESET_ALL}")
            print("\n")
            run_autorecon(target, AUTORECON_COMMANDS[choice])
        else:
            os.system("clear")
            print(f"{Fore.RED}{Style.BRIGHT} Command invalid!{Style.RESET_ALL}")


def InstallAutoRecon():
    return ensure_tool_installed("autorecon", "AutoRecon", "autorecon")


def run_autorecon(target, arguments):
    if not InstallAutoRecon():
        return False
    # The target goes first so options that accept several values
    # (e.g. --dirbuster.wordlist) do not consume it.
    return run_tool_command(["autorecon", target, *arguments], "AutoRecon")


def DefaultScan(targetuser):
    return run_autorecon(targetuser, AUTORECON_COMMANDS["1"])


def ScanSpecificPorts(targetuser, ports):
    return run_autorecon(targetuser, ["-p", ports])


def ScanVerbose(targetuser):
    return run_autorecon(targetuser, AUTORECON_COMMANDS["3"])


def ScanMoreVerbose(targetuser):
    return run_autorecon(targetuser, AUTORECON_COMMANDS["4"])


def ScanSingleTarget(targetuser):
    return run_autorecon(targetuser, AUTORECON_COMMANDS["5"])


def ScanOnlyScansDir(targetuser):
    return run_autorecon(targetuser, AUTORECON_COMMANDS["6"])


def ScanFromFile(target_file):
    if not InstallAutoRecon():
        return False
    return run_tool_command(["autorecon", "-t", target_file], "AutoRecon")


def ScanCustomOutput(targetuser, output_dir):
    return run_autorecon(targetuser, ["-o", output_dir])


def ScanLimitedConcurrency(targetuser):
    return run_autorecon(targetuser, AUTORECON_COMMANDS["9"])


def ScanAllTCPPorts(targetuser):
    return run_autorecon(targetuser, AUTORECON_COMMANDS["10"])


def ScanNmapAppend(targetuser, nmap_options):
    return run_autorecon(targetuser, ["--nmap-append", nmap_options])


def ScanDirbusterTool(targetuser, tool):
    return run_autorecon(targetuser, ["--dirbuster.tool", tool])


def ScanDirbusterWordlist(targetuser, wordlist):
    return run_autorecon(targetuser, ["--dirbuster.wordlist", wordlist])


def ScanDirbusterExtensions(targetuser, extensions):
    return run_autorecon(targetuser, ["--dirbuster.ext", extensions])


def ScanDirbusterRecursive(targetuser):
    return run_autorecon(targetuser, AUTORECON_COMMANDS["15"])


def ScanSubdomainEnum(targetuser, domain):
    return run_autorecon(targetuser, ["--subdomain-enum.domain", domain])


def ScanVhostEnum(targetuser, hostname):
    return run_autorecon(targetuser, ["--vhost-enum.hostname", hostname])


def ScanGlobalDomain(targetuser, domain):
    return run_autorecon(targetuser, ["--global.domain", domain])


def ScanWithTimeout(targetuser, minutes):
    return run_autorecon(targetuser, ["--timeout", minutes])


def ScanProxychains(targetuser):
    return run_autorecon(targetuser, AUTORECON_COMMANDS["20"])


def ScanNoKeyboardControl(targetuser):
    return run_autorecon(targetuser, AUTORECON_COMMANDS["21"])


def ScanUpdateHosts(targetuser):
    return run_autorecon(targetuser, AUTORECON_COMMANDS["22"])


def ListPlugins():
    if not InstallAutoRecon():
        return False
    return run_tool_command(["autorecon", "--list"], "AutoRecon")


def ShowVersion():
    if not InstallAutoRecon():
        return False
    return run_tool_command(["autorecon", "--version"], "AutoRecon")
