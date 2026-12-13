"""Nmap menu and commands."""

import os

from colorama import Fore, Style

from tools.command_utils import ensure_tool_installed, format_menu_columns, run_tool_command


# Options that only need a target plus fixed arguments: choice -> (label, arguments).
NMAP_COMMANDS = {
    "1": ("Default scan", []),
    "2": ("Ping scan (host discovery only, no port scan)", ["-sn"]),
    "3": ("Scan without host discovery (treat the host as online)", ["-Pn"]),
    "4": ("TCP SYN scan", ["-sS"]),
    "5": ("TCP connect scan", ["-sT"]),
    "6": ("UDP scan", ["-sU"]),
    "7": ("Fast scan (fewer ports)", ["-F"]),
    "8": ("Scan all 65535 ports", ["-p-"]),
    "9": ("Scan the 100 most common ports", ["--top-ports", "100"]),
    "10": ("Service and version detection", ["-sV"]),
    "11": ("Default NSE scripts", ["-sC"]),
    "12": ("OS detection", ["-O"]),
    "13": ("Aggressive scan (OS, version, scripts and traceroute)", ["-A"]),
    "14": ("Trace the hop path to the target", ["--traceroute"]),
    "15": ("Vulnerability NSE scripts", ["--script", "vuln"]),
    "16": ("Safe NSE scripts", ["--script", "safe"]),
    "17": ("Discovery NSE scripts", ["--script", "discovery"]),
    "18": ("Complete scan (all ports, versions, scripts and OS)", ["-p-", "-sV", "-sC", "-O"]),
    "19": ("Scan with faster timing (-T4)", ["-T4"]),
    "20": ("Scan with slower timing (-T2)", ["-T2"]),
    "21": ("Show only the open ports", ["--open"]),
    "22": ("Show the reason of each port state", ["--reason"]),
    "23": ("Scan with more verbose output", ["-vv"]),
    "24": ("Scan without DNS resolution", ["-n"]),
    "25": ("Scan using IPv6", ["-6"]),
    "26": ("Show all packets sent and received", ["--packet-trace"]),
    "27": ("Scan fragmenting the packets", ["-f"]),
    "28": ("Scan appending random data to the packets", ["--data-length", "25"]),
}

# Options that need a target plus one extra value: choice -> (label, prompt, argument template).
# "{}" is replaced by the value typed by the user.
NMAP_VALUE_COMMANDS = {
    "29": ("Scan specific ports", "Enter the ports (e.g. 22,80,443 or 1-1000)", ["-p", "{}"]),
    "30": ("Scan the N most common ports", "Enter the number of ports (e.g. 500)", ["--top-ports", "{}"]),
    "31": ("Run specific NSE scripts", "Enter the scripts (e.g. http-title,ssl-cert)", ["--script", "{}"]),
    "32": ("Scan with a custom timing template", "Enter the timing template (0-5)", ["-T{}"]),
    "33": ("Scan excluding hosts", "Enter the hosts to exclude (e.g. 192.168.0.1,192.168.0.5)", ["--exclude", "{}"]),
    "34": ("Scan excluding ports", "Enter the ports to exclude (e.g. 25,3389)", ["--exclude-ports", "{}"]),
    "35": ("Scan using custom DNS servers", "Enter the DNS servers (e.g. 8.8.8.8,1.1.1.1)", ["--dns-servers", "{}"]),
    "36": ("Scan with a host timeout", "Enter the timeout (e.g. 30s, 5m)", ["--host-timeout", "{}"]),
    "37": ("Scan with a minimum packet rate", "Enter the packets per second (e.g. 1000)", ["--min-rate", "{}"]),
    "38": ("Scan with a maximum number of retries", "Enter the number of retries (e.g. 2)", ["--max-retries", "{}"]),
    "39": ("Version detection with a custom intensity", "Enter the intensity (0-9)", ["-sV", "--version-intensity", "{}"]),
    "40": ("Scan cloaked with decoys", "Enter the decoys (e.g. 10.0.0.1,10.0.0.2,ME)", ["-D", "{}"]),
    "41": ("Scan spoofing the MAC address", "Enter the MAC, prefix or vendor (e.g. 0 for random, Apple)", ["--spoof-mac", "{}"]),
    "42": ("Scan using a given source port", "Enter the source port (e.g. 53)", ["-g", "{}"]),
    "43": ("Scan using a specific network interface", "Enter the interface (e.g. eth0)", ["-e", "{}"]),
    "44": ("Save the output in normal format", "Enter the output file (e.g. scan.txt)", ["-oN", "{}"]),
    "45": ("Save the output in XML format", "Enter the output file (e.g. scan.xml)", ["-oX", "{}"]),
    "46": ("Save the output in all formats", "Enter the base name (e.g. scan)", ["-oA", "{}"]),
}

