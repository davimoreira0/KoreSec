"""WhatWeb menu and commands."""

import os

from colorama import Fore, Style

from tools.command_utils import ensure_tool_installed, format_menu_columns, run_tool_command


# Options that only need a target plus fixed arguments.
WHATWEB_COMMANDS = {
    "1": [],
    "2": ["-a", "1"],
    "3": ["-a", "3"],
    "4": ["-a", "4"],
    "5": ["-v"],
    "6": ["-v", "-v"],
    "7": ["--follow-redirect=never"],
    "8": ["--follow-redirect=http-only"],
    "9": ["--follow-redirect=meta-only"],
    "10": ["--follow-redirect=same-site"],
    "11": ["--follow-redirect=always"],
    "12": ["--no-cookies"],
    "13": ["--quiet"],
    "14": ["--no-errors"],
    "15": ["--colour=always"],
    "16": ["--colour=never"],
    "17": ["--output-sync"],
}

# Options that need a target plus one extra value: choice -> (prompt, flag).
WHATWEB_VALUE_COMMANDS = {
    "18": ("Enter the aggression level (1, 3 or 4)", "-a"),
    "19": ("Enter the User-Agent", "--user-agent"),
    "20": ("Enter the header (e.g. 'Foo:Bar')", "--header"),
    "21": ("Enter when to follow redirects (never, http-only, meta-only, same-site, always)", "--follow-redirect"),
    "22": ("Enter the maximum number of redirects", "--max-redirects"),
    "23": ("Enter the credentials (user:password)", "--user"),
    "24": ("Enter the cookies (e.g. 'name=value; name2=value2')", "--cookie"),
    "25": ("Enter the cookie jar file", "--cookie-jar"),
    "26": ("Enter the proxy (hostname[:port])", "--proxy"),
    "27": ("Enter the proxy credentials (user:password)", "--proxy-user"),
    "28": ("Enter the plugins separated by comma (e.g. title,md5,+/tmp/foo.rb)", "--plugins"),
    "29": ("Enter the string or regular expression to search (e.g. hello or /he[l]*o/)", "--grep"),
    "30": ("Enter the custom plugin definition (e.g. :text=>'powered by abc')", "--custom-plugin"),
    "31": ("Enter the number of threads (e.g. 25)", "--max-threads"),
    "32": ("Enter the open timeout in seconds", "--open-timeout"),
    "33": ("Enter the read timeout in seconds", "--read-timeout"),
    "34": ("Enter the wait between connections in seconds", "--wait"),
    "35": ("Enter the URL prefix (e.g. https://)", "--url-prefix"),
    "36": ("Enter the URL suffix (e.g. /robots.txt)", "--url-suffix"),
    "37": ("Enter the URL pattern (e.g. example.com/%insert%/robots.txt)", "--url-pattern"),
}

AGGRESSION_LEVELS = ["1", "3", "4"]
REDIRECT_MODES = ["never", "http-only", "meta-only", "same-site", "always"]

# Options whose value must be one of a fixed list: choice -> (valid values, error message).
WHATWEB_VALIDATORS = {
    "18": (AGGRESSION_LEVELS, "Aggression level invalid!"),
    "21": (REDIRECT_MODES, "Redirect mode invalid!"),
}

# Log formats: format name -> WhatWeb flag.
LOG_FORMATS = {
    "brief": "--log-brief",
    "verbose": "--log-verbose",
    "errors": "--log-errors",
    "xml": "--log-xml",
    "json": "--log-json",
    "sql": "--log-sql",
    "json-verbose": "--log-json-verbose",
    "magictree": "--log-magictree",
    "object": "--log-object",
}
FORMATS = list(LOG_FORMATS)


