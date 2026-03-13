# open_with_sheets

A command-line tool that opens a CSV file in Google Sheets. It creates a new Google Spreadsheet, imports the CSV data into it, and opens it in your browser.

## Quick Start

```bash
# 1. Clone and set up
git clone https://github.com/YOUR_USERNAME/open_with_sheets.git
cd open_with_sheets
./setup

# 2. Configure Google credentials (one-time)
#    Follow the instructions printed by setup

# 3. Use it
open_with_sheets data.csv
```

## How It Works

1. Reads the CSV file locally
2. Authenticates with Google (opens a browser window on first use)
3. Creates a new Google Sheet named after the CSV file
4. Uploads all the CSV data into the sheet
5. Opens the new spreadsheet in your browser

## Setup

### Prerequisites

- [uv](https://docs.astral.sh/uv/) (Python package manager)
- A Google Cloud project with the Sheets API and Drive API enabled

### Google Credentials (One-Time)

1. Go to [Google Cloud Console](https://console.cloud.google.com/) and create a new project (or select an existing one)
2. Enable the required APIs — search for and enable both:
   - [Google Sheets API](https://console.cloud.google.com/apis/library/sheets.googleapis.com)
   - [Google Drive API](https://console.cloud.google.com/apis/library/drive.googleapis.com)
3. Configure the **OAuth consent screen** (this must be done before creating credentials):
   - Go to [APIs & Services → OAuth consent screen](https://console.cloud.google.com/auth/audience)
   - Click **Get Started**
   - Enter an **App name** (e.g. "open_with_sheets"), your **email** for support contact, and your **email** for developer contact
   - For **Audience**, select **External**
   - Accept the defaults for the remaining steps and save
4. Create OAuth credentials:
   - Go to [APIs & Services → Credentials](https://console.cloud.google.com/apis/credentials)
   - Click **Create Credentials** → **OAuth client ID**
   - Select **Desktop application** as the application type
   - Click **Create**
5. Download the credentials JSON (click the download icon next to your new client ID) and save it as:
   ```
   ~/.config/open_with_sheets/credentials.json
   ```

### Install

Run the setup script to add `open_with_sheets` to your PATH:

```bash
./setup
```

This symlinks the executable to `~/.local/bin/` and adds that directory to your PATH if needed.

### Authentication

The first time you run the tool, it will open a browser window asking you to authorize access to Google Sheets. After authorizing, a token is saved at `~/.config/open_with_sheets/token.json` so you won't need to authenticate again (the token auto-refreshes).

## Usage

```bash
open_with_sheets <csv_file>
```

The new spreadsheet will be created in your Google Drive and opened in your default browser.
