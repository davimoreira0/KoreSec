"""Gobuster menu and commands."""

import os

from colorama import Fore, Style

from tools.command_utils import ensure_tool_installed, format_menu_columns, run_tool_command


ALL_MODES = ("dir", "vhost", "dns", "fuzz", "tftp", "s3", "gcs")
HTTP_MODES = ("dir", "vhost", "fuzz")  # modes with the common HTTP options
BASIC_HTTP_MODES = ("dir", "vhost", "fuzz", "s3", "gcs")  # modes with the basic HTTP options

# Each mode: (flag used for the target or None, prompt for the target or None).
# s3 and gcs only need a wordlist, so they have no target.
GOBUSTER_MODES = {
    "dir": ("--url", "Enter the URL (e.g. http://target.com)"),
    "vhost": ("--url", "Enter the URL (the IP address is recommended, e.g. http://10.10.10.10)"),
    "dns": ("--domain", "Enter the domain (e.g. example.com)"),
    "fuzz": ("--url", "Enter the URL (FUZZ is replaced by each word, e.g. http://target.com/FUZZ)"),
    "tftp": ("--server", "Enter the TFTP server (e.g. 10.10.10.10 or 10.10.10.10:69)"),
    "s3": (None, None),
    "gcs": (None, None),
}

# Options that only need the mode's target and the wordlist plus fixed arguments:
# choice -> (modes where it applies, arguments).
GOBUSTER_COMMANDS = {
    # dir
    "1": (("dir",), []),
    "6": (("dir",), ["--expanded"]),
    "7": (("dir",), ["--no-status"]),
    "8": (("dir",), ["--hide-length"]),
    "9": (("dir",), ["--add-slash"]),
    "10": (("dir",), ["--discover-backup"]),
    "12": (("dir",), ["--force"]),
    # vhost
    "13": (("vhost",), []),
    "14": (("vhost",), ["--append-domain"]),
    "18": (("vhost",), ["--exclude-hostname-length"]),
    "19": (("vhost",), ["--force"]),
    # dns
    "20": (("dns",), []),
    "21": (("dns",), ["--check-cname"]),
    "23": (("dns",), ["--wildcard"]),
    "24": (("dns",), ["--no-fqdn"]),
    # fuzz
    "27": (("fuzz",), []),
    # tftp
    "31": (("tftp",), []),
    # s3
    "33": (("s3",), []),
    "35": (("s3",), ["--show-files=false"]),
    # gcs
    "36": (("gcs",), []),
    "38": (("gcs",), ["--show-files=false"]),
    # global options (all modes)
    "43": (ALL_MODES, ["--quiet"]),
    "44": (ALL_MODES, ["--no-progress"]),
    "45": (ALL_MODES, ["--no-error"]),
    "48": (ALL_MODES, ["--no-color"]),
    "49": (ALL_MODES, ["--debug"]),
    # common HTTP options (dir, vhost, fuzz)
    "52": (HTTP_MODES, ["--follow-redirect"]),
    "54": (HTTP_MODES, ["--no-canonicalize-headers"]),
    # basic HTTP options (dir, vhost, fuzz, s3, gcs)
    "57": (BASIC_HTTP_MODES, ["--random-agent"]),
    "60": (BASIC_HTTP_MODES, ["--no-tls-validation"]),
    "61": (BASIC_HTTP_MODES, ["--retry"]),
    "65": (BASIC_HTTP_MODES, ["--tls-renegotiation"]),
}

