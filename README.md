🎵 Zvuk Track Link Extractor (Parser)

📝 Description

This Python script is designed to automatically extract full URL links to individual tracks from Zvuk.com playlists or album pages.
Shutterstock

Открыть

The script performs dynamic web scraping using Selenium because the track listings are loaded via JavaScript.

The Core Function: After successfully extracting all track links, the script formats them into a single, space-separated string. This formatted string is then automatically copied to your system's clipboard for convenience.

Example Output (copied to clipboard):

https://zvuk.com/track/123456 https://zvuk.com/track/789012 https://zvuk.com/track/345678 ...

⚙️ Requirements & Installation

The script requires Python 3.x. We recommend using a Virtual Environment (venv) for installation.

1. Setup Dependencies

Create a requirements.txt file containing all necessary libraries:
Plaintext

selenium
beautifulsoup4
requests
pyperclip
webdriver-manager

Then, install them:
Bash

# 1. Create and activate the virtual environment
python3 -m venv parser_env
source parser_env/bin/activate

# 2. Install all required libraries
pip install -r requirements.txt

2. System Requirements

    Browser: Install Mozilla Firefox.

    Driver: The webdriver-manager library handles the automatic download and configuration of geckodriver.

    Linux Clipboard Tool: For automatic copying to the clipboard, ensure you have xclip or xsel installed (e.g., sudo apt install xclip).

🚀 Usage

    Save your code into a file named parser.py.

    Activate your virtual environment: source parser_env/bin/activate.

    Run the script from your terminal:
    Bash

    python parser.py

    Input the URL: The script will prompt you to enter the full Zvuk URL.

    Paste: The final string of links is copied to your clipboard.

⚠️ Troubleshooting

Issue	Cause	Solution
PyperclipException	Missing system clipboard utility.	Install xclip or xsel.
FileNotFoundError: geckodriver	Driver was not found in PATH or by webdriver-manager.	Ensure webdriver-manager is installed and try running again.
Script finds 0 links	Content was not fully loaded by JavaScript.	Increase the WebDriverWait time in parser.py.
