#!/usr/bin/env python3
"""Open vault notes from clients that only allow HTTP(S) links."""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
from pathlib import Path, PurePosixPath
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.error import URLError
from urllib.parse import parse_qs, quote, urlsplit
from urllib.request import ProxyHandler, build_opener


HOST = "127.0.0.1"
VAULT_ROOT = Path(__file__).resolve().parents[3]
VAULT_NAME = VAULT_ROOT.name
VAULT_ID = hashlib.sha256(str(VAULT_ROOT).encode()).hexdigest()[:16]
PORT = int(os.environ.get("OBSIDIAN_BRIDGE_PORT", 28000 + int(VAULT_ID, 16) % 10000))
SERVICE_NAME = "obsidian-link-bridge"


def normalize_note_path(raw_path: str) -> str:
    if not raw_path or "\0" in raw_path:
        raise ValueError("missing note path")

    relative = PurePosixPath(raw_path)
    if relative.is_absolute() or ".." in relative.parts:
        raise ValueError("note path must stay inside the vault")
    if relative.suffix.lower() != ".md":
        raise ValueError("only Markdown notes are supported")

    target = (VAULT_ROOT / Path(*relative.parts)).resolve()
    try:
        target.relative_to(VAULT_ROOT.resolve())
    except ValueError as exc:
        raise ValueError("note path must stay inside the vault") from exc
    if not target.is_file():
        raise ValueError("note does not exist")

    return relative.as_posix()


def obsidian_uri(note_path: str) -> str:
    file_path = PurePosixPath(note_path).with_suffix("").as_posix()
    return (
        f"obsidian://open?vault={quote(VAULT_NAME, safe='')}"
        f"&file={quote(file_path, safe='')}"
    )


def bridge_url(note_path: str) -> str:
    return f"http://{HOST}:{PORT}/open?file={quote(note_path, safe='')}"


class BridgeHandler(BaseHTTPRequestHandler):
    server_version = "ObsidianLinkBridge/1.0"

    def log_message(self, format_string: str, *args: object) -> None:
        # Keep note names out of access logs.
        return

    def send_text(
        self,
        status: int,
        body: str,
        content_type: str = "text/plain; charset=utf-8",
    ) -> None:
        payload = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(payload)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(payload)

    def do_GET(self) -> None:  # noqa: N802 - BaseHTTPRequestHandler API
        request = urlsplit(self.path)

        if request.path == "/health":
            self.send_text(
                200,
                json.dumps(
                    {
                        "service": SERVICE_NAME,
                        "vault": VAULT_ID,
                    }
                ),
                "application/json; charset=utf-8",
            )
            return

        if request.path != "/open":
            self.send_text(404, "Not found")
            return

        raw_path = parse_qs(request.query, keep_blank_values=True).get(
            "file", [""]
        )[0]
        try:
            note_path = normalize_note_path(raw_path)
        except ValueError as exc:
            self.send_text(400, str(exc))
            return

        target_uri = obsidian_uri(note_path)
        safe_uri = html.escape(target_uri, quote=True)
        payload = (
            "<!doctype html><meta charset=\"utf-8\">"
            "<title>Open in Obsidian</title>"
            f"<p><a href=\"{safe_uri}\">Open this note in Obsidian</a></p>"
        ).encode("utf-8")
        self.send_response(302)
        self.send_header("Location", target_uri)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(payload)


class BridgeServer(ThreadingHTTPServer):
    allow_reuse_address = True


def health() -> bool:
    try:
        with build_opener(ProxyHandler({})).open(f"http://{HOST}:{PORT}/health", timeout=0.3) as response:
            if response.status != 200:
                return False
            payload = json.loads(response.read().decode("utf-8"))
    except (OSError, URLError, ValueError, json.JSONDecodeError):
        return False
    return payload == {"service": SERVICE_NAME, "vault": VAULT_ID}


def ensure_running() -> None:
    if not health():
        raise RuntimeError("No bridge for this vault. Start it with serve.")


def serve() -> None:
    with BridgeServer((HOST, PORT), BridgeHandler) as server:
        print(f"{SERVICE_NAME} listening on http://{HOST}:{PORT}", flush=True)
        server.serve_forever()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("serve", help="run the bridge in the foreground")
    subparsers.add_parser("ensure", help="verify the bridge for this vault")
    subparsers.add_parser("status", help="check whether the bridge is ready")
    url_parser = subparsers.add_parser(
        "url", help="print a clickable local URL for a vault note"
    )
    url_parser.add_argument("note", help="vault-relative Markdown path")
    args = parser.parse_args()

    try:
        if args.command == "serve":
            serve()
        elif args.command == "ensure":
            ensure_running()
            print(f"ready http://{HOST}:{PORT}")
        elif args.command == "status":
            if not health():
                print("stopped")
                return 1
            print(f"ready http://{HOST}:{PORT}")
        elif args.command == "url":
            note_path = normalize_note_path(args.note)
            ensure_running()
            print(bridge_url(note_path))
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