# Options that must be a number inside a range: choice -> (minimum, maximum).
NMAP_RANGES = {
    "32": (0, 5),
    "39": (0, 9),
}

# Options that do not use a target: choice -> label.
NMAP_SPECIAL_COMMANDS = {
    "47": "Scan the targets listed in a file",
    "48": "Resume an aborted scan",
    "49": "Show help about NSE scripts",
    "50": "Update the NSE script database",
    "51": "List the network interfaces and routes",
    "52": "Show the Nmap version",
}

BACK_CHOICE = "53"


def PrintNmapMenu():
    lines = []
    for menu in (NMAP_COMMANDS, NMAP_VALUE_COMMANDS):
        for key, entry in menu.items():
            lines.append((int(key), entry[0]))
    for key, label in NMAP_SPECIAL_COMMANDS.items():
        lines.append((int(key), label))
    lines.sort()
    lines.append((int(BACK_CHOICE), "Back to options"))

    menu_options = [f"[{number}] {label}" for number, label in lines]
    text = format_menu_columns(menu_options)
    print(f"{Fore.WHITE}\n{text}{Style.RESET_ALL}")


def ChooseNmap():
    while True:
        PrintNmapMenu()

        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")

        if choice == BACK_CHOICE:
            return
        elif choice == "47":
            target_file = input(f"{Fore.RED}{Style.BRIGHT}Enter the targets file path > {Style.RESET_ALL}")
            print("\n")
            ScanFromFile(target_file)
        elif choice == "48":
            resume_file = input(f"{Fore.RED}{Style.BRIGHT}Enter the file of the aborted scan > {Style.RESET_ALL}")
            print("\n")
            ResumeScan(resume_file)
        elif choice == "49":
            scripts = input(
                f"{Fore.RED}{Style.BRIGHT}Enter the scripts or categories (e.g. http-title,vuln) > {Style.RESET_ALL}"
            )
            print("\n")
            ScriptHelp(scripts)
        elif choice == "50":
            print("\n")
            UpdateScriptDB()
        elif choice == "51":
            print("\n")
            ListInterfaces()
        elif choice == "52":
            print("\n")
            ShowVersion()
        elif choice in NMAP_VALUE_COMMANDS:
            _, prompt, template = NMAP_VALUE_COMMANDS[choice]
            target = input(f"{Fore.RED}{Style.BRIGHT}Enter an host, IP or network > {Style.RESET_ALL}")
            value = input(f"{Fore.RED}{Style.BRIGHT}{prompt} > {Style.RESET_ALL}")
            if choice in NMAP_RANGES:
                minimum, maximum = NMAP_RANGES[choice]
                if not value.isdigit() or not minimum <= int(value) <= maximum:
                    os.system("clear")
                    print(f"{Fore.RED}{Style.BRIGHT} Value invalid!{Style.RESET_ALL}")
                    continue
            print("\n")
            run_nmap(target, [part.format(value) for part in template])
        elif choice in NMAP_COMMANDS:
            target = input(f"{Fore.RED}{Style.BRIGHT}Enter an host, IP or network > {Style.RESET_ALL}")
            print("\n")
            run_nmap(target, NMAP_COMMANDS[choice][1])
        else:
            os.system("clear")
            print(f"{Fore.RED}{Style.BRIGHT} Command invalid!{Style.RESET_ALL}")


def InstallNmap():
    return ensure_tool_installed("nmap", "Nmap", "nmap")


def run_nmap(target, arguments):
    if not InstallNmap():
        return False
    return run_tool_command(["nmap", *arguments, target], "Nmap")


def run_nmap_plain(arguments):
    if not InstallNmap():
        return False
    return run_tool_command(["nmap", *arguments], "Nmap")


def DefaultScan(targetuser):
    return run_nmap(targetuser, NMAP_COMMANDS["1"][1])


def PingScan(targetuser):
    return run_nmap(targetuser, NMAP_COMMANDS["2"][1])


def ScanNoHostDiscovery(targetuser):
    return run_nmap(targetuser, NMAP_COMMANDS["3"][1])


def TCPSYNScan(targetuser):
    return run_nmap(targetuser, NMAP_COMMANDS["4"][1])


def TCPConnectScan(targetuser):
    return run_nmap(targetuser, NMAP_COMMANDS["5"][1])


def UDPScan(targetuser):
    return run_nmap(targetuser, NMAP_COMMANDS["6"][1])


def FastScan(targetuser):
    return run_nmap(targetuser, NMAP_COMMANDS["7"][1])


def ScanAllPorts(targetuser):
    return run_nmap(targetuser, NMAP_COMMANDS["8"][1])


def ScanTop100Ports(targetuser):
    return run_nmap(targetuser, NMAP_COMMANDS["9"][1])


