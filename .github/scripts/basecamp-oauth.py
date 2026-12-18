#!/usr/bin/env python3
"""One-time setup for the Basecamp Activity workflow's cards.

Asks for your Basecamp integration's client ID and secret, opens Basecamp to
authorise it, catches the redirect on http://localhost:8765/callback, swaps the
code for a refresh token and stores all three as repo secrets with `gh secret
set`. Nothing secret is printed.

Run from the repo root:  python3 .github/scripts/basecamp-oauth.py
"""
import getpass
import http.server
import json
import subprocess
import sys
import urllib.parse
import urllib.request
import webbrowser

REDIRECT_URI = "http://localhost:8765/callback"

client_id = input("Basecamp integration Client ID: ").strip()
client_secret = getpass.getpass("Basecamp integration Client Secret (hidden): ").strip()
if not client_id or not client_secret:
    sys.exit("Both are needed.")

code_holder = {}


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        query = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        code_holder["code"] = query.get("code", [""])[0]
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(b"Basecamp authorised. You can close this tab and go back to the terminal.")

    def log_message(self, *args):
        pass


auth_url = "https://launchpad.37signals.com/authorization/new?" + urllib.parse.urlencode(
    {"type": "web_server", "client_id": client_id, "redirect_uri": REDIRECT_URI}
)
print("\nOpening Basecamp in your browser. Click 'Yes, I'll allow access'.")
print("If it doesn't open, visit:\n" + auth_url + "\n")
webbrowser.open(auth_url)

server = http.server.HTTPServer(("127.0.0.1", 8765), Handler)
while "code" not in code_holder:
    server.handle_request()
server.server_close()
if not code_holder["code"]:
    sys.exit("No authorisation code came back.")

data = urllib.parse.urlencode(
    {
        "type": "web_server",
        "client_id": client_id,
        "client_secret": client_secret,
        "redirect_uri": REDIRECT_URI,
        "code": code_holder["code"],
    }
).encode()
with urllib.request.urlopen(
    urllib.request.Request("https://launchpad.37signals.com/authorization/token", data=data, method="POST")
) as response:
    refresh_token = json.load(response).get("refresh_token")
if not refresh_token:
    sys.exit("Basecamp didn't return a refresh token.")

for name, value in (
    ("BASECAMP_CLIENT_ID", client_id),
    ("BASECAMP_CLIENT_SECRET", client_secret),
    ("BASECAMP_REFRESH_TOKEN", refresh_token),
):
    subprocess.run(["gh", "secret", "set", name], input=value, text=True, check=True)

print("\nDone: BASECAMP_CLIENT_ID, BASECAMP_CLIENT_SECRET and BASECAMP_REFRESH_TOKEN are set.")
print("New repo activity will now add cards to Done in the Card Table.")
