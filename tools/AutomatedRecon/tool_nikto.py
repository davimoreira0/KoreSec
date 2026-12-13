"""Nikto menu and commands."""

import os

from colorama import Fore, Style

from tools.command_utils import ensure_tool_installed, format_menu_columns, run_tool_command


# Options that only need a target (-h <target>) plus fixed arguments.
NIKTO_COMMANDS = {
    "1": [],
    "2": ["-ssl"],
    "3": ["-nossl"],
    "4": ["-followredirects"],
    "5": ["-Display", "V"],
    "6": ["-nointeractive"],
    "7": ["-no404"],
    "8": ["-nolookup"],
    "9": ["-Cgidirs", "all"],
    "10": ["-Tuning", "3"],
    "11": ["-Tuning", "2"],
    "12": ["-Tuning", "4"],
    "13": ["-Tuning", "9"],
    "14": ["-Tuning", "b"],
    "15": ["-Tuning", "e"],
    "16": ["-Tuning", "a"],
}

# Options that need a target plus one extra value: choice -> (prompt, flag).
NIKTO_VALUE_COMMANDS = {
    "17": ("Enter the port (e.g. 8080)", "-port"),
    "18": ("Enter the tuning codes (e.g. 123b, or x6 to exclude 6)", "-Tuning"),
    "19": ("Enter the maximum time per host (e.g. 1h, 60m, 3600s)", "-maxtime"),
    "20": ("Enter the request timeout in seconds", "-timeout"),
    "21": ("Enter the pause between tests in seconds", "-Pause"),
    "22": ("Enter the User-Agent", "-useragent"),
    "23": ("Enter the credentials (id:pass or id:pass:realm)", "-id"),
    "24": ("Enter the virtual host", "-vhost"),
    "25": ("Enter the root directory (e.g. /admin)", "-root"),
    "26": ("Enter the header (e.g. 'X-Test: 1')", "-Add-header"),
    "27": ("Enter the proxy (e.g. http://127.0.0.1:8080)", "-useproxy"),
    "28": ("Enter the plugins separated by semicolon (e.g. headers;apache_expect_xss)", "-Plugins"),
    "29": ("Enter the encoding technique (1-8, A, B or R)", "-evasion"),
    "30": ("Enter the platform (nix, win, all)", "-Platform"),
}

PLATFORMS = ["nix", "win", "all"]
FORMATS = ["csv", "json", "htm", "sql", "txt", "xml"]


def ChooseNikto():
    while True:
        menu_options = [
            "[1] Default scan",
            "[2] Scan forcing SSL",
            "[3] Scan disabling SSL",
            "[4] Scan following redirects",
            "[5] Scan with verbose output",
            "[6] Scan without interactive features",
            "[7] Scan without guessing the 404 page",
            "[8] Scan without DNS lookups",
            "[9] Scan all CGI directories",
            "[10] Scan for information disclosure",
            "[11] Scan for misconfigurations / default files",
            "[12] Scan for injection (XSS / Script / HTML)",
            "[13] Scan for SQL injection",
            "[14] Scan for software identification",
            "[15] Scan for administrative consoles",
            "[16] Scan for authentication bypass",
            "[17] Scan a specific port",
            "[18] Scan with custom tuning",
            "[19] Scan with a maximum time per host",
            "[20] Scan with a custom request timeout",
            "[21] Scan with a pause between tests",
            "[22] Scan with a custom User-Agent",
            "[23] Scan with host authentication",
            "[24] Scan with a virtual host",
            "[25] Scan prepending a root directory",
            "[26] Scan adding a custom HTTP header",
            "[27] Scan through a proxy",
            "[28] Scan running specific plugins",
            "[29] Scan using an encoding technique (evasion)",
            "[30] Scan choosing the target platform",
            "[31] Scan saving the output to a file",
            "[32] Scan multiple targets from a file",
            "[33] List the available plugins",
            "[34] Show the plugin and database versions",
            "[35] Check the database files for syntax errors",
            "[36] Back to options",
        ]
        print(f"{Fore.WHITE}\n{format_menu_columns(menu_options)}\n{Style.RESET_ALL}")

        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")

        if choice == "36":
            return
        elif choice == "31":
            target = input(f"{Fore.RED}{Style.BRIGHT}Enter an host or URL > {Style.RESET_ALL}")
            output_file = input(f"{Fore.RED}{Style.BRIGHT}Enter the output file (e.g. out.html) > {Style.RESET_ALL}")
            output_format = input(
                f"{Fore.RED}{Style.BRIGHT}Enter the format (csv, json, htm, sql, txt, xml) > {Style.RESET_ALL}"
            )
            if output_format not in FORMATS:
                os.system("clear")
                print(f"{Fore.RED}{Style.BRIGHT} Format invalid!{Style.RESET_ALL}")
                continue
            print("\n")
            SaveOutput(target, output_file, output_format)
        elif choice == "32":
            target_file = input(f"{Fore.RED}{Style.BRIGHT}Enter the targets file path > {Style.RESET_ALL}")
            print("\n")
            ScanFromFile(target_file)
        elif choice == "33":
            print("\n")
            ListPlugins()
        elif choice == "34":
            print("\n")
            ShowVersion()
        elif choice == "35":
            print("\n")
            CheckDatabase()
        elif choice in NIKTO_VALUE_COMMANDS:
            prompt, flag = NIKTO_VALUE_COMMANDS[choice]
            target = input(f"{Fore.RED}{Style.BRIGHT}Enter an host or URL > {Style.RESET_ALL}")
            value = input(f"{Fore.RED}{Style.BRIGHT}{prompt} > {Style.RESET_ALL}")
            if choice == "30" and value not in PLATFORMS:
                os.system("clear")
                print(f"{Fore.RED}{Style.BRIGHT} Platform invalid!{Style.RESET_ALL}")
                continue
            print("\n")
            run_nikto(target, [flag, value])
        elif choice in NIKTO_COMMANDS:
            target = input(f"{Fore.RED}{Style.BRIGHT}Enter an host or URL > {Style.RESET_ALL}")
            print("\n")
            run_nikto(target, NIKTO_COMMANDS[choice])
        else:
            os.system("clear")
            print(f"{Fore.RED}{Style.BRIGHT} Command invalid!{Style.RESET_ALL}")


