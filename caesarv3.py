#!/usr/bin/env python3
# ============================================================
#   CAESAR CIPHER TOOL v3.0
#   Heng Vitou - Cybersecurity Student
#   + Input Validation  + Frequency Scoring  + str.maketrans
# ============================================================

import hashlib
import datetime
import os
import sys

# ── ANSI Colors ──────────────────────────────────────────────
RED    = "\033[91m"
GREEN  = "\033[92m"
YELLOW = "\033[93m"
CYAN   = "\033[96m"
WHITE  = "\033[97m"
BOLD   = "\033[1m"
RESET  = "\033[0m"

# Top 11 most common English letters (for frequency scoring)
TOP_COMMON = set('etaoinshrdl')

# ── Core Logic ───────────────────────────────────────────────
def caesar_encrypt(text, shift):
    shift %= 26
    upper = str.maketrans(
        'ABCDEFGHIJKLMNOPQRSTUVWXYZ',
        ('ABCDEFGHIJKLMNOPQRSTUVWXYZ' * 2)[shift:shift + 26]
    )
    lower = str.maketrans(
        'abcdefghijklmnopqrstuvwxyz',
        ('abcdefghijklmnopqrstuvwxyz' * 2)[shift:shift + 26]
    )
    return text.translate(upper).translate(lower)

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)

def get_md5(text):
    return hashlib.md5(text.encode()).hexdigest()

def score_english(text):
    """Higher score = more likely English plaintext."""
    return sum(1 for c in text.lower() if c in TOP_COMMON)

# ── Banner ───────────────────────────────────────────────────
def banner():
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f"{RED}{BOLD}")
    print(r"  ██████╗ █████╗ ███████╗███████╗ █████╗ ██████╗")
    print(r" ██╔════╝██╔══██╗██╔════╝██╔════╝██╔══██╗██╔══██╗")
    print(r" ██║     ███████║█████╗  ███████╗███████║██████╔╝")
    print(r" ██║     ██╔══██║██╔══╝  ╚════██║██╔══██║██╔══██╗")
    print(r" ╚██████╗██║  ██║███████╗███████║██║  ██║██║  ██║")
    print(r"  ╚═════╝╚═╝  ╚═╝╚══════╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝")
    print(RESET)
    print(f"  {CYAN}Caesar Cipher Tool {GREEN}v3.0{RESET}")
    print(f"  {CYAN}Session : {WHITE}{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}{RESET}")
    print(f"  {CYAN}Author  : {WHITE}Heng Vitou | Cybersecurity Year 3{RESET}")
    print(f"  {WHITE}{'═' * 50}{RESET}")

# ── Helpers ──────────────────────────────────────────────────
def get_shift(prompt):
    try:
        shift = int(input(prompt))
        if not 1 <= shift <= 25:
            print(f"\n  {RED}[!] Shift must be between 1 and 25.{RESET}")
            return None
        return shift
    except ValueError:
        print(f"\n  {RED}[!] Invalid — enter an integer between 1 and 25.{RESET}")
        return None

def pause():
    input(f"\n  {CYAN}Press ENTER to return to menu...{RESET}")

# ── Modules ──────────────────────────────────────────────────
def cipher_module(mode):
    banner()
    label = "ENCRYPT MODULE" if mode == "encrypt" else "DECRYPT MODULE"
    print(f"\n  {CYAN}[ {label} ]{RESET}\n")

    message = input(f"  {WHITE}Enter text         : {RESET}").strip()
    if not message:
        print(f"\n  {RED}[!] Input cannot be empty.{RESET}")
        pause()
        return

    shift = get_shift(f"  {WHITE}Enter shift (1-25) : {RESET}")
    if shift is None:
        pause()
        return

    result = caesar_encrypt(message, shift) if mode == "encrypt" else caesar_decrypt(message, shift)
    md5    = get_md5(message)
    status = "ENCRYPTED" if mode == "encrypt" else "DECRYPTED"

    print(f"\n  {WHITE}{'═' * 50}{RESET}")
    print(f"  {GREEN}✔  {status} SUCCESSFULLY{RESET}")
    print(f"  {WHITE}{'═' * 50}{RESET}")
    print(f"  {CYAN}MD5    : {YELLOW}{md5}{RESET}")
    print(f"  {CYAN}Input  : {WHITE}{message}{RESET}")
    print(f"  {CYAN}Shift  : {WHITE}{shift}{RESET}")
    print(f"  {CYAN}Result : {GREEN}{BOLD}{result}{RESET}")
    print(f"  {WHITE}{'═' * 50}{RESET}")
    pause()