# Options that need the target, the wordlist and extra values:
# choice -> (modes where it applies, [(prompt, flag), ...]).
GOBUSTER_VALUE_COMMANDS = {
    # dir
    "2": (("dir",), [("Enter the positive status codes (e.g. 200,300-400)", "--status-codes")]),
    "3": (("dir",), [("Enter the negative status codes (e.g. 404,500-599)", "--status-codes-blacklist")]),
    "4": (("dir",), [("Enter the extensions (e.g. php,txt,html)", "--extensions")]),
    "5": (("dir",), [("Enter the extensions file path", "--extensions-file")]),
    "11": (("dir",), [("Enter the content lengths to exclude (e.g. 203,300-310)", "--exclude-length")]),
    # vhost
    "15": (("vhost",), [("Enter the content lengths to exclude (e.g. 203,300-310)", "--exclude-length")]),
    "16": (("vhost",), [("Enter the status codes to exclude (e.g. 400,404)", "--exclude-status")]),
    "17": (("vhost",), [("Enter the domain to append (e.g. example.com)", "--domain")]),
    # dns
    "22": (("dns",), [("Enter the DNS timeout (e.g. 1s, 500ms)", "--timeout")]),
    "25": (("dns",), [("Enter the DNS server (e.g. 8.8.8.8 or 8.8.8.8:53)", "--resolver")]),
    "26": (
        ("dns",),
        [
            ("Enter the DNS server (e.g. 8.8.8.8 or 8.8.8.8:53)", "--resolver"),
            ("Enter the protocol (udp or tcp)", "--protocol"),
        ],
    ),
    # fuzz
    "28": (("fuzz",), [("Enter the status codes to exclude (e.g. 404,500-599)", "--exclude-statuscodes")]),
    "29": (("fuzz",), [("Enter the content lengths to exclude (e.g. 203,300-310)", "--exclude-length")]),
    "30": (("fuzz",), [("Enter the request body (e.g. user=FUZZ)", "--body")]),
    # tftp
    "32": (("tftp",), [("Enter the TFTP timeout (e.g. 1s, 500ms)", "--timeout")]),
    # s3
    "34": (("s3",), [("Enter the maximum number of files to list (e.g. 5)", "--max-files")]),
    # gcs
    "37": (("gcs",), [("Enter the maximum number of files to list (e.g. 5)", "--max-files")]),
    # global options (all modes)
    "39": (ALL_MODES, [("Enter the delay between requests (e.g. 1500ms)", "--delay")]),
    "40": (ALL_MODES, [("Enter the number of threads (e.g. 10)", "--threads")]),
    "41": (ALL_MODES, [("Enter the position of the wordlist to resume from", "--wordlist-offset")]),
    "42": (ALL_MODES, [("Enter the output file (e.g. out.txt)", "--output")]),
    "46": (ALL_MODES, [("Enter the patterns file path", "--pattern")]),
    "47": (ALL_MODES, [("Enter the discover patterns file path", "--discover-pattern")]),
    # common HTTP options (dir, vhost, fuzz)
    "50": (HTTP_MODES, [("Enter the cookies (e.g. name=value; name2=value2)", "--cookies")]),
    "51": (
        HTTP_MODES,
        [
            ("Enter the username", "--username"),
            ("Enter the password", "--password"),
        ],
    ),
    "53": (HTTP_MODES, [("Enter the header (e.g. 'X-Test: 1')", "--headers")]),
    "55": (HTTP_MODES, [("Enter the HTTP method (e.g. GET, POST, HEAD)", "--method")]),
    # basic HTTP options (dir, vhost, fuzz, s3, gcs)
    "56": (BASIC_HTTP_MODES, [("Enter the User-Agent", "--useragent")]),
    "58": (BASIC_HTTP_MODES, [("Enter the proxy (e.g. http://127.0.0.1:8080 or socks5://127.0.0.1:9050)", "--proxy")]),
    "59": (BASIC_HTTP_MODES, [("Enter the HTTP timeout (e.g. 10s, 500ms)", "--timeout")]),
    "62": (BASIC_HTTP_MODES, [("Enter the number of retry attempts (e.g. 3)", "--retry-attempts")]),
    "63": (
        BASIC_HTTP_MODES,
        [
            ("Enter the client certificate in PEM format", "--client-cert-pem"),
            ("Enter the client certificate private key (no password)", "--client-cert-pem-key"),
        ],
    ),
    "64": (
        BASIC_HTTP_MODES,
        [
            ("Enter the client certificate in P12 format", "--client-cert-p12"),
            ("Enter the P12 file password", "--client-cert-p12-password"),
        ],
    ),
    "66": (BASIC_HTTP_MODES, [("Enter the network interface (e.g. eth0)", "--interface")]),
    "67": (BASIC_HTTP_MODES, [("Enter the local IP address", "--local-ip")]),
}

PROTOCOLS = ["udp", "tcp"]

# Options whose value must be one of a fixed list: flag -> (valid values, error message).
GOBUSTER_VALIDATORS = {
    "--protocol": (PROTOCOLS, "Protocol invalid!"),
}

