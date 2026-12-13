"""WPScan menu and commands."""

import os

from colorama import Fore, Style

from tools.command_utils import ensure_tool_installed, format_menu_columns, run_tool_command


# Options that only need a target (--url <target>) plus fixed arguments.
WPSCAN_COMMANDS = {
    "1": [],
    "2": ["-v"],
    "3": ["--no-banner"],
    "4": ["--no-stream"],
    "5": ["--detection-mode", "aggressive"],
    "6": ["--detection-mode", "passive"],
    "7": ["--detection-mode", "mixed"],
    "8": ["--random-user-agent"],
    "9": ["--force"],
    "10": ["--disable-tls-checks"],
    "11": ["--proxy-target-only"],
    "12": ["--stealthy"],
}

# Options that need a target plus one extra value: choice -> (prompt, flag).
WPSCAN_VALUE_COMMANDS = {
    "13": ("Enter the User-Agent", "--user-agent"),
    "14": ("Enter the credentials (login:password)", "--http-auth"),
    "15": ("Enter the WordPress admin credentials (login:application_password)", "--wp-auth"),
    "16": ("Enter the maximum number of threads (e.g. 5)", "--max-threads"),
    "17": ("Enter the throttle between requests in milliseconds", "--throttle"),
    "18": ("Enter the request timeout in seconds", "--request-timeout"),
    "19": ("Enter the connection timeout in seconds", "--connect-timeout"),
    "20": ("Enter the proxy (e.g. http://127.0.0.1:8080)", "--proxy"),
    "21": ("Enter the proxy credentials (login:password)", "--proxy-auth"),
    "22": ("Enter the cookie string (e.g. cookie1=value1; cookie2=value2)", "--cookie-string"),
    "23": ("Enter the cookie jar file path", "--cookie-jar"),
    "24": ("Enter the WPScan API token", "--api-token"),
    "25": ("Enter the wp-content directory (e.g. wp-content)", "--wp-content-dir"),
    "26": ("Enter the plugins directory (e.g. wp-content/plugins)", "--wp-plugins-dir"),
    "28": ("Enter the regexp or string to exclude from responses", "--exclude-content-based"),
    "29": ("Enter the plugin detection mode (mixed, passive, aggressive)", "--plugins-detection"),
    "30": ("Enter the plugin version detection mode (mixed, passive, aggressive)", "--plugins-version-detection"),
    "31": ("Enter the regexp or string of usernames to exclude", "--exclude-usernames"),
    "32": ("Enter the passwords file path", "--passwords"),
    "34": ("Enter the maximum number of passwords per XML-RPC multicall", "--multicall-max-passwords"),
    "35": ("Enter the password attack (wp-login, xmlrpc, xmlrpc-multicall)", "--password-attack"),
    "36": ("Enter the login URI (e.g. /wp-login.php)", "--login-uri"),
    "37": ("Enter the number of passwords to skip in the wordlist", "--wordlist-skip"),
    "38": ("Enter the maximum number of retries", "--max-retries"),
}

DETECTION_MODES = ["mixed", "passive", "aggressive"]
PASSWORD_ATTACKS = ["wp-login", "xmlrpc", "xmlrpc-multicall"]
FORMATS = ["cli-no-colour", "cli-no-color", "jsonl", "cli", "sarif", "json"]

# Options whose value must be one of a fixed list: choice -> (valid values, error message).
WPSCAN_VALIDATORS = {
    "29": (DETECTION_MODES, "Detection mode invalid!"),
    "30": (DETECTION_MODES, "Detection mode invalid!"),
    "35": (PASSWORD_ATTACKS, "Password attack invalid!"),
}

ENUMERATE_CHOICES = (
    "vp (vulnerable plugins), ap (all plugins), p (popular plugins), vt (vulnerable themes), "
    "at (all themes), t (popular themes), tt (timthumbs), cb (config backups), dbe (db exports), "
    "bf (backup folders), u1-5 (user IDs range), m1-15 (media IDs range)"
)