def ChooseWhatweb():
    while True:
        menu_options = [
            "[1] Default scan",
            "[2] Scan with stealthy aggression (level 1)",
            "[3] Scan with aggressive aggression (level 3)",
            "[4] Scan with heavy aggression (level 4)",
            "[5] Scan with verbose output",
            "[6] Scan with debug output",
            "[7] Scan never following redirects",
            "[8] Scan following HTTP redirects only",
            "[9] Scan following meta redirects only",
            "[10] Scan following same-site redirects only",
            "[11] Scan always following redirects",
            "[12] Scan without cookies",
            "[13] Scan without brief logging",
            "[14] Scan suppressing error messages",
            "[15] Scan forcing colored output",
            "[16] Scan disabling colored output",
            "[17] Scan forcing immediate output flushing",
            "[18] Scan with a custom aggression level",
            "[19] Scan with a custom User-Agent",
            "[20] Scan adding a custom HTTP header",
            "[21] Scan choosing when to follow redirects",
            "[22] Scan with a maximum number of redirects",
            "[23] Scan with HTTP basic authentication",
            "[24] Scan with cookies",
            "[25] Scan with a cookie jar file",
            "[26] Scan through a proxy",
            "[27] Scan through a proxy with authentication",
            "[28] Scan running specific plugins",
            "[29] Scan showing only results that match a string",
            "[30] Scan with a custom plugin",
            "[31] Scan with a custom number of threads",
            "[32] Scan with a custom open timeout",
            "[33] Scan with a custom read timeout",
            "[34] Scan with a wait between connections",
            "[35] Scan adding a prefix to the target URLs",
            "[36] Scan adding a suffix to the target URLs",
            "[37] Scan inserting the target into a URL pattern",
            "[38] Scan saving the output to a file",
            "[39] Scan multiple targets from a file",
            "[40] List the available plugins",
            "[41] Show detailed information about the plugins",
            "[42] Search the plugins by keyword",
            "[43] List Google dorks for a plugin",
            "[44] Show the WhatWeb version",
            "[45] Show the short help",
            "[46] Show the complete help",
            "[47] Back to options",
        ]
        print(f"{Fore.WHITE}\n{format_menu_columns(menu_options)}\n{Style.RESET_ALL}")

        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")

        if choice == "47":
            return
        elif choice == "38":
            target = input(f"{Fore.RED}{Style.BRIGHT}Enter an host or URL > {Style.RESET_ALL}")
            output_file = input(f"{Fore.RED}{Style.BRIGHT}Enter the output file (e.g. out.json) > {Style.RESET_ALL}")
            output_format = input(
                f"{Fore.RED}{Style.BRIGHT}Enter the format (brief, verbose, errors, xml, json, sql, "
                f"json-verbose, magictree, object) > {Style.RESET_ALL}"
            )
            if output_format not in FORMATS:
                os.system("clear")
                print(f"{Fore.RED}{Style.BRIGHT} Format invalid!{Style.RESET_ALL}")
                continue
            print("\n")
            SaveOutput(target, output_file, output_format)
        elif choice == "39":
            target_file = input(f"{Fore.RED}{Style.BRIGHT}Enter the targets file path > {Style.RESET_ALL}")
            print("\n")
            ScanFromFile(target_file)
        elif choice == "40":
            print("\n")
            ListPlugins()
        elif choice == "41":
            search = input(
                f"{Fore.RED}{Style.BRIGHT}Enter the keywords separated by comma (empty for all) > {Style.RESET_ALL}"
            )
            print("\n")
            InfoPlugins(search)
        elif choice == "42":
            keyword = input(f"{Fore.RED}{Style.BRIGHT}Enter the keyword > {Style.RESET_ALL}")
            print("\n")
            SearchPlugins(keyword)
        elif choice == "43":
            plugin = input(f"{Fore.RED}{Style.BRIGHT}Enter the plugin name > {Style.RESET_ALL}")
            print("\n")
            ListDorks(plugin)
        elif choice == "44":
            print("\n")
            ShowVersion()
        elif choice == "45":
            print("\n")
            ShortHelp()
        elif choice == "46":
            print("\n")
            FullHelp()
        elif choice in WHATWEB_VALUE_COMMANDS:
            prompt, flag = WHATWEB_VALUE_COMMANDS[choice]
            target = input(f"{Fore.RED}{Style.BRIGHT}Enter an host or URL > {Style.RESET_ALL}")
            value = input(f"{Fore.RED}{Style.BRIGHT}{prompt} > {Style.RESET_ALL}")
            if choice in WHATWEB_VALIDATORS:
                valid_values, error_message = WHATWEB_VALIDATORS[choice]
                if value not in valid_values:
                    os.system("clear")
                    print(f"{Fore.RED}{Style.BRIGHT} {error_message}{Style.RESET_ALL}")
                    continue
            print("\n")
            run_whatweb(target, [flag, value])
        elif choice in WHATWEB_COMMANDS:
            target = input(f"{Fore.RED}{Style.BRIGHT}Enter an host or URL > {Style.RESET_ALL}")
            print("\n")
            run_whatweb(target, WHATWEB_COMMANDS[choice])
        else:
            os.system("clear")
            print(f"{Fore.RED}{Style.BRIGHT} Command invalid!{Style.RESET_ALL}")


def InstallWhatweb():
    return ensure_tool_installed("whatweb", "WhatWeb", "whatweb")


def run_whatweb(target, arguments):
    if not InstallWhatweb():
        return False
    # WhatWeb receives the options first and the target at the end.
    return run_tool_command(["whatweb", *arguments, target], "WhatWeb")


def DefaultScan(targetuser):
    return run_whatweb(targetuser, WHATWEB_COMMANDS["1"])


def ScanStealthy(targetuser):
    return run_whatweb(targetuser, WHATWEB_COMMANDS["2"])


def ScanAggressive(targetuser):
    return run_whatweb(targetuser, WHATWEB_COMMANDS["3"])


def ScanHeavy(targetuser):
    return run_whatweb(targetuser, WHATWEB_COMMANDS["4"])


def ScanVerbose(targetuser):
    return run_whatweb(targetuser, WHATWEB_COMMANDS["5"])


def ScanDebug(targetuser):
    return run_whatweb(targetuser, WHATWEB_COMMANDS["6"])


def ScanNeverFollowRedirects(targetuser):
    return run_whatweb(targetuser, WHATWEB_COMMANDS["7"])