# Flags that Gobuster only accepts together with another one: flag -> extra arguments.
# - dir fails if --status-codes is used while the default blacklist (404) is still set.
# - --retry-attempts has no effect without --retry.
GOBUSTER_COMPANIONS = {
    "--status-codes": ["--status-codes-blacklist="],
    "--retry-attempts": ["--retry"],
}

# Duration flags: a bare number is read as seconds (Gobuster needs a unit, e.g. 10s).
DURATION_FLAGS = ["--delay", "--timeout"]


def AskMode(modes):
    if len(modes) == 1:
        return modes[0]
    mode = input(f"{Fore.RED}{Style.BRIGHT}Enter the mode ({', '.join(modes)}) > {Style.RESET_ALL}")
    if mode not in modes:
        os.system("clear")
        print(f"{Fore.RED}{Style.BRIGHT} Mode invalid!{Style.RESET_ALL}")
        return None
    return mode


def BuildArguments(values, fixed_arguments=()):
    arguments = list(fixed_arguments)
    for flag, value in values:
        if flag in DURATION_FLAGS and value.isdigit():
            value += "s"
        arguments += [flag, value]
        arguments += GOBUSTER_COMPANIONS.get(flag, [])
    return arguments


def AskScanOptions(choice):
    """Ask everything the menu choice needs. Returns (mode, target, wordlist, arguments) or None."""
    if choice in GOBUSTER_COMMANDS:
        modes, fixed_arguments = GOBUSTER_COMMANDS[choice]
        prompts = []
    else:
        modes, prompts = GOBUSTER_VALUE_COMMANDS[choice]
        fixed_arguments = []

    mode = AskMode(modes)
    if mode is None:
        return None

    _, target_prompt = GOBUSTER_MODES[mode]
    target = ""
    if target_prompt:
        target = input(f"{Fore.RED}{Style.BRIGHT}{target_prompt} > {Style.RESET_ALL}")
    wordlist = input(
        f"{Fore.RED}{Style.BRIGHT}Enter the wordlist path (e.g. /usr/share/wordlists/dirb/common.txt) > "
        f"{Style.RESET_ALL}"
    )

    values = []
    for prompt, flag in prompts:
        value = input(f"{Fore.RED}{Style.BRIGHT}{prompt} > {Style.RESET_ALL}")
        if flag in GOBUSTER_VALIDATORS:
            valid_values, error_message = GOBUSTER_VALIDATORS[flag]
            if value not in valid_values:
                os.system("clear")
                print(f"{Fore.RED}{Style.BRIGHT} {error_message}{Style.RESET_ALL}")
                return None
        values.append((flag, value))

    return mode, target, wordlist, BuildArguments(values, fixed_arguments)