def ChooseWpscan():
    while True:
        menu_options = [
            "[1] Default scan",
            "[2] Scan with verbose output",
            "[3] Scan without the banner",
            "[4] Scan without streaming output",
            "[5] Scan with aggressive detection mode",
            "[6] Scan with passive detection mode",
            "[7] Scan with mixed detection mode",
            "[8] Scan with a random User-Agent",
            "[9] Scan forcing the target check",
            "[10] Scan disabling TLS checks",
            "[11] Scan applying the proxy only to the target",
            "[12] Scan in stealthy mode",
            "[13] Scan with a custom User-Agent",
            "[14] Scan with HTTP basic authentication",
            "[15] Scan with WordPress admin credentials",
            "[16] Scan with a custom number of threads",
            "[17] Scan with a throttle between requests",
            "[18] Scan with a custom request timeout",
            "[19] Scan with a custom connection timeout",
            "[20] Scan through a proxy",
            "[21] Scan through a proxy with authentication",
            "[22] Scan with cookies",
            "[23] Scan with a cookie jar file",
            "[24] Scan with a WPScan API token",
            "[25] Scan with a custom wp-content directory",
            "[26] Scan with a custom plugins directory",
            "[27] Scan enumerating plugins, themes, users or media",
            "[28] Scan excluding responses matching a pattern",
            "[29] Scan with a custom plugin detection mode",
            "[30] Scan with a custom plugin version detection mode",
            "[31] Scan excluding usernames matching a pattern",
            "[32] Scan with a password attack using a wordlist",
            "[33] Scan with a password attack against specific usernames",
            "[34] Scan with a maximum number of passwords per multicall",
            "[35] Scan forcing a specific password attack method",
            "[36] Scan with a custom login URI",
            "[37] Scan skipping the first passwords in the wordlist",
            "[38] Scan with a maximum number of retries",
            "[39] Scan saving the output to a file",
            "[40] Update the vulnerability database",
            "[41] Show the WPScan version",
            "[42] Show the short help",
            "[43] Show the full help",
            "[44] Back to options",
        ]
        print(f"{Fore.WHITE}\n{format_menu_columns(menu_options)}\n{Style.RESET_ALL}")

        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")

        if choice == "44":
            return
        elif choice == "27":
            target = input(f"{Fore.RED}{Style.BRIGHT}Enter an host or URL > {Style.RESET_ALL}")
            print(f"{Fore.WHITE}Choices: {ENUMERATE_CHOICES}{Style.RESET_ALL}")
            value = input(
                f"{Fore.RED}{Style.BRIGHT}Enter the enumeration choices separated by comma "
                f"(empty for default) > {Style.RESET_ALL}"
            )
            print("\n")
            ScanEnumerate(target, value)
        elif choice == "33":
            target = input(f"{Fore.RED}{Style.BRIGHT}Enter an host or URL > {Style.RESET_ALL}")
            usernames = input(
                f"{Fore.RED}{Style.BRIGHT}Enter the usernames (e.g. admin,editor or a file path) > {Style.RESET_ALL}"
            )
            passwords = input(f"{Fore.RED}{Style.BRIGHT}Enter the passwords file path > {Style.RESET_ALL}")
            print("\n")
            ScanUsernames(target, usernames, passwords)
        elif choice == "39":
            target = input(f"{Fore.RED}{Style.BRIGHT}Enter an host or URL > {Style.RESET_ALL}")
            output_file = input(f"{Fore.RED}{Style.BRIGHT}Enter the output file (e.g. out.json) > {Style.RESET_ALL}")
            output_format = input(
                f"{Fore.RED}{Style.BRIGHT}Enter the format (cli-no-colour, cli-no-color, jsonl, cli, "
                f"sarif, json) > {Style.RESET_ALL}"
            )
            if output_format not in FORMATS:
                os.system("clear")
                print(f"{Fore.RED}{Style.BRIGHT} Format invalid!{Style.RESET_ALL}")
                continue
            print("\n")
            SaveOutput(target, output_file, output_format)
        elif choice == "40":
            print("\n")
            UpdateDatabase()
        elif choice == "41":
            print("\n")
            ShowVersion()
        elif choice == "42":
            print("\n")
            ShortHelp()
        elif choice == "43":
            print("\n")
            FullHelp()
        elif choice in WPSCAN_VALUE_COMMANDS:
            prompt, flag = WPSCAN_VALUE_COMMANDS[choice]
            target = input(f"{Fore.RED}{Style.BRIGHT}Enter an host or URL > {Style.RESET_ALL}")
            value = input(f"{Fore.RED}{Style.BRIGHT}{prompt} > {Style.RESET_ALL}")
            if choice in WPSCAN_VALIDATORS:
                valid_values, error_message = WPSCAN_VALIDATORS[choice]
                if value not in valid_values:
                    os.system("clear")
                    print(f"{Fore.RED}{Style.BRIGHT} {error_message}{Style.RESET_ALL}")
                    continue
            print("\n")
            run_wpscan(target, [flag, value])
        elif choice in WPSCAN_COMMANDS:
            target = input(f"{Fore.RED}{Style.BRIGHT}Enter an host or URL > {Style.RESET_ALL}")
            print("\n")
            run_wpscan(target, WPSCAN_COMMANDS[choice])
        else:
            os.system("clear")
            print(f"{Fore.RED}{Style.BRIGHT} Command invalid!{Style.RESET_ALL}")


def InstallWpscan():
    return ensure_tool_installed("wpscan", "WPScan", "wpscan")


def run_wpscan(target, arguments):
    if not InstallWpscan():
        return False
    return run_tool_command(["wpscan", "--url", target, *arguments], "WPScan")


def DefaultScan(targetuser):
    return run_wpscan(targetuser, WPSCAN_COMMANDS["1"])


def ScanVerbose(targetuser):
    return run_wpscan(targetuser, WPSCAN_COMMANDS["2"])


def ScanNoBanner(targetuser):
    return run_wpscan(targetuser, WPSCAN_COMMANDS["3"])