def brute_force_module():
    banner()
    print(f"\n  {CYAN}[ BRUTE FORCE ATTACK ]{RESET}\n")

    ciphertext = input(f"  {WHITE}Enter ciphertext : {RESET}").strip()
    if not ciphertext:
        print(f"\n  {RED}[!] Ciphertext cannot be empty.{RESET}")
        pause()
        return

    md5 = get_md5(ciphertext)
    print(f"\n  {WHITE}{'═' * 50}{RESET}")
    print(f"  {RED}[ATTACKING] {WHITE}{ciphertext}{RESET}")
    print(f"  {CYAN}MD5 : {YELLOW}{md5}{RESET}")
    print(f"  {WHITE}{'═' * 50}{RESET}")
    print(f"  {YELLOW}{'SHIFT':<8}{'SCORE':<8} PLAINTEXT{RESET}")
    print(f"  {WHITE}{'─' * 50}{RESET}")

    results = []
    for shift in range(1, 26):
        result = caesar_decrypt(ciphertext, shift)
        score  = score_english(result)
        results.append((score, shift, result))

    best_score = max(results, key=lambda x: x[0])[0]

    for score, shift, result in sorted(results, key=lambda x: x[1]):
        marker = f"  {GREEN}{BOLD}◄ BEST GUESS{RESET}" if score == best_score else ""
        print(f"  {CYAN}Shift {shift:02d} {WHITE}{score:<8}{result[:35]}{marker}{RESET}")

    print(f"  {WHITE}{'═' * 50}{RESET}")
    pause()

def analysis_module():
    banner()
    print(f"\n  {CYAN}[ CIPHER ANALYSIS — SECURITY COMPARISON ]{RESET}\n")
    print(f"  {WHITE}{'═' * 50}{RESET}")
    print(f"  {YELLOW}SIGNATURE DATABASE {'·' * 28}{RESET}\n")

    sigs = [
        ("SIG-001", "Caesar Cipher", "25 keys",    "CRITICAL"),
        ("SIG-002", "ROT13",         "1 key",       "HIGH"),
        ("SIG-003", "Vigenere",      "26^n keys",   "MEDIUM"),
        ("SIG-004", "AES-128",       "2^128 keys",  "SECURE"),
        ("SIG-005", "AES-256",       "2^256 keys",  "SECURE"),
        ("SIG-006", "RSA-2048",      "2^2048 keys", "SECURE"),
    ]

    for sig, name, keyspace, level in sigs:
        color = RED if level == "CRITICAL" else YELLOW if level in ("HIGH", "MEDIUM") else GREEN
        print(f"  {color}{level:<10}{RESET} {CYAN}{sig:<10}{RESET} {WHITE}{name:<16}{RESET} {YELLOW}{keyspace}{RESET}")

    print(f"\n  {WHITE}{'═' * 50}{RESET}")
    print(f"  {CYAN}Larger keyspace = harder to brute force!{RESET}")
    print(f"  {WHITE}{'═' * 50}{RESET}")
    pause()

# ── Main ─────────────────────────────────────────────────────
def main():
    while True:
        banner()
        print(f"\n  {CYAN}[ MAIN MENU ]{RESET}\n")
        print(f"  {WHITE}1{RESET}  Encrypt a message")
        print(f"  {WHITE}2{RESET}  Decrypt a message")
        print(f"  {WHITE}3{RESET}  Brute Force Attack  {CYAN}(+ frequency scoring){RESET}")
        print(f"  {WHITE}4{RESET}  Cipher Analysis")
        print(f"  {WHITE}Q{RESET}  Quit\n")

        choice = input(f"  {GREEN}Select option > {RESET}").strip().upper()

        if   choice == '1': cipher_module("encrypt")
        elif choice == '2': cipher_module("decrypt")
        elif choice == '3': brute_force_module()
        elif choice == '4': analysis_module()
        elif choice == 'Q':
            banner()
            print(f"\n  {GREEN}Session Ended. Goodbye, Heng Vitou!{RESET}\n")
            sys.exit(0)
        else:
            print(f"\n  {RED}[!] Invalid option.{RESET}")
            input(f"  {CYAN}Press ENTER...{RESET}")

if __name__ == '__main__':
    main()
