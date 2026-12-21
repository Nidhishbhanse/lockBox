# lockBox

A terminal-based cybersecurity workbench built with Python.

lockBox is a desktop application for exploring password security,
cryptographic hashing, password strength and theoretical search-space
analysis through an interactive terminal interface.

## Features

- MD5, SHA-1 and SHA-256 hash generation
- Password strength analysis
- Password cracking time estimation
- Brute-force simulation
- Dictionary attack simulation
- Embedded analytics
- Command history and autocomplete
- Integrated command guide

## Screenshots

### Terminal Interface
![Terminal](screenshots/terminal.png)

### Cryptographic Hashing
![Hashing](screenshots/hashing.png)

### Password Security
![Password Security](screenshots/password-security.png)

### Analytics
![Analytics](screenshots/analytics.png)


## Technology Stack

- Python
- CustomTkinter
- Tkinter
- Matplotlib
- hashlib
- Monaspace Neon

## Installation

### Prerequisites

- Windows (the application currently uses Windows-specific font loading)
- Python 3 with Tkinter support
- Git, if cloning from the command line

Clone the repository and enter the project folder:

```bash
git clone https://github.com/Nidhishbhanse/lockBox.git
cd lockBox
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

## Available Commands

| Command | Description |
| --- | --- |
| `help` | Display available commands |
| `hash` | Generate cryptographic hashes |
| `strength` | Analyze password strength |
| `estimate` | Estimate search space and cracking time |
| `brute` | Run a brute-force simulation |
| `dictionary` | Run a dictionary attack simulation |
| `analytics` | Display analytics |
| `clear` | Clear terminal output |
| `version` | Display application version |
| `exit` | Close the application |

## Command Examples

Enter these commands at the `.lockBox_>` prompt after launching the application:

```text
help
hash sha256 hello
strength DemoOnly123!
estimate alnum 12
version
```

Use the Up and Down arrow keys to navigate command history and Tab to autocomplete a command name.

## Disclaimer

This project is intended for educational purposes.
Use fictional sample passwords and avoid entering real credentials. Commands and their input are visible in the terminal and retained in session history; `clear` only clears the displayed output.
Attack simulations use fictional samples.
Estimated cracking times are theoretical, not actual benchmarks.

## Credits

Monaspace Neon by GitHub, licensed under the SIL Open Font License 1.1.
The font license is available in `fonts/LICENSE.txt`.

## Version

1.0.0