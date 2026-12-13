"""theHarvester menu and commands."""

import os

from colorama import Fore, Style

from tools.command_utils import ensure_tool_installed, format_menu_columns, run_tool_command


# Sources accepted by -b (comma separated). "all" queries every source.
SOURCES = [
    "baidu", "bevigil", "bitbucket", "brave", "bufferoverun", "builtwith", "censys",
    "certspotter", "chaos", "commoncrawl", "criminalip", "crtsh", "dehashed",
    "dnsdumpster", "duckduckgo", "dymo", "fofa", "fullhunt", "github-code", "gitlab",
    "hackertarget", "haveibeenpwned", "hudsonrock", "hunter", "hunterhow", "intelx",
    "leakix", "leaklookup", "mojeek", "netlas", "onyphe", "otx", "pentesttools",
    "projectdiscovery", "rapiddns", "robtex", "rocketreach", "securityscorecard",
    "securityTrails", "sherlockeye", "shodan", "shodanInternetDB", "subdomaincenter",
    "subdomainfinderc99", "thc", "threatcrowd", "tomba", "urlscan", "venacus",
    "virustotal", "waybackarchive", "whoisxml", "windvane", "yahoo", "zoomeye",
]

# Free sources that normally work without an API key.
DEFAULT_SOURCES = "crtsh,rapiddns,hackertarget,otx,urlscan,subdomaincenter"


# Options that only need a domain plus fixed arguments: choice -> (label, arguments).
THEHARVESTER_COMMANDS = {
    "1": ("Default search (free sources, no API key needed)", ["-b", DEFAULT_SOURCES]),
    "2": ("Search using all sources (slow, many need an API key)", ["-b", "all"]),
    "3": ("Search certificate transparency logs (crtsh)", ["-b", "crtsh"]),
    "4": ("Search passive DNS sources", ["-b", "rapiddns,hackertarget,otx,threatcrowd"]),
    "5": ("Search search engines (duckduckgo, yahoo, baidu)", ["-b", "duckduckgo,yahoo,baidu"]),
    "6": ("Search web archives (waybackarchive, commoncrawl)", ["-b", "waybackarchive,commoncrawl"]),
    "7": ("Search code repositories (github-code, gitlab, bitbucket)", ["-b", "github-code,gitlab,bitbucket"]),
    "8": ("Default search limited to 100 results", ["-b", DEFAULT_SOURCES, "-l", "100"]),
    "9": ("Default search limited to 1000 results", ["-b", DEFAULT_SOURCES, "-l", "1000"]),
    "10": ("Default search with DNS server lookup", ["-b", DEFAULT_SOURCES, "-n"]),
    "11": ("Default search with DNS resolution of the subdomains", ["-b", DEFAULT_SOURCES, "-r"]),
    "12": ("Default search with DNS brute force", ["-b", DEFAULT_SOURCES, "-c"]),
    "13": ("Default search querying the hosts on Shodan", ["-b", DEFAULT_SOURCES, "-s"]),
    "14": ("Default search checking for subdomain takeovers", ["-b", DEFAULT_SOURCES, "-t"]),
    "15": ("Default search using proxies (proxies.yaml)", ["-b", DEFAULT_SOURCES, "-p"]),
    "16": ("Default search without missing API key warnings", ["-b", DEFAULT_SOURCES, "-q"]),
    "17": ("Default search scanning for API endpoints", ["-b", DEFAULT_SOURCES, "-a"]),
}

