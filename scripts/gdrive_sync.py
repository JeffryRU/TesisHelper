"""Sync thesis Markdown with Google Drive."""
import argparse
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload, MediaIoBaseDownload

load_dotenv()

SCOPES = ["https://www.googleapis.com/auth/drive"]
CREDS_FILE = "credentials.json"
TOKEN_FILE = "token.json"
EXPORTS_DIR = Path("exports")
THESIS_DIR = Path("thesis")


def get_service():
    creds = None
    if Path(TOKEN_FILE).exists():
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not Path(CREDS_FILE).exists():
                print(
                    f"Falta {CREDS_FILE}. Descárgalo desde Google Cloud Console → APIs & Services → Credentials.",
                    file=sys.stderr,
                )
                sys.exit(1)
            flow = InstalledAppFlow.from_client_secrets_file(CREDS_FILE, SCOPES)
            creds = flow.run_local_server(port=0)
        Path(TOKEN_FILE).write_text(creds.to_json())
    return build("drive", "v3", credentials=creds)


def download(file_id: str | None = None, dest: str | None = None) -> str:
    file_id = file_id or os.getenv("GDRIVE_FILE_ID")
    if not file_id:
        print("GDRIVE_FILE_ID no configurado en .env", file=sys.stderr)
        sys.exit(1)

    service = get_service()
    meta = service.files().get(fileId=file_id, fields="name,mimeType").execute()
    name = meta["name"]
    mime = meta["mimeType"]

    output = Path(dest) if dest else THESIS_DIR / (Path(name).stem + ".md")
    output.parent.mkdir(parents=True, exist_ok=True)

    if "google-apps.document" in mime:
        # Google Doc → exportar como Markdown
        request = service.files().export_media(fileId=file_id, mimeType="text/markdown")
    else:
        # Archivo ya en Markdown en Drive → descargar tal cual
        request = service.files().get_media(fileId=file_id)

    with open(output, "wb") as f:
        downloader = MediaIoBaseDownload(f, request)
        done = False
        while not done:
            _, done = downloader.next_chunk()

    print(f"Downloaded: {output}")
    return str(output)


def upload(local_path: str, folder_id: str | None = None) -> str:
    folder_id = folder_id or os.getenv("GDRIVE_FOLDER_ID")
    if not folder_id:
        print("GDRIVE_FOLDER_ID no configurado en .env", file=sys.stderr)
        sys.exit(1)

    service = get_service()
    p = Path(local_path)
    mime = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    media = MediaFileUpload(str(p), mimetype=mime)
    file_meta = {"name": p.name, "parents": [folder_id]}

    # Check if file already exists in folder
    existing = (
        service.files()
        .list(q=f"name='{p.name}' and '{folder_id}' in parents and trashed=false", fields="files(id)")
        .execute()
        .get("files", [])
    )

    if existing:
        result = (
            service.files()
            .update(fileId=existing[0]["id"], media_body=media)
            .execute()
        )
        print(f"Updated in Drive: {p.name} (id: {result['id']})")
    else:
        result = service.files().create(body=file_meta, media_body=media, fields="id").execute()
        print(f"Uploaded to Drive: {p.name} (id: {result['id']})")

    return result["id"]


def main() -> None:
    parser = argparse.ArgumentParser(description="Sync thesis with Google Drive")
    sub = parser.add_subparsers(dest="cmd", required=True)

    dl = sub.add_parser("download", help="Download thesis Markdown from Drive")
    dl.add_argument("--file-id", help="Google Drive file ID (overrides .env)")
    dl.add_argument("--dest", help="Destination path")

    ul = sub.add_parser("upload", help="Upload .docx to Drive")
    ul.add_argument("path", help="Local .docx file to upload")
    ul.add_argument("--folder-id", help="Drive folder ID (overrides .env)")

    args = parser.parse_args()

    if args.cmd == "download":
        download(args.file_id, args.dest)
    elif args.cmd == "upload":
        upload(args.path, args.folder_id)


if __name__ == "__main__":
    main()
