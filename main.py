#!/usr/bin/env python3
"""Open a CSV file in Google Sheets by importing it into a new spreadsheet."""

import csv
import os
import sys
import webbrowser
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/spreadsheets", "https://www.googleapis.com/auth/drive.file"]
CONFIG_DIR = Path.home() / ".config" / "open_with_sheets"
TOKEN_PATH = CONFIG_DIR / "token.json"
CREDENTIALS_PATH = CONFIG_DIR / "credentials.json"


def get_credentials() -> Credentials:
    """Get or refresh Google API credentials. Tokens are saved for reuse."""
    creds = None

    if TOKEN_PATH.exists():
        creds = Credentials.from_authorized_user_file(str(TOKEN_PATH), SCOPES)

    if creds and creds.expired and creds.refresh_token:
        creds.refresh(Request())
    elif not creds or not creds.valid:
        if not CREDENTIALS_PATH.exists():
            print(f"Error: Google OAuth credentials not found at {CREDENTIALS_PATH}")
            print()
            print("To set up credentials:")
            print("  1. Go to https://console.cloud.google.com/apis/credentials")
            print("  2. Create a project (or select an existing one)")
            print("  3. Enable the Google Sheets API and Google Drive API")
            print("  4. Create OAuth 2.0 Client ID credentials (Desktop application)")
            print("  5. Download the JSON file and save it as:")
            print(f"     {CREDENTIALS_PATH}")
            print()
            print("Or run the 'setup' script for guided instructions.")
            sys.exit(1)

        flow = InstalledAppFlow.from_client_secrets_file(str(CREDENTIALS_PATH), SCOPES)
        creds = flow.run_local_server(port=0)

    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    TOKEN_PATH.write_text(creds.to_json())
    return creds


def read_csv(csv_path: str) -> list[list[str]]:
    """Read a CSV file and return rows as a list of lists."""
    with open(csv_path, newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        return list(reader)


def create_sheet_with_data(creds: Credentials, title: str, rows: list[list[str]]) -> str:
    """Create a new Google Sheet, populate it with data, and return its URL."""
    sheets_service = build("sheets", "v4", credentials=creds)

    spreadsheet = sheets_service.spreadsheets().create(
        body={"properties": {"title": title}}
    ).execute()

    spreadsheet_id = spreadsheet["spreadsheetId"]
    url = spreadsheet["spreadsheetUrl"]

    if rows:
        max_cols = max(len(row) for row in rows)
        padded = [row + [""] * (max_cols - len(row)) for row in rows]

        sheets_service.spreadsheets().values().update(
            spreadsheetId=spreadsheet_id,
            range="A1",
            valueInputOption="RAW",
            body={"values": padded},
        ).execute()

    return url


def main():
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        print(f"Usage: {sys.argv[0]} <csv_file>")
        sys.exit(0 if sys.argv[1:] in (["--help"], ["-h"]) else 1)

    csv_path = sys.argv[1]

    if not os.path.isfile(csv_path):
        print(f"Error: File not found: {csv_path}")
        sys.exit(1)

    csv_file = Path(csv_path)
    title = csv_file.stem

    print(f"Reading {csv_path}...")
    rows = read_csv(csv_path)
    print(f"Read {len(rows)} rows.")

    print("Authenticating with Google...")
    creds = get_credentials()

    print(f"Creating Google Sheet '{title}'...")
    url = create_sheet_with_data(creds, title, rows)

    print(f"Opening: {url}")
    webbrowser.open(url)


if __name__ == "__main__":
    main()
