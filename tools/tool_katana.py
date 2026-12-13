"""Katana menu and commands."""

import os

from colorama import Fore, Style

from tools.command_utils import ensure_tool_installed, format_menu_columns, run_tool_command


# Options that only need a URL (-u <url>) plus fixed arguments.
KATANA_COMMANDS = {
    "1": [],
    "2": ["-d", "5"],
    "3": ["-jc"],
    "4": ["-kf", "all"],
    "5": ["-hl"],
    "6": ["-td"],
    "7": ["-fx", "-jsonl"],
    "8": ["-do"],
    "9": ["-ns"],
    "10": ["-silent"],
    "11": ["-jsonl"],
    "12": ["-ef", "png,jpg,jpeg,gif,svg,css,woff,woff2,ico"],
    "13": ["-s", "breadth-first"],
    "14": ["-rl", "10", "-c", "5"],
}


def ChooseKatana():
    while True:
        menu_options = [
            "[1] Default crawl",
            "[2] Crawl with depth 5",
            "[3] Crawl and parse endpoints in JavaScript files",
            "[4] Crawl known files (robots.txt and sitemap.xml)",
            "[5] Headless crawl (uses a browser)",
            "[6] Crawl with technology detection",
            "[7] Crawl extracting forms and inputs (JSONL)",
            "[8] Crawl displaying the external (out of scope) endpoints",
            "[9] Crawl without scope restrictions",
            "[10] Crawl showing only the URLs",
            "[11] Crawl with JSONL output",
            "[12] Crawl ignoring static files (images, css, fonts)",
            "[13] Crawl using breadth-first strategy",
            "[14] Crawl limited to 10 requests per second",
            "[15] Crawl with a custom depth",
            "[16] Crawl showing only specific extensions",
            "[17] Crawl with a custom header or cookie",
            "[18] Crawl through a proxy",
            "[19] Crawl with a maximum duration",
            "[20] Save the output to a file",
            "[21] Crawl multiple URLs from a file",
            "[22] Back to options",
        ]
        print(f"{Fore.WHITE}\n{format_menu_columns(menu_options)}\n{Style.RESET_ALL}")

        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")

        if choice == "22":
            return
        elif choice == "15":
            url = input(f"{Fore.RED}{Style.BRIGHT}Enter an URL > {Style.RESET_ALL}")
            depth = input(f"{Fore.RED}{Style.BRIGHT}Enter the depth (e.g. 3) > {Style.RESET_ALL}")
            print("\n")
            CrawlCustomDepth(url, depth)
        elif choice == "16":
            url = input(f"{Fore.RED}{Style.BRIGHT}Enter an URL > {Style.RESET_ALL}")
            extensions = input(
                f"{Fore.RED}{Style.BRIGHT}Enter the extensions separated by comma (e.g. php,js,html) > {Style.RESET_ALL}"
            )
            print("\n")
            CrawlMatchExtensions(url, extensions)
        elif choice == "17":
            url = input(f"{Fore.RED}{Style.BRIGHT}Enter an URL > {Style.RESET_ALL}")
            header = input(
                f"{Fore.RED}{Style.BRIGHT}Enter the header (e.g. Cookie: session=abc) > {Style.RESET_ALL}"
            )
            print("\n")
            CrawlCustomHeader(url, header)
        elif choice == "18":
            url = input(f"{Fore.RED}{Style.BRIGHT}Enter an URL > {Style.RESET_ALL}")
            proxy = input(
                f"{Fore.RED}{Style.BRIGHT}Enter the proxy (e.g. http://127.0.0.1:8080) > {Style.RESET_ALL}"
            )
            print("\n")
            CrawlWithProxy(url, proxy)
        elif choice == "19":
            url = input(f"{Fore.RED}{Style.BRIGHT}Enter an URL > {Style.RESET_ALL}")
            duration = input(
                f"{Fore.RED}{Style.BRIGHT}Enter the duration (e.g. 30s, 5m, 1h) > {Style.RESET_ALL}"
            )
            print("\n")
            CrawlWithDuration(url, duration)
        elif choice == "20":
            url = input(f"{Fore.RED}{Style.BRIGHT}Enter an URL > {Style.RESET_ALL}")
            output_file = input(f"{Fore.RED}{Style.BRIGHT}Enter the output file (e.g. out.txt) > {Style.RESET_ALL}")
            print("\n")
            SaveOutput(url, output_file)
        elif choice == "21":
            url_file = input(f"{Fore.RED}{Style.BRIGHT}Enter the URLs file path > {Style.RESET_ALL}")
            print("\n")
            CrawlFromFile(url_file)
        elif choice in KATANA_COMMANDS:
            url = input(f"{Fore.RED}{Style.BRIGHT}Enter an URL > {Style.RESET_ALL}")
            print("\n")
            run_katana(url, KATANA_COMMANDS[choice])
        else:
            os.system("clear")
            print(f"{Fore.RED}{Style.BRIGHT} Command invalid!{Style.RESET_ALL}")


def InstallKatana():
    return ensure_tool_installed("katana", "Katana", "katana")


def run_katana(url, arguments):
    if not InstallKatana():
        return False
    return run_tool_command(["katana", "-u", url, *arguments], "Katana")


def DefaultCrawl(urluser):
    return run_katana(urluser, KATANA_COMMANDS["1"])


def CrawlDepth5(urluser):
    return run_katana(urluser, KATANA_COMMANDS["2"])


def CrawlJavaScript(urluser):
    return run_katana(urluser, KATANA_COMMANDS["3"])


def CrawlKnownFiles(urluser):
    return run_katana(urluser, KATANA_COMMANDS["4"])


def CrawlHeadless(urluser):
    return run_katana(urluser, KATANA_COMMANDS["5"])


def CrawlTechDetect(urluser):
    return run_katana(urluser, KATANA_COMMANDS["6"])


def CrawlFormExtraction(urluser):
    return run_katana(urluser, KATANA_COMMANDS["7"])


def CrawlDisplayOutScope(urluser):
    return run_katana(urluser, KATANA_COMMANDS["8"])


def CrawlNoScope(urluser):
    return run_katana(urluser, KATANA_COMMANDS["9"])


def CrawlSilent(urluser):
    return run_katana(urluser, KATANA_COMMANDS["10"])


def CrawlJSONL(urluser):
    return run_katana(urluser, KATANA_COMMANDS["11"])


def CrawlIgnoreStaticFiles(urluser):
    return run_katana(urluser, KATANA_COMMANDS["12"])


def CrawlBreadthFirst(urluser):
    return run_katana(urluser, KATANA_COMMANDS["13"])


def CrawlRateLimited(urluser):
    return run_katana(urluser, KATANA_COMMANDS["14"])


def CrawlCustomDepth(urluser, depth):
    return run_katana(urluser, ["-d", depth])


def CrawlMatchExtensions(urluser, extensions):
    return run_katana(urluser, ["-em", extensions])


def CrawlCustomHeader(urluser, header):
    return run_katana(urluser, ["-H", header])


def CrawlWithProxy(urluser, proxy):
    return run_katana(urluser, ["-proxy", proxy])


def CrawlWithDuration(urluser, duration):
    return run_katana(urluser, ["-ct", duration])


def SaveOutput(urluser, output_file):
    return run_katana(urluser, ["-o", output_file])


def CrawlFromFile(url_file):
    if not InstallKatana():
        return False
    return run_tool_command(["katana", "-list", url_file], "Katana")
