"""
Educational Keystroke Monitor - Keylogger Module
Author: Siddesh Mallinath Mange
Task: PRODIGY_CS_04 - Educational Keystroke Monitor

Description:
    This module contains the core keyboard event handling and logging logic.
    It hooks into keyboard inputs using 'pynput' and writes formatted entries to 
    'logs/keystrokes.txt' in a transparent, educational manner.
"""

import os
import sys
from pynput import keyboard

# ==========================================
# COLORAMA INITIALIZATION & FALLBACK LOGIC
# ==========================================
# To ensure our program is portfolio-grade and crash-proof, we use colorama
# with a fallback class in case the package is missing.
try:
    import colorama
    from colorama import Fore, Style
    colorama.init(autoreset=True)
    HAS_COLOR = True
except ImportError:
    HAS_COLOR = False

    class SafeColor:
        def __getattr__(self, name):
            return ""

    Fore = SafeColor()
    Style = SafeColor()

# Colors mapping as requested
COLOR_BANNER = Fore.CYAN + Style.BRIGHT
COLOR_STARTED = Fore.GREEN + Style.BRIGHT
COLOR_INFO = Fore.YELLOW + Style.BRIGHT
COLOR_STOPPED = Fore.RED + Style.BRIGHT
COLOR_SUCCESS = Fore.GREEN + Style.BRIGHT
RESET = Style.RESET_ALL

# Log configuration
LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "keystrokes.txt")

# Global listener reference
_listener = None


def format_key(key) -> str:
    """
    Formats the keyboard event key into a clean, human-readable string representation.
    
    Args:
        key: The key event object from pynput (Key or KeyCode).
        
    Returns:
        str: The string representation of the key.
    """
    try:
        # Standard characters (alphabets, numbers, symbols)
        if hasattr(key, 'char') and key.char is not None:
            return key.char
            
        # Target special keys as specified
        if key == keyboard.Key.space:
            return "[SPACE]"
        elif key == keyboard.Key.enter:
            return "[ENTER]\n"  # Print the tag and wrap line in the log file
        elif key == keyboard.Key.backspace:
            return "[BACKSPACE]"
        elif key == keyboard.Key.tab:
            return "[TAB]"
        elif key == keyboard.Key.esc:
            return ""  # ESC is used to stop; don't log it to keep logs clean
            
        # Other modifier / system keys
        key_name = str(key).replace("Key.", "").upper()
        return f"[{key_name}]"
        
    except Exception as e:
        return f"[ERR: {str(e)}]"


def save_log(formatted_key: str) -> bool:
    """
    Appends the formatted key to the keystrokes log file.
    Includes robust error handling for missing folders and permission restrictions.
    
    Args:
        formatted_key (str): The formatted key string to write.
        
    Returns:
        bool: True if write succeeded, False otherwise.
    """
    try:
        # Handle missing log folder automatically
        if not os.path.exists(LOG_DIR):
            os.makedirs(LOG_DIR, exist_ok=True)
            
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(formatted_key)
        return True
        
    except PermissionError:
        print(f"\n{COLOR_STOPPED}[!] Permission Error: Insufficient privileges to write to {LOG_FILE}.")
        return False
    except OSError as e:
        print(f"\n{COLOR_STOPPED}[!] File Write Error: Failed writing to {LOG_FILE}. Details: {e}")
        return False


def on_press(key):
    """
    Callback function triggered when a keyboard key is pressed.
    
    Args:
        key: The keyboard key event.
    """
    # Check if ESC key was pressed to terminate
    if key == keyboard.Key.esc:
        stop_logging()
        return False  # Returning False terminates the pynput Listener
        
    formatted = format_key(key)
    if formatted:
        # Display key in console for educational transparency (using yellow/info style)
        print(f"{COLOR_INFO}{formatted}", end="", flush=True)
        # Write the key to local log file
        save_log(formatted)


def start_logging():
    """
    Starts capturing keyboard events.
    Blocks the execution thread until the listener stops (ESC key is pressed).
    """
    global _listener
    
    print(f"{COLOR_STARTED}Monitoring Started...")
    print(f"{COLOR_INFO}Press ESC to stop monitoring.\n")
    
    try:
        # Initialize and join the keyboard hook listener
        with keyboard.Listener(on_press=on_press) as listener:
            _listener = listener
            _listener.join()
    except KeyboardInterrupt:
        # Handled at application exit
        pass
    except Exception as e:
        print(f"\n{COLOR_STOPPED}[!] Listener Error: Failed to start keyboard hook. Details: {e}")


def stop_logging():
    """
    Handles logging termination cleanup and displays exit instructions.
    """
    # The listener automatically exits when on_press returns False
    print(f"\n\n{COLOR_STOPPED}Monitoring stopped.")
    print(f"{COLOR_SUCCESS}Logs saved successfully.")