def ScanFollowHTTPRedirects(targetuser):
    return run_whatweb(targetuser, WHATWEB_COMMANDS["8"])


def ScanFollowMetaRedirects(targetuser):
    return run_whatweb(targetuser, WHATWEB_COMMANDS["9"])


def ScanFollowSameSiteRedirects(targetuser):
    return run_whatweb(targetuser, WHATWEB_COMMANDS["10"])


def ScanAlwaysFollowRedirects(targetuser):
    return run_whatweb(targetuser, WHATWEB_COMMANDS["11"])


def ScanNoCookies(targetuser):
    return run_whatweb(targetuser, WHATWEB_COMMANDS["12"])


def ScanQuiet(targetuser):
    return run_whatweb(targetuser, WHATWEB_COMMANDS["13"])


def ScanNoErrors(targetuser):
    return run_whatweb(targetuser, WHATWEB_COMMANDS["14"])


def ScanColourAlways(targetuser):
    return run_whatweb(targetuser, WHATWEB_COMMANDS["15"])


def ScanColourNever(targetuser):
    return run_whatweb(targetuser, WHATWEB_COMMANDS["16"])


def ScanOutputSync(targetuser):
    return run_whatweb(targetuser, WHATWEB_COMMANDS["17"])


def ScanAggression(targetuser, level):
    return run_whatweb(targetuser, ["-a", level])


def ScanUserAgent(targetuser, useragent):
    return run_whatweb(targetuser, ["--user-agent", useragent])


def ScanAddHeader(targetuser, header):
    return run_whatweb(targetuser, ["--header", header])


def ScanFollowRedirect(targetuser, mode):
    return run_whatweb(targetuser, ["--follow-redirect", mode])


def ScanMaxRedirects(targetuser, number):
    return run_whatweb(targetuser, ["--max-redirects", number])


def ScanAuthentication(targetuser, credentials):
    return run_whatweb(targetuser, ["--user", credentials])


def ScanCookies(targetuser, cookies):
    return run_whatweb(targetuser, ["--cookie", cookies])


def ScanCookieJar(targetuser, cookie_file):
    return run_whatweb(targetuser, ["--cookie-jar", cookie_file])


def ScanProxy(targetuser, proxy):
    return run_whatweb(targetuser, ["--proxy", proxy])


def ScanProxyUser(targetuser, credentials):
    return run_whatweb(targetuser, ["--proxy-user", credentials])


def ScanPlugins(targetuser, plugins):
    return run_whatweb(targetuser, ["--plugins", plugins])


def ScanGrep(targetuser, pattern):
    return run_whatweb(targetuser, ["--grep", pattern])


def ScanCustomPlugin(targetuser, definition):
    return run_whatweb(targetuser, ["--custom-plugin", definition])


def ScanThreads(targetuser, threads):
    return run_whatweb(targetuser, ["--max-threads", threads])


def ScanOpenTimeout(targetuser, seconds):
    return run_whatweb(targetuser, ["--open-timeout", seconds])


def ScanReadTimeout(targetuser, seconds):
    return run_whatweb(targetuser, ["--read-timeout", seconds])


def ScanWait(targetuser, seconds):
    return run_whatweb(targetuser, ["--wait", seconds])


def ScanUrlPrefix(targetuser, prefix):
    return run_whatweb(targetuser, ["--url-prefix", prefix])


def ScanUrlSuffix(targetuser, suffix):
    return run_whatweb(targetuser, ["--url-suffix", suffix])


def ScanUrlPattern(targetuser, pattern):
    return run_whatweb(targetuser, ["--url-pattern", pattern])


def SaveOutput(targetuser, output_file, output_format):
    return run_whatweb(targetuser, [LOG_FORMATS[output_format], output_file])


def ScanFromFile(target_file):
    if not InstallWhatweb():
        return False
    return run_tool_command(["whatweb", "--input-file", target_file], "WhatWeb")


def ListPlugins():
    if not InstallWhatweb():
        return False
    return run_tool_command(["whatweb", "--list-plugins"], "WhatWeb")


def InfoPlugins(search=""):
    if not InstallWhatweb():
        return False
    # --info-plugins takes an optional value, so it must be attached with "=".
    argument = f"--info-plugins={search}" if search else "--info-plugins"
    return run_tool_command(["whatweb", argument], "WhatWeb")


def SearchPlugins(keyword):
    if not InstallWhatweb():
        return False
    return run_tool_command(["whatweb", "--search-plugins", keyword], "WhatWeb")


def ListDorks(plugin):
    if not InstallWhatweb():
        return False
    return run_tool_command(["whatweb", "--dorks", plugin], "WhatWeb")


def ShowVersion():
    if not InstallWhatweb():
        return False
    return run_tool_command(["whatweb", "--version"], "WhatWeb")


def ShortHelp():
    if not InstallWhatweb():
        return False
    return run_tool_command(["whatweb", "--short-help"], "WhatWeb")


def FullHelp():
    if not InstallWhatweb():
        return False
    return run_tool_command(["whatweb", "--help"], "WhatWeb")