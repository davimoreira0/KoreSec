"""IP tracker menu and lookup commands."""

import os

import requests
from colorama import Fore, Style


def ChooseKoreSecIPTracker():
    while True:
        print(
            f"""{Fore.WHITE}
[1] Track IP
[2] Back to options{Style.RESET_ALL}"""
        )

        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")
        tracks = {"1": RunKoreSecIPtracker}
        track = tracks.get(choice)

        if track:
            ip_address = input(f"{Fore.RED}{Style.BRIGHT}Enter an IP > {Style.RESET_ALL}")
            print("\n")
            track(ip_address)
        elif choice == "2":
            return
        else:
            os.system("clear")
            print(f"{Fore.RED}{Style.BRIGHT} Command invalid!{Style.RESET_ALL}")


def RunKoreSecIPtracker(ip=""):
    try:
        url = f"https://ipinfo.io{ip}/json"
        respost = requests.get(url)
        dados = respost.json()

        print(f"{Fore.RED}{Style.BRIGHT}KoreSec IP Tracker:{Style.RESET_ALL}")
        print(f"IP: {dados.get('ip')}")
        print(f"City: {dados.get('city')}")
        print(f"Region: {dados.get('region')}")
        print(f"Country: {dados.get('country')}")
        print(f"Location (Lat, Lon): {dados.get('loc')}")
        print(f"Organization / ISP: {dados.get('org')}")
        print(f"Time zone: {dados.get('timezone')}")
    except Exception as e:
        print("\n")
        print(f"{Fore.RED}{Style.BRIGHT}Error query IP: {e}{Style.RESET_ALL}")
        print("\n")