# Options that need a domain plus one extra value: choice -> (label, prompt, argument template).
# "{}" is replaced by the value typed by the user.
THEHARVESTER_VALUE_COMMANDS = {
    "18": ("Search using specific sources", "Enter the sources separated by comma (e.g. crtsh,otx,yahoo)", ["-b", "{}"]),
    "19": ("Default search with a custom result limit", "Enter the limit (e.g. 300)", ["-b", DEFAULT_SOURCES, "-l", "{}"]),
    "20": ("Default search starting at a given result", "Enter the result number to start at (e.g. 100)", ["-b", DEFAULT_SOURCES, "-S", "{}"]),
    "21": ("Default search using a custom DNS server", "Enter the DNS server (e.g. 8.8.8.8)", ["-b", DEFAULT_SOURCES, "-n", "-e", "{}"]),
    "22": ("Default search with DNS resolution using a resolver list", "Enter the resolvers file path", ["-b", DEFAULT_SOURCES, "-r", "{}"]),
    "23": ("Default search taking screenshots of the resolved domains", "Enter the output directory (e.g. shots)", ["-b", DEFAULT_SOURCES, "-r", "--screenshot", "{}"]),
    "24": ("Default search scanning API endpoints with a wordlist", "Enter the wordlist path", ["-b", DEFAULT_SOURCES, "-a", "-w", "{}"]),
    "25": ("Default search saving the results (XML and JSON)", "Enter the file name without extension (e.g. results)", ["-b", DEFAULT_SOURCES, "-f", "{}"]),
}

# Options that must be a whole number: choices that cannot accept any other value.
THEHARVESTER_NUMBERS = ["19", "20"]

# Options that do not use a domain: choice -> label.
THEHARVESTER_SPECIAL_COMMANDS = {
    "26": "List the available sources",
    "27": "Show the theHarvester help",
}

BACK_CHOICE = "28"


def PrintTheHarvesterMenu():
    lines = []
    for menu in (THEHARVESTER_COMMANDS, THEHARVESTER_VALUE_COMMANDS):
        for key, entry in menu.items():
            lines.append((int(key), entry[0]))
    for key, label in THEHARVESTER_SPECIAL_COMMANDS.items():
        lines.append((int(key), label))
    lines.sort()
    lines.append((int(BACK_CHOICE), "Back to options"))

    menu_options = [f"[{number}] {label}" for number, label in lines]
    text = format_menu_columns(menu_options)
    print(f"{Fore.WHITE}\n{text}{Style.RESET_ALL}")


def ChooseTheHarvester():
    while True:
        PrintTheHarvesterMenu()

        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")

        if choice == BACK_CHOICE:
            return
        elif choice == "26":
            print("\n")
            ListSources()
        elif choice == "27":
            print("\n")
            ShowHelp()
        elif choice in THEHARVESTER_VALUE_COMMANDS:
            _, prompt, template = THEHARVESTER_VALUE_COMMANDS[choice]
            domain = input(f"{Fore.RED}{Style.BRIGHT}Enter a domain or company name > {Style.RESET_ALL}")
            value = input(f"{Fore.RED}{Style.BRIGHT}{prompt} > {Style.RESET_ALL}")
            if choice == "18" and not ValidSources(value):
                os.system("clear")
                print(f"{Fore.RED}{Style.BRIGHT} Source invalid! Use option 26 to list them.{Style.RESET_ALL}")
                continue
            if choice in THEHARVESTER_NUMBERS and not value.isdigit():
                os.system("clear")
                print(f"{Fore.RED}{Style.BRIGHT} Value invalid!{Style.RESET_ALL}")
                continue
            print("\n")
            run_theharvester(domain, [part.format(value) for part in template])
        elif choice in THEHARVESTER_COMMANDS:
            domain = input(f"{Fore.RED}{Style.BRIGHT}Enter a domain or company name > {Style.RESET_ALL}")
            print("\n")
            run_theharvester(domain, THEHARVESTER_COMMANDS[choice][1])
        else:
            os.system("clear")
            print(f"{Fore.RED}{Style.BRIGHT} Command invalid!{Style.RESET_ALL}")


def ValidSources(value):
    names = [name.strip() for name in value.split(",") if name.strip()]
    return bool(names) and all(name == "all" or name in SOURCES for name in names)


def InstallTheHarvester():
    return ensure_tool_installed("theHarvester", "theHarvester", "theharvester")


