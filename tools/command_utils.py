"""Shared helpers for checking and running external command-line tools."""

import os
import shutil
import subprocess

from colorama import Fore, Style


def ensure_tool_installed(binary, display_name, package_name):
    """Install a supported tool when possible and report whether it is ready."""
    if shutil.which(binary):
        return True

    package_managers = (
        ("apt", ["sudo", "apt", "install", "-y", package_name]),
        ("pacman", ["sudo", "pacman", "-S", "--noconfirm", package_name]),
    )
    for manager, command in package_managers:
        if shutil.which(manager):
            print(f"{Fore.RED}{Style.BRIGHT}Installing {display_name} using {manager.upper()}...{Style.RESET_ALL}")
            try:
                subprocess.run(command, check=True, text=True)
            except (OSError, subprocess.CalledProcessError) as error:
                code = getattr(error, "returncode", "unavailable")
                print(f"Error installing {display_name} (code: {code}).")
                return False
            break
    else:
        print(f"{Fore.RED}{Style.BRIGHT}Could not find APT or PACMAN.{Style.RESET_ALL}")
        return False

    if shutil.which(binary):
        print(f"{Fore.RED}{Style.BRIGHT}{display_name} installed successfully.{Style.RESET_ALL}")
        return True

    print(f"Failed to install {display_name}.")
    return False


def run_tool_command(command, tool_name):
    """Run a tool with live output, then wait and clear after success."""
    try:
        subprocess.run(command, check=True, text=True)
    except subprocess.CalledProcessError as error:
        print(f"Error running {tool_name} (code: {error.returncode}).")
        return False
    except OSError as error:
        print(f"Error running {tool_name}: {error}")
        return False

    print("\n")
    wait_and_clear()
    return True


def wait_and_clear():
    """Keep the existing pause-and-clear behavior after a command completes."""
    input(f"{Fore.RED}{Style.BRIGHT} Press ENTER to continue...{Style.RESET_ALL}")
    os.system("clear")
