#!/usr/bin/env python3
"""passive — A passive reconnaissance CLI tool.

Usage:
    passive -fn "First Last"   Search by full name
    passive -ip <address>      Lookup IP geolocation
    passive -u  <username>     Check username on social networks
"""

import argparse
import os
import sys

from modules.fullname import lookup_fullname
from modules.ip_lookup import lookup_ip
from modules.username import check_username

VERSION = "1.0.0"

BANNER = f"""
Welcome to passive v{VERSION}

OPTIONS:
    -fn         Search with full-name
    -ip         Search with ip address
    -u          Search with username
"""


def get_result_filename() -> str:
    """Return the next available result filename.

    result.txt → result2.txt → result3.txt → …
    """
    if not os.path.exists("result.txt"):
        return "result.txt"

    n = 2
    while os.path.exists(f"result{n}.txt"):
        n += 1
    return f"result{n}.txt"


def save_result(content: str) -> str:
    """Save content to the next available result file and return filename."""
    filename = get_result_filename()
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content + "\n")
    return filename


def main():
    parser = argparse.ArgumentParser(
        prog="passive",
        description=f"Welcome to passive v{VERSION}",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=BANNER,
    )

    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("-fn", "--full-name", dest="fullname", type=str,
                       help='Search with full name (e.g. "Jean Dupont")')
    group.add_argument("-ip", dest="ip", type=str,
                       help="Search with IP address")
    group.add_argument("-u", "--username", dest="username", type=str,
                       help="Search with username")

    # Print banner when no args or --help
    if len(sys.argv) == 1:
        print(BANNER)
        sys.exit(0)

    args = parser.parse_args()

    # --- Execute the chosen module ---
    if args.fullname:
        result = lookup_fullname(args.fullname)
    elif args.ip:
        result = lookup_ip(args.ip)
    elif args.username:
        result = check_username(args.username)
    else:
        parser.print_help()
        sys.exit(1)

    print(result)

    filename = save_result(result)
    print(f"Saved in {filename}")


if __name__ == "__main__":
    main()
