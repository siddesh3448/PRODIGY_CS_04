"""
Educational Keystroke Monitor - Main Entry Point
Author: Siddesh Mallinath Mange
Task: PRODIGY_CS_04 - Educational Keystroke Monitor

Description:
    This script launches the Educational Keystroke Monitor.
    It displays a prominent Cyan banner, initializes the keylogger listener,
    and handles system interrupts (such as Ctrl+C) gracefully.
"""

import sys
from src.keylogger import start_logging, COLOR_BANNER, COLOR_STOPPED, RESET


def display_banner():
    """
    Displays the introductory professional Cyan banner.
    """
    banner_text = (
        "============================================================\n\n"
        "      PRODIGY INFO TECH - CYBER SECURITY INTERNSHIP\n\n"
        "      Task PRODIGY_CS_04:\n"
        "      Educational Keystroke Monitor\n\n"
        "============================================================\n"
    )
    print(COLOR_BANNER + banner_text)


def main():
    """
    Main entrypoint of the monitor application.
    """
    display_banner()
    try:
        start_logging()
    except KeyboardInterrupt:
        # Graceful handling of Ctrl+C
        print(f"\n\n{COLOR_STOPPED}[!] Program interrupted by user (Ctrl+C). Exiting safely.")
        sys.exit(0)
    except Exception as e:
        print(f"\n{COLOR_STOPPED}[!] An unexpected startup error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