def run_theharvester(domain, arguments):
    if not InstallTheHarvester():
        return False
    return run_tool_command(["theHarvester", "-d", domain, *arguments], "theHarvester")


def DefaultSearch(domainuser):
    return run_theharvester(domainuser, THEHARVESTER_COMMANDS["1"][1])


def SearchAllSources(domainuser):
    return run_theharvester(domainuser, THEHARVESTER_COMMANDS["2"][1])


def SearchCertificateTransparency(domainuser):
    return run_theharvester(domainuser, THEHARVESTER_COMMANDS["3"][1])


def SearchPassiveDNS(domainuser):
    return run_theharvester(domainuser, THEHARVESTER_COMMANDS["4"][1])


def SearchSearchEngines(domainuser):
    return run_theharvester(domainuser, THEHARVESTER_COMMANDS["5"][1])


def SearchWebArchives(domainuser):
    return run_theharvester(domainuser, THEHARVESTER_COMMANDS["6"][1])


def SearchCodeRepositories(domainuser):
    return run_theharvester(domainuser, THEHARVESTER_COMMANDS["7"][1])


def SearchLimit100(domainuser):
    return run_theharvester(domainuser, THEHARVESTER_COMMANDS["8"][1])


def SearchLimit1000(domainuser):
    return run_theharvester(domainuser, THEHARVESTER_COMMANDS["9"][1])


def SearchDNSLookup(domainuser):
    return run_theharvester(domainuser, THEHARVESTER_COMMANDS["10"][1])


def SearchDNSResolve(domainuser):
    return run_theharvester(domainuser, THEHARVESTER_COMMANDS["11"][1])


def SearchDNSBrute(domainuser):
    return run_theharvester(domainuser, THEHARVESTER_COMMANDS["12"][1])


def SearchShodan(domainuser):
    return run_theharvester(domainuser, THEHARVESTER_COMMANDS["13"][1])


def SearchTakeover(domainuser):
    return run_theharvester(domainuser, THEHARVESTER_COMMANDS["14"][1])


def SearchProxies(domainuser):
    return run_theharvester(domainuser, THEHARVESTER_COMMANDS["15"][1])


def SearchQuiet(domainuser):
    return run_theharvester(domainuser, THEHARVESTER_COMMANDS["16"][1])


def SearchAPIScan(domainuser):
    return run_theharvester(domainuser, THEHARVESTER_COMMANDS["17"][1])


def SearchSources(domainuser, sources):
    return run_theharvester(domainuser, ["-b", sources])


def SearchCustomLimit(domainuser, limit):
    return run_theharvester(domainuser, ["-b", DEFAULT_SOURCES, "-l", limit])


def SearchStartAt(domainuser, start):
    return run_theharvester(domainuser, ["-b", DEFAULT_SOURCES, "-S", start])


def SearchDNSServer(domainuser, dns_server):
    return run_theharvester(domainuser, ["-b", DEFAULT_SOURCES, "-n", "-e", dns_server])


def SearchDNSResolvers(domainuser, resolvers_file):
    return run_theharvester(domainuser, ["-b", DEFAULT_SOURCES, "-r", resolvers_file])


def SearchScreenshots(domainuser, output_dir):
    return run_theharvester(domainuser, ["-b", DEFAULT_SOURCES, "-r", "--screenshot", output_dir])


def SearchAPIScanWordlist(domainuser, wordlist):
    return run_theharvester(domainuser, ["-b", DEFAULT_SOURCES, "-a", "-w", wordlist])


def SearchSaveResults(domainuser, filename):
    return run_theharvester(domainuser, ["-b", DEFAULT_SOURCES, "-f", filename])


def ListSources():
    print(f"{Fore.WHITE}{', '.join(SOURCES)}{Style.RESET_ALL}")
    return True


def ShowHelp():
    if not InstallTheHarvester():
        return False
    return run_tool_command(["theHarvester", "-h"], "theHarvester")
