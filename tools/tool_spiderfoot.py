"""SpiderFoot menu and commands."""

import os

from colorama import Fore, Style

from tools.command_utils import ensure_tool_installed, format_menu_columns, run_tool_command


# On Kali the package installs the "spiderfoot" command (sf.py in the source tree).
SPIDERFOOT_BIN = "spiderfoot"

# Options that only need a target (-s <target>) plus fixed arguments.
SPIDERFOOT_COMMANDS = {
    "1": ["-u", "passive"],
    "2": ["-u", "footprint"],
    "3": ["-u", "investigate"],
    "4": ["-u", "all"],
    "5": ["-x", "-u", "footprint"],
    "6": ["-u", "passive", "-o", "json"],
    "7": ["-u", "passive", "-o", "csv"],
    "8": ["-u", "passive", "-o", "csv", "-H", "-n"],
    "9": ["-u", "passive", "-q"],
    "10": ["-u", "passive", "-d"],
}

# Options that need a target plus one extra value: choice -> (prompt, base arguments, flag).
SPIDERFOOT_VALUE_COMMANDS = {
    "11": ("Enter the modules separated by comma (e.g. sfp_dnsresolve,sfp_crt)", [], "-m"),
    "12": ("Enter the event types separated by comma (e.g. INTERNET_NAME,IP_ADDRESS)", [], "-t"),
    "13": ("Enter the event types to show (e.g. EMAILADDR,INTERNET_NAME)", ["-u", "passive"], "-F"),
    "14": ("Enter the max number of concurrent modules (e.g. 5)", ["-u", "passive"], "-max-threads"),
    "15": ("Enter the maximum data length to display (e.g. 100)", ["-u", "passive"], "-S"),
    "16": ("Enter the CSV delimiter (e.g. ;)", ["-u", "passive", "-o", "csv"], "-D"),
}


def ChooseSpiderFoot():
    while True:
        menu_options = [
            "[1] Passive scan (does not touch the target)",
            "[2] Footprint scan (discovers what the target exposes)",
            "[3] Investigate scan (checks if the target is malicious)",
            "[4] Scan using all modules",
            "[5] Strict footprint scan (only modules that consume the target)",
            "[6] Passive scan with JSON output",
            "[7] Passive scan with CSV output",
            "[8] Passive scan with CSV output without headers and newlines",
            "[9] Passive scan with logging disabled",
            "[10] Passive scan with debug output",
            "[11] Scan using specific modules",
            "[12] Scan collecting specific event types",
            "[13] Passive scan showing only specific event types",
            "[14] Passive scan with a custom number of concurrent modules",
            "[15] Passive scan truncating the displayed data",
            "[16] Passive scan with CSV output and a custom delimiter",
            "[17] Start the web interface",
            "[18] List the available modules",
            "[19] List the available event types",
            "[20] Run correlation rules against a scan ID",
            "[21] Show the SpiderFoot version",
            "[22] Back to options",
        ]
        print(f"{Fore.WHITE}\n{format_menu_columns(menu_options)}\n{Style.RESET_ALL}")

        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")

        if choice == "22":
            return
        elif choice == "17":
            listen = input(
                f"{Fore.RED}{Style.BRIGHT}Enter the IP:port to listen on (e.g. 127.0.0.1:5001) > {Style.RESET_ALL}"
            )
            print("\n")
            StartWebInterface(listen)
        elif choice == "18":
            print("\n")
            ListModules()
        elif choice == "19":
            print("\n")
            ListEventTypes()
        elif choice == "20":
            scan_id = input(f"{Fore.RED}{Style.BRIGHT}Enter the scan ID > {Style.RESET_ALL}")
            print("\n")
            RunCorrelation(scan_id)
        elif choice == "21":
            print("\n")
            ShowVersion()
        elif choice in SPIDERFOOT_VALUE_COMMANDS:
            prompt, base_arguments, flag = SPIDERFOOT_VALUE_COMMANDS[choice]
            target = input(
                f"{Fore.RED}{Style.BRIGHT}Enter a target (domain, IP, email, name...) > {Style.RESET_ALL}"
            )
            value = input(f"{Fore.RED}{Style.BRIGHT}{prompt} > {Style.RESET_ALL}")
            print("\n")
            run_spiderfoot(target, [*base_arguments, flag, value])
        elif choice in SPIDERFOOT_COMMANDS:
            target = input(
                f"{Fore.RED}{Style.BRIGHT}Enter a target (domain, IP, email, name...) > {Style.RESET_ALL}"
            )
            print("\n")
            run_spiderfoot(target, SPIDERFOOT_COMMANDS[choice])
        else:
            os.system("clear")
            print(f"{Fore.RED}{Style.BRIGHT} Command invalid!{Style.RESET_ALL}")


