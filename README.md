# Simple Keylogger

## Overview
This is a basic keylogger program written in Python using the `pynput` library. It captures keystrokes and logs them to a file (`keylog.txt`) with timestamps. The program is designed for educational purposes to demonstrate keylogging functionality.

**Ethical Warning**: Keyloggers can be used to monitor systems **only with explicit user consent**. Unauthorized use is illegal and unethical. Always obtain permission from the system owner or user before deploying this software, and ensure compliance with local laws and regulations.

## Requirements
- Python 3.x
- `pynput` library (`pip install pynput`)

## Setup
1. Clone or download this repository.
2. Install the required library:
   ```bash
   pip install pynput
   ```
3. Ensure you have write permissions in the directory where the script will create `keylog.txt`.

## Usage
1. Run the script:
   ```bash
   python Keylogger.py
   ```
2. The program will start capturing keystrokes and saving them to `keylog.txt` in the same directory.
3. Press the `Esc` key to stop the keylogger.
4. Open `keylog.txt` to view the logged keystrokes, which include timestamps and both printable characters and special keys (e.g., `Key.space`, `Key.enter`).

## File Structure
- `Keylogger.py`: The main Python script for the keylogger.
- `keylog.txt`: The output file where keystrokes are logged (created when the script runs).
- `README.md`: This file.
- `.gitignore`: File to exclude unnecessary files from version control.

## Notes
- The keylogger logs both printable characters (e.g., letters, numbers) and special keys (e.g., space, enter, shift).
- The log file (`keylog.txt`) is appended to each time the script runs, preserving previous logs.
- Modify the `log_dir` variable in `Keylogger.py` if you want to save the log file to a specific directory.

## Ethical Considerations
This software is provided for **educational purposes only**. Unauthorized keylogging is a violation of privacy and may be illegal in many jurisdictions. Always obtain explicit consent from all parties involved before using this software. The author is not responsible for any misuse of this program.

## License
This project is licensed under the MIT License. See the LICENSE file for details (if applicable).