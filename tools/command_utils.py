"""Shared helpers for checking and running external command-line tools."""

import os
import shutil
import subprocess
import textwrap

from colorama import Fore, Style


def format_menu_columns(options):
    """Format a numbered menu as two terminal-width-aware columns."""
    terminal_width = shutil.get_terminal_size((120, 24)).columns
    column_width = max(20, (terminal_width - 4) // 2)
    midpoint = (len(options) + 1) // 2
    left_options = options[:midpoint]
    right_options = options[midpoint:]
    rows = []

    for index in range(midpoint):
        left_lines = textwrap.wrap(left_options[index], width=column_width) or [""]
        right_lines = (
            textwrap.wrap(right_options[index], width=column_width)
            if index < len(right_options)
            else [""]
        ) or [""]
        row_height = max(len(left_lines), len(right_lines))
        for line_index in range(row_height):
            left = left_lines[line_index] if line_index < len(left_lines) else ""
            right = right_lines[line_index] if line_index < len(right_lines) else ""
            rows.append(f"{left:<{column_width}}    {right}".rstrip())

    return "\n".join(rows)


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
