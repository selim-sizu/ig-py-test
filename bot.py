import os
import time
import json
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
from instagrapi import Client

# ---------- ডামি পোর্ট সার্ভার (Render পোর্ট পেতে) ----------
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"bot alive")
    def log_message(self, *args):
        pass

def run_server():
    port = int(os.environ.get("PORT", 10000))
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()

threading.Thread(target=run_server, daemon=True).start()

# ---------- কনফিগ লোড ----------
with open('config.json', 'r', encoding='utf-8') as f:
    config = json.load(f)

with open('data/replies.json', 'r', encoding='utf-8') as f:
    replies_data = json.load(f)

prefix = config.get("prefix", "!")
admin_user = config.get("admin_username", "")

# ---------- লগইন (Cookie দিয়ে) ----------
cl = Client()
sessionid = os.environ.get("IG_SESSIONID")

if not sessionid:
    raise Exception("IG_SESSIONID সেট করা নেই")

cl.login_by_sessionid(sessionid)
print("✅ Cookie লগইন সফল")

# ---------- হেল্পার ----------
def get_reply(text):
    t = text.lower().strip()
    for k, v in replies_data.items():
        if k in t:
            return v
    return None

def handle_command(text, sender):
    if not text.startswith(prefix):
        return None
    cmd = text[len(prefix):].strip().lower()
    if cmd == "ping":
        return "Pong! 🏓"
    elif cmd == "help":
        return f"Commands:\n{prefix}ping\n{prefix}help\n{prefix}prefix\n{prefix}admin"
    elif cmd == "prefix":
        return f"Prefix: {prefix}"
    elif cmd == "admin":
        return f"Admin: @{admin_user}"
    return None

def process(text, sender):
    return handle_command(text, sender) or get_reply(text)

# ---------- মূল লুপ (পোলিং) ----------
print("🤖 বট চালু...")
seen = set()

while True:
    try:
        threads = cl.direct_threads(amount=20)
        print(f"🔍 মোট থ্রেড: {len(threads)}")
        for thread in threads:
            print(f"   থ্রেড {thread.id} | মেসেজ: {len(thread.messages)}")
            for msg in thread.messages[:5]:
                if msg.id in seen:
                    continue
                seen.add(msg.id)
                if msg.user_id == cl.user_id:
                    continue
                text = msg.text or ""
                sender = msg.user_id
                reply = process(text, sender)
                if reply:
                    cl.direct_send(reply, thread_ids=[thread.id])
                    print(f"↩️ {text} → {reply}")
        time.sleep(10)
    except Exception as e:
        print("⚠️ এরর:", e)
        time.sleep(20)