def InstallSpiderFoot():
    return ensure_tool_installed(SPIDERFOOT_BIN, "SpiderFoot", "spiderfoot")


def run_spiderfoot(target, arguments):
    if not InstallSpiderFoot():
        return False
    return run_tool_command([SPIDERFOOT_BIN, "-s", target, *arguments], "SpiderFoot")


def run_spiderfoot_plain(arguments):
    if not InstallSpiderFoot():
        return False
    return run_tool_command([SPIDERFOOT_BIN, *arguments], "SpiderFoot")


def PassiveScan(targetuser):
    return run_spiderfoot(targetuser, SPIDERFOOT_COMMANDS["1"])


def FootprintScan(targetuser):
    return run_spiderfoot(targetuser, SPIDERFOOT_COMMANDS["2"])


def InvestigateScan(targetuser):
    return run_spiderfoot(targetuser, SPIDERFOOT_COMMANDS["3"])


def AllModulesScan(targetuser):
    return run_spiderfoot(targetuser, SPIDERFOOT_COMMANDS["4"])


def StrictFootprintScan(targetuser):
    return run_spiderfoot(targetuser, SPIDERFOOT_COMMANDS["5"])


def PassiveScanJSON(targetuser):
    return run_spiderfoot(targetuser, SPIDERFOOT_COMMANDS["6"])


def PassiveScanCSV(targetuser):
    return run_spiderfoot(targetuser, SPIDERFOOT_COMMANDS["7"])


def PassiveScanCSVNoHeaders(targetuser):
    return run_spiderfoot(targetuser, SPIDERFOOT_COMMANDS["8"])


def PassiveScanQuiet(targetuser):
    return run_spiderfoot(targetuser, SPIDERFOOT_COMMANDS["9"])


def PassiveScanDebug(targetuser):
    return run_spiderfoot(targetuser, SPIDERFOOT_COMMANDS["10"])


def ScanModules(targetuser, modules):
    return run_spiderfoot(targetuser, ["-m", modules])


def ScanEventTypes(targetuser, event_types):
    return run_spiderfoot(targetuser, ["-t", event_types])


def PassiveScanShowEventTypes(targetuser, event_types):
    return run_spiderfoot(targetuser, ["-u", "passive", "-F", event_types])


def PassiveScanMaxThreads(targetuser, threads):
    return run_spiderfoot(targetuser, ["-u", "passive", "-max-threads", threads])


def PassiveScanTruncate(targetuser, length):
    return run_spiderfoot(targetuser, ["-u", "passive", "-S", length])


def PassiveScanCSVDelimiter(targetuser, delimiter):
    return run_spiderfoot(targetuser, ["-u", "passive", "-o", "csv", "-D", delimiter])


def StartWebInterface(listen):
    return run_spiderfoot_plain(["-l", listen])


def ListModules():
    return run_spiderfoot_plain(["-M"])


def ListEventTypes():
    return run_spiderfoot_plain(["-T"])


def RunCorrelation(scan_id):
    return run_spiderfoot_plain(["-C", scan_id])


def ShowVersion():
    return run_spiderfoot_plain(["-V"])
