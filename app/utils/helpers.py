[Program Name] SentryWallet
Version: 1.0.0
Author: Cyber Sentry Solutions (cybersentrysolutions.com)
Date: 2025-12-25
Description: UI and formatting helper functions.
import os
from colorama import Fore, Style
def clear_screen():
"""Clears the console screen based on OS."""
os.system('cls' if os.name == 'nt' else 'clear')
def print_header():
"""Prints the SentryWallet banner."""
print(Fore.CYAN + Style.BRIGHT + """
/ |          | |             | |     / /     | | |    | |
| (   ___ _ __ | | _ __ _   | |    / /| | | | |
\ \ / _ \ ' \| | '| | | | |   / /|| | |/ _ \ |
_) |  __/ | | | || |  | || ||  / /        | | |  / |
|/ \|| ||\__||   \, () //         |||\|\|
/ |
|/
""" + Style.RESET_ALL)
print(Fore.WHITE + "    Enterprise Blockchain Simulator v1.0.0")
print(Fore.WHITE + "    Powered by Cyber Sentry Solutions\n")
def print_success(msg):
print(Fore.GREEN + f"[SUCCESS] {msg}" + Style.RESET_ALL)
def print_error(msg):
print(Fore.RED + f"[ERROR] {msg}" + Style.RESET_ALL)
def print_info(msg):
print(Fore.YELLOW + f"[INFO] {msg}" + Style.RESET_ALL)
