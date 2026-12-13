"""Pwscore menu and password checks."""

import os
import subprocess

from colorama import Fore, Style

from tools.command_utils import ensure_tool_installed, wait_and_clear


def ChoosePwscore():
    while True:
        print(
            f"""{Fore.WHITE}
[1] Basic Password Verification
[2] Check a Password for a Specific User
[3] Back to options{Style.RESET_ALL}"""
        )

        choice = input(f"{Fore.RED}{Style.BRIGHT} > {Style.RESET_ALL}")
        if choice == "1":
            password = input(f"{Fore.RED}{Style.BRIGHT}Enter a password > {Style.RESET_ALL}")
            print("\n")
            BasicPasswordVerification(password)
        elif choice == "2":
            username = input(f"{Fore.RED}{Style.BRIGHT}Enter a username > {Style.RESET_ALL}")
            password = input(f"{Fore.RED}{Style.BRIGHT}Enter a password > {Style.RESET_ALL}")
            print("\n")
            AssociateUserNamePassword(username, password)
        elif choice == "3":
            return
        else:
            os.system("clear")
            print(f"{Fore.RED}{Style.BRIGHT} Command invalid!{Style.RESET_ALL}")


def InstallPwscore():
    return ensure_tool_installed("pwscore", "Pwscore", "libpwquality-tools")


def BasicPasswordVerification(password):
    return check_password(password)


def check_password(password, username=None):
    if not InstallPwscore():
        return False

    command = ["pwscore"]
    if username:
        command.append(username)

    try:
        result = subprocess.run(
            command,
            input=f"{password}\n",
            text=True,
            capture_output=True,
            check=False,
        )
    except OSError as error:
        print(f"{Fore.RED}{Style.BRIGHT}Error running pwscore: {error}{Style.RESET_ALL}")
        return False

    print("\n")
    if result.returncode == 0:
        print(f"{Fore.RED}{Style.BRIGHT}Password score: {result.stdout.strip()}{Style.RESET_ALL}")
    else:
        error_message = result.stderr.strip() or result.stdout.strip() or "Password quality check failed."
        print(f"{Fore.RED}{Style.BRIGHT}{error_message}{Style.RESET_ALL}")

    print("\n")
    wait_and_clear()
    return result.returncode == 0


def AssociateUserNamePassword(username, password):
    return check_password(password, username)