def ScanNoStream(targetuser):
    return run_wpscan(targetuser, WPSCAN_COMMANDS["4"])


def ScanAggressiveDetection(targetuser):
    return run_wpscan(targetuser, WPSCAN_COMMANDS["5"])


def ScanPassiveDetection(targetuser):
    return run_wpscan(targetuser, WPSCAN_COMMANDS["6"])


def ScanMixedDetection(targetuser):
    return run_wpscan(targetuser, WPSCAN_COMMANDS["7"])


def ScanRandomUserAgent(targetuser):
    return run_wpscan(targetuser, WPSCAN_COMMANDS["8"])


def ScanForce(targetuser):
    return run_wpscan(targetuser, WPSCAN_COMMANDS["9"])


def ScanDisableTLSChecks(targetuser):
    return run_wpscan(targetuser, WPSCAN_COMMANDS["10"])


def ScanProxyTargetOnly(targetuser):
    return run_wpscan(targetuser, WPSCAN_COMMANDS["11"])


def ScanStealthy(targetuser):
    return run_wpscan(targetuser, WPSCAN_COMMANDS["12"])


def ScanUserAgent(targetuser, useragent):
    return run_wpscan(targetuser, ["--user-agent", useragent])


def ScanHttpAuth(targetuser, credentials):
    return run_wpscan(targetuser, ["--http-auth", credentials])


def ScanWpAuth(targetuser, credentials):
    return run_wpscan(targetuser, ["--wp-auth", credentials])


def ScanThreads(targetuser, threads):
    return run_wpscan(targetuser, ["--max-threads", threads])


def ScanThrottle(targetuser, milliseconds):
    return run_wpscan(targetuser, ["--throttle", milliseconds])


def ScanRequestTimeout(targetuser, seconds):
    return run_wpscan(targetuser, ["--request-timeout", seconds])


def ScanConnectTimeout(targetuser, seconds):
    return run_wpscan(targetuser, ["--connect-timeout", seconds])


def ScanProxy(targetuser, proxy):
    return run_wpscan(targetuser, ["--proxy", proxy])


def ScanProxyAuth(targetuser, credentials):
    return run_wpscan(targetuser, ["--proxy-auth", credentials])


def ScanCookieString(targetuser, cookies):
    return run_wpscan(targetuser, ["--cookie-string", cookies])


def ScanCookieJar(targetuser, cookie_file):
    return run_wpscan(targetuser, ["--cookie-jar", cookie_file])


def ScanApiToken(targetuser, token):
    return run_wpscan(targetuser, ["--api-token", token])


def ScanWpContentDir(targetuser, directory):
    return run_wpscan(targetuser, ["--wp-content-dir", directory])


def ScanWpPluginsDir(targetuser, directory):
    return run_wpscan(targetuser, ["--wp-plugins-dir", directory])


def ScanEnumerate(targetuser, choices=""):
    arguments = ["-e", choices] if choices else ["-e"]
    return run_wpscan(targetuser, arguments)


def ScanExcludeContentBased(targetuser, pattern):
    return run_wpscan(targetuser, ["--exclude-content-based", pattern])


def ScanPluginsDetection(targetuser, mode):
    return run_wpscan(targetuser, ["--plugins-detection", mode])


def ScanPluginsVersionDetection(targetuser, mode):
    return run_wpscan(targetuser, ["--plugins-version-detection", mode])


def ScanExcludeUsernames(targetuser, pattern):
    return run_wpscan(targetuser, ["--exclude-usernames", pattern])


def ScanPasswords(targetuser, passwords_file):
    return run_wpscan(targetuser, ["--passwords", passwords_file])


def ScanUsernames(targetuser, usernames, passwords_file):
    return run_wpscan(targetuser, ["--usernames", usernames, "--passwords", passwords_file])


def ScanMulticallMaxPasswords(targetuser, max_passwords):
    return run_wpscan(targetuser, ["--multicall-max-passwords", max_passwords])


def ScanPasswordAttack(targetuser, attack):
    return run_wpscan(targetuser, ["--password-attack", attack])


def ScanLoginUri(targetuser, uri):
    return run_wpscan(targetuser, ["--login-uri", uri])


def ScanWordlistSkip(targetuser, count):
    return run_wpscan(targetuser, ["--wordlist-skip", count])


def ScanMaxRetries(targetuser, retries):
    return run_wpscan(targetuser, ["--max-retries", retries])


def SaveOutput(targetuser, output_file, output_format):
    return run_wpscan(targetuser, ["-o", output_file, "-f", output_format])


def UpdateDatabase():
    if not InstallWpscan():
        return False
    return run_tool_command(["wpscan", "--update"], "WPScan")


def ShowVersion():
    if not InstallWpscan():
        return False
    return run_tool_command(["wpscan", "--version"], "WPScan")


def ShortHelp():
    if not InstallWpscan():
        return False
    return run_tool_command(["wpscan", "--help"], "WPScan")


def FullHelp():
    if not InstallWpscan():
        return False
    return run_tool_command(["wpscan", "--hh"], "WPScan")