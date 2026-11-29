import os
import threading
import time
from http.server import BaseHTTPRequestHandler, HTTPServer


def serve():
    port = int(os.environ.get("PORT", "10000"))

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"IG test is running")

        def log_message(self, *args):
            pass

    HTTPServer(("0.0.0.0", port), Handler).serve_forever()


threading.Thread(target=serve, daemon=True).start()

from instagrapi import Client


def main():
    sessionid = os.environ.get("IG_SESSIONID", "").strip()
    if not sessionid:
        print("ERROR: IG_SESSIONID is empty")
        return

    client = Client()
    try:
        client.login_by_sessionid(sessionid)
        print("LOGIN OK")

        info = client.account_info()
        print("Logged in as:", info.username)

        threads = client.direct_threads(amount=10)
        for thread in threads:
            print(
                "THREAD:",
                thread.id,
                "| group:",
                getattr(thread, "is_group", None),
                "| title:",
                getattr(thread, "thread_title", None),
                "| users:",
                len(getattr(thread, "users", []) or []),
            )
    except Exception as err:
        print("FAILED:", type(err).__name__, str(err)[:300])


main()

while True:
    time.sleep(3600)