def ServiceVersionScan(targetuser):
    return run_nmap(targetuser, NMAP_COMMANDS["10"][1])


def DefaultScriptsScan(targetuser):
    return run_nmap(targetuser, NMAP_COMMANDS["11"][1])


def OSDetectionScan(targetuser):
    return run_nmap(targetuser, NMAP_COMMANDS["12"][1])


def AggressiveScan(targetuser):
    return run_nmap(targetuser, NMAP_COMMANDS["13"][1])


def TracerouteScan(targetuser):
    return run_nmap(targetuser, NMAP_COMMANDS["14"][1])


def VulnerabilityScan(targetuser):
    return run_nmap(targetuser, NMAP_COMMANDS["15"][1])


def SafeScriptsScan(targetuser):
    return run_nmap(targetuser, NMAP_COMMANDS["16"][1])


def DiscoveryScriptsScan(targetuser):
    return run_nmap(targetuser, NMAP_COMMANDS["17"][1])


def CompleteScan(targetuser):
    return run_nmap(targetuser, NMAP_COMMANDS["18"][1])


def FasterTimingScan(targetuser):
    return run_nmap(targetuser, NMAP_COMMANDS["19"][1])


def SlowerTimingScan(targetuser):
    return run_nmap(targetuser, NMAP_COMMANDS["20"][1])


def ShowOnlyOpenPorts(targetuser):
    return run_nmap(targetuser, NMAP_COMMANDS["21"][1])


def ShowReason(targetuser):
    return run_nmap(targetuser, NMAP_COMMANDS["22"][1])


def VerboseScan(targetuser):
    return run_nmap(targetuser, NMAP_COMMANDS["23"][1])


def ScanNoDNS(targetuser):
    return run_nmap(targetuser, NMAP_COMMANDS["24"][1])


def IPv6Scan(targetuser):
    return run_nmap(targetuser, NMAP_COMMANDS["25"][1])


def PacketTraceScan(targetuser):
    return run_nmap(targetuser, NMAP_COMMANDS["26"][1])


def FragmentScan(targetuser):
    return run_nmap(targetuser, NMAP_COMMANDS["27"][1])


def DataLengthScan(targetuser):
    return run_nmap(targetuser, NMAP_COMMANDS["28"][1])


def ScanPorts(targetuser, ports):
    return run_nmap(targetuser, ["-p", ports])


def ScanTopPorts(targetuser, number):
    return run_nmap(targetuser, ["--top-ports", number])


def ScanScripts(targetuser, scripts):
    return run_nmap(targetuser, ["--script", scripts])


def ScanTiming(targetuser, template):
    return run_nmap(targetuser, [f"-T{template}"])


def ScanExcludeHosts(targetuser, hosts):
    return run_nmap(targetuser, ["--exclude", hosts])


def ScanExcludePorts(targetuser, ports):
    return run_nmap(targetuser, ["--exclude-ports", ports])


def ScanDNSServers(targetuser, servers):
    return run_nmap(targetuser, ["--dns-servers", servers])


def ScanHostTimeout(targetuser, timeout):
    return run_nmap(targetuser, ["--host-timeout", timeout])


def ScanMinRate(targetuser, rate):
    return run_nmap(targetuser, ["--min-rate", rate])


def ScanMaxRetries(targetuser, retries):
    return run_nmap(targetuser, ["--max-retries", retries])


def ScanVersionIntensity(targetuser, intensity):
    return run_nmap(targetuser, ["-sV", "--version-intensity", intensity])


def ScanDecoys(targetuser, decoys):
    return run_nmap(targetuser, ["-D", decoys])


def ScanSpoofMAC(targetuser, mac):
    return run_nmap(targetuser, ["--spoof-mac", mac])


def ScanSourcePort(targetuser, port):
    return run_nmap(targetuser, ["-g", port])


def ScanInterface(targetuser, interface):
    return run_nmap(targetuser, ["-e", interface])


def SaveNormalOutput(targetuser, output_file):
    return run_nmap(targetuser, ["-oN", output_file])


def SaveXMLOutput(targetuser, output_file):
    return run_nmap(targetuser, ["-oX", output_file])


def SaveAllOutputs(targetuser, basename):
    return run_nmap(targetuser, ["-oA", basename])


def ScanFromFile(target_file):
    return run_nmap_plain(["-iL", target_file])


def ResumeScan(resume_file):
    return run_nmap_plain(["--resume", resume_file])


def ScriptHelp(scripts):
    return run_nmap_plain(["--script-help", scripts])


def UpdateScriptDB():
    return run_nmap_plain(["--script-updatedb"])


def ListInterfaces():
    return run_nmap_plain(["--iflist"])


def ShowVersion():
    return run_nmap_plain(["-V"])