def ChooseGobuster():
    while True:
        menu_options = [
            "[1] Directory scan",
            "[2] Directory scan with positive status codes",
            "[3] Directory scan with negative status codes",
            "[4] Directory scan with file extensions",
            "[5] Directory scan with an extensions file",
            "[6] Directory scan printing the full URLs",
            "[7] Directory scan without status codes",
            "[8] Directory scan hiding the body length",
            "[9] Directory scan appending a slash to each request",
            "[10] Directory scan discovering backup files",
            "[11] Directory scan excluding content lengths",
            "[12] Directory scan forcing it when the prechecks fail",
            "[13] Virtual host scan",
            "[14] Virtual host scan appending the domain to the words",
            "[15] Virtual host scan excluding content lengths",
            "[16] Virtual host scan excluding status codes",
            "[17] Virtual host scan with a custom domain",
            "[18] Virtual host scan adjusting the length to the hostname",
            "[19] Virtual host scan forcing the execution",
            "[20] DNS subdomain scan",
            "[21] DNS subdomain scan also checking CNAME records",
            "[22] DNS subdomain scan with a custom timeout",
            "[23] DNS subdomain scan continuing on wildcard",
            "[24] DNS subdomain scan without the trailing dot",
            "[25] DNS subdomain scan with a custom DNS server",
            "[26] DNS subdomain scan with a DNS server and protocol",
            "[27] Fuzzing scan",
            "[28] Fuzzing scan excluding status codes",
            "[29] Fuzzing scan excluding content lengths",
            "[30] Fuzzing scan with a request body",
            "[31] TFTP scan",
            "[32] TFTP scan with a custom timeout",
            "[33] AWS S3 bucket scan",
            "[34] AWS S3 bucket scan with a maximum of listed files",
            "[35] AWS S3 bucket scan without showing files",
            "[36] Google Cloud bucket scan",
            "[37] Google Cloud bucket scan with a maximum of listed files",
            "[38] Google Cloud bucket scan without showing files",
            "[39] Scan with a delay between requests",
            "[40] Scan with a custom number of threads",
            "[41] Scan resuming from a wordlist position",
            "[42] Scan saving the output to a file",
            "[43] Scan in quiet mode",
            "[44] Scan without displaying progress",
            "[45] Scan without displaying errors",
            "[46] Scan with a replacement patterns file",
            "[47] Scan with a discover patterns file",
            "[48] Scan without colors",
            "[49] Scan with debug output",
            "[50] Scan with cookies",
            "[51] Scan with HTTP basic authentication",
            "[52] Scan following redirects",
            "[53] Scan adding a custom HTTP header",
            "[54] Scan without canonicalizing header names",
            "[55] Scan with a custom HTTP method",
            "[56] Scan with a custom User-Agent",
            "[57] Scan with a random User-Agent",
            "[58] Scan through a proxy",
            "[59] Scan with a custom HTTP timeout",
            "[60] Scan skipping TLS certificate verification",
            "[61] Scan retrying on request timeout",
            "[62] Scan with a custom number of retry attempts",
            "[63] Scan with a TLS client certificate (PEM)",
            "[64] Scan with a TLS client certificate (P12)",
            "[65] Scan with TLS renegotiation",
            "[66] Scan using a network interface",
            "[67] Scan using a local IP address",
            "[68] Show the help of a mode",
            "[69] Show the Gobuster version",
            "[70] Show the Gobuster help",
            "[71] Back to options",
        ]
        print(f"{Fore.WHITE}\n{format_menu_columns(menu_options)}\n{Style.RESET_ALL}")

        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")

        if choice == "71":
            return
        elif choice == "68":
            mode = AskMode(ALL_MODES)
            if mode is None:
                continue
            print("\n")
            ShowModeHelp(mode)
        elif choice == "69":
            print("\n")
            ShowVersion()
        elif choice == "70":
            print("\n")
            ShowHelp()
        elif choice in GOBUSTER_COMMANDS or choice in GOBUSTER_VALUE_COMMANDS:
            scan_options = AskScanOptions(choice)
            if scan_options is None:
                continue
            mode, target, wordlist, arguments = scan_options
            print("\n")
            run_gobuster(mode, target, wordlist, arguments)
        else:
            os.system("clear")
            print(f"{Fore.RED}{Style.BRIGHT} Command invalid!{Style.RESET_ALL}")


def InstallGobuster():
    return ensure_tool_installed("gobuster", "Gobuster", "gobuster")


def run_gobuster(mode, target, wordlist, arguments):
    if not InstallGobuster():
        return False
    # Gobuster takes the mode first and every option after it.
    command = ["gobuster", mode]
    target_flag, _ = GOBUSTER_MODES[mode]
    if target_flag:
        command += [target_flag, target]
    command += ["--wordlist", wordlist, *arguments]
    return run_tool_command(command, "Gobuster")


def DirScan(targetuser, wordlist, arguments=()):
    return run_gobuster("dir", targetuser, wordlist, list(arguments))


def VhostScan(targetuser, wordlist, arguments=()):
    return run_gobuster("vhost", targetuser, wordlist, list(arguments))


def DnsScan(targetuser, wordlist, arguments=()):
    return run_gobuster("dns", targetuser, wordlist, list(arguments))


def FuzzScan(targetuser, wordlist, arguments=()):
    return run_gobuster("fuzz", targetuser, wordlist, list(arguments))


def TftpScan(targetuser, wordlist, arguments=()):
    return run_gobuster("tftp", targetuser, wordlist, list(arguments))


def S3Scan(wordlist, arguments=()):
    return run_gobuster("s3", "", wordlist, list(arguments))


def GcsScan(wordlist, arguments=()):
    return run_gobuster("gcs", "", wordlist, list(arguments))


def ShowModeHelp(mode):
    if not InstallGobuster():
        return False
    return run_tool_command(["gobuster", mode, "--help"], "Gobuster")


def ShowVersion():
    if not InstallGobuster():
        return False
    return run_tool_command(["gobuster", "--version"], "Gobuster")


def ShowHelp():
    if not InstallGobuster():
        return False
    return run_tool_command(["gobuster", "--help"], "Gobuster")