def InstallNikto():
    return ensure_tool_installed("nikto", "Nikto", "nikto")


def run_nikto(target, arguments):
    if not InstallNikto():
        return False
    return run_tool_command(["nikto", "-h", target, *arguments], "Nikto")


def DefaultScan(targetuser):
    return run_nikto(targetuser, NIKTO_COMMANDS["1"])


def ScanForceSSL(targetuser):
    return run_nikto(targetuser, NIKTO_COMMANDS["2"])


def ScanNoSSL(targetuser):
    return run_nikto(targetuser, NIKTO_COMMANDS["3"])


def ScanFollowRedirects(targetuser):
    return run_nikto(targetuser, NIKTO_COMMANDS["4"])


def ScanVerbose(targetuser):
    return run_nikto(targetuser, NIKTO_COMMANDS["5"])


def ScanNoInteractive(targetuser):
    return run_nikto(targetuser, NIKTO_COMMANDS["6"])


def ScanNo404(targetuser):
    return run_nikto(targetuser, NIKTO_COMMANDS["7"])


def ScanNoLookup(targetuser):
    return run_nikto(targetuser, NIKTO_COMMANDS["8"])


def ScanAllCGIDirs(targetuser):
    return run_nikto(targetuser, NIKTO_COMMANDS["9"])


def ScanInformationDisclosure(targetuser):
    return run_nikto(targetuser, NIKTO_COMMANDS["10"])


def ScanMisconfiguration(targetuser):
    return run_nikto(targetuser, NIKTO_COMMANDS["11"])


def ScanInjection(targetuser):
    return run_nikto(targetuser, NIKTO_COMMANDS["12"])


def ScanSQLInjection(targetuser):
    return run_nikto(targetuser, NIKTO_COMMANDS["13"])


def ScanSoftwareIdentification(targetuser):
    return run_nikto(targetuser, NIKTO_COMMANDS["14"])


def ScanAdminConsoles(targetuser):
    return run_nikto(targetuser, NIKTO_COMMANDS["15"])


def ScanAuthBypass(targetuser):
    return run_nikto(targetuser, NIKTO_COMMANDS["16"])


def ScanPort(targetuser, port):
    return run_nikto(targetuser, ["-port", port])


def ScanCustomTuning(targetuser, tuning):
    return run_nikto(targetuser, ["-Tuning", tuning])


def ScanMaxTime(targetuser, maxtime):
    return run_nikto(targetuser, ["-maxtime", maxtime])


def ScanTimeout(targetuser, seconds):
    return run_nikto(targetuser, ["-timeout", seconds])


def ScanPause(targetuser, seconds):
    return run_nikto(targetuser, ["-Pause", seconds])


def ScanUserAgent(targetuser, useragent):
    return run_nikto(targetuser, ["-useragent", useragent])


def ScanAuthentication(targetuser, credentials):
    return run_nikto(targetuser, ["-id", credentials])


def ScanVhost(targetuser, vhost):
    return run_nikto(targetuser, ["-vhost", vhost])


def ScanRoot(targetuser, root):
    return run_nikto(targetuser, ["-root", root])


def ScanAddHeader(targetuser, header):
    return run_nikto(targetuser, ["-Add-header", header])


def ScanProxy(targetuser, proxy):
    return run_nikto(targetuser, ["-useproxy", proxy])


def ScanPlugins(targetuser, plugins):
    return run_nikto(targetuser, ["-Plugins", plugins])


def ScanEvasion(targetuser, technique):
    return run_nikto(targetuser, ["-evasion", technique])


def ScanPlatform(targetuser, platform):
    return run_nikto(targetuser, ["-Platform", platform])


def SaveOutput(targetuser, output_file, output_format):
    return run_nikto(targetuser, ["-output", output_file, "-Format", output_format])


def ScanFromFile(target_file):
    if not InstallNikto():
        return False
    return run_tool_command(["nikto", "-h", target_file], "Nikto")


def ListPlugins():
    if not InstallNikto():
        return False
    return run_tool_command(["nikto", "-list-plugins"], "Nikto")


def ShowVersion():
    if not InstallNikto():
        return False
    return run_tool_command(["nikto", "-Version"], "Nikto")


def CheckDatabase():
    if not InstallNikto():
        return False
    return run_tool_command(["nikto", "-dbcheck"], "Nikto")
