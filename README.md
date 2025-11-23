🎵 Zvuk Track Link Extractor (Parser)

📝 Description

This Python script is designed to automatically extract full URL links to individual tracks from Zvuk.com playlists or album pages.

The script performs dynamic web scraping using Selenium because the track listings are loaded via JavaScript, not directly in the initial HTML.

The Core Function: After successfully extracting all track links, the script formats them into a single, space-separated string. This formatted string is then automatically copied to your system's clipboard for easy transfer to any command-line tool or text file.

Example Output (copied to clipboard):

https://zvuk.com/track/123456 https://zvuk.com/track/789012 https://zvuk.com/track/345678 ...

⚙️ Requirements & Installation

The script requires Python 3.x and several libraries.

1. Setup Dependencies

It is strongly recommended to use a Virtual Environment (venv).
Bash

# 1. Create and activate the virtual environment
python3 -m venv parser_env
source parser_env/bin/activate

# 2. Install all required libraries
pip install selenium beautifulsoup4 requests pyperclip webdriver-manager

2. System Requirements

For Selenium to work, you must have the following installed:

    Browser: Install Mozilla Firefox.

    Driver: The webdriver-manager library (installed above) will automatically download and configure the necessary geckodriver, so no manual setup is required.

    Linux Clipboard Tool: For automatic copying to the clipboard to work, you may need a system utility like xclip or xsel.
    Bash

    # For Debian/Ubuntu/Mint
    sudo apt install xclip

🚀 Usage

    Save the Python code into a file named parser.py.

    Activate your virtual environment: source parser_env/bin/activate.

    Run the script from your terminal:
    Bash

    python parser.py

    Input the URL: The script will prompt you to enter the full URL of the Zvuk playlist or album:

    Please, enter the full URL of the Zvuk page (playlist, album): [Your URL Here]

    Get the Result: Upon successful completion, the space-separated string of links will be automatically copied to your clipboard. You will also see the result in the console.

    ✅ SUCCESS! Found 42 links.
    ---
    📋 **The string of links has been COPIED to your clipboard!**
    ---

    **Full link string for manual copy (CTRL+C):**
    https://zvuk.com/track/ID1 https://zvuk.com/track/ID2 ...

    Paste: You can now paste the copied string wherever you need it (e.g., into another command-line tool or text editor).

⚠️ Troubleshooting

Issue	Cause	Solution
FileNotFoundError: geckodriver	The driver was not found.	Ensure webdriver-manager is installed. If the problem persists, confirm Firefox is installed correctly.
PyperclipException	Missing system utility (xclip/xsel) required for clipboard interaction.	Install xclip (sudo apt install xclip) or xsel. Alternatively, manually copy the string displayed in the console.
Script finds 0 links	Content was not fully loaded by JavaScript, or HTML structure changed.	Check the console for any Selenium errors. If no errors, the site's structure might have changed.
4xx/5xx error	The server actively blocked the automated request.	Pause and retry later, or check if the URL requires login to view the content.