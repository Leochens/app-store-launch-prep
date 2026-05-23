#!/usr/bin/env python3
"""Check common App Store Connect metadata length limits."""

from __future__ import annotations

import argparse
import sys


CHAR_LIMITS = {
    "name": 30,
    "subtitle": 30,
    "promo": 170,
    "description": 4000,
}

KEYWORD_BYTE_LIMIT = 100


def count_chars(value: str) -> int:
    return len(value)


def count_bytes(value: str) -> int:
    return len(value.encode("utf-8"))


def report(label: str, value: str, limit: int, *, byte_count: bool = False) -> bool:
    used = count_bytes(value) if byte_count else count_chars(value)
    unit = "bytes" if byte_count else "chars"
    ok = used <= limit
    status = "OK" if ok else "FAIL"
    print(f"{status:4} {label:<18} {used:>4}/{limit:<4} {unit}")
    return ok


def add_locale_args(parser: argparse.ArgumentParser, locale: str) -> None:
    suffix = f"-{locale}"
    parser.add_argument(f"--name{suffix}", default="")
    parser.add_argument(f"--subtitle{suffix}", default="")
    parser.add_argument(f"--promo{suffix}", default="")
    parser.add_argument(f"--description{suffix}", default="")
    parser.add_argument(f"--keywords{suffix}", default="")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    add_locale_args(parser, "en")
    add_locale_args(parser, "zh")
    args = parser.parse_args()

    all_ok = True
    for locale in ("en", "zh"):
        print(f"\n[{locale}]")
        for field, limit in CHAR_LIMITS.items():
            value = getattr(args, f"{field}_{locale}".replace("-", "_"), "")
            if value:
                all_ok = report(f"{field}-{locale}", value, limit) and all_ok

        keywords = getattr(args, f"keywords_{locale}", "")
        if keywords:
            all_ok = report(
                f"keywords-{locale}",
                keywords,
                KEYWORD_BYTE_LIMIT,
                byte_count=True,
            ) and all_ok

    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
