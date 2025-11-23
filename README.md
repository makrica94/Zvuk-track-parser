# 🎵 Zvuk Track Link Extractor (Parser)

##  Description

This Python script is designed to automatically extract full URL links to individual tracks from zvuk.com playlists or album pages.

The script performs dynamic web scraping using Selenium because the track listings are loaded via JavaScript.

The Core Function: After successfully extracting all track links, the script formats them into a single, space-separated string. This formatted string is then automatically copied to your system's clipboard for convenience.

Example Output (copied to clipboard):

https://zvuk.com/track/123456 https://zvuk.com/track/654321 ...

## 1. Create and activate the virtual environment
```
python3 -m venv parser_env
```
```
source parser_env/bin/activate
```

## 2. Install all required libraries in one command

⚙️ System Requirements

Browser: Install Mozilla Firefox.

Driver: The webdriver-manager library handles the automatic download and configuration of geckodriver.
Linux Clipboard Tool: For automatic copying to the clipboard, ensure you have xclip or xsel installed (e.g., sudo apt install xclip).
```
pip install selenium beautifulsoup4 requests pyperclip webdriver-manager
```

## 3. Usage

Save your code into a file named parser.py.
Activate your virtual environment:
```
source parser_env/bin/activate.
```
Run the script from your terminal:
```
python parser.py
```
Input the URL: The script will prompt you to enter the full Zvuk URL.

Paste: The final string of links is copied to your clipboard.
