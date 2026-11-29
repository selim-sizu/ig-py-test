import time
import json
from instagrapi import Client
from utils.helpers import load_json
from handlers.command_handler import handle_command
from handlers.message_handler import handle_message

# কনফিগ লোড
config = load_json('config.json')
replies_data = load_json('data/replies.json')

cl = Client()

# লগইন (প্রথমবার সেশন সেভ করবে, পরেরবার সেশন লোড করবে)
try:
    cl.load_settings(config['session_file'])
    cl.login(config['admin_username'], "YOUR_PASSWORD_HERE") # পাসওয়ার্ড দিন
except:
    cl.login(config['admin_username'], "YOUR_PASSWORD_HERE")
    cl.dump_settings(config['session_file'])

print("Bot started...")

# নোট: instagrapi-তে সরাসরি গ্রুপ মেসেজ লিসেন করার সরল মেথড নেই। 
# নিচের লজিকটি আপনার প্রয়োজন অনুযায়ী অ্যাডজাস্ট করতে হবে (যেমন ডাইরেক্ট থ্রেড চেক করা)।
# এটি একটি সিমুলেশন লুপ যা মেসেজ প্রসেস করতে সাহায্য করবে।

def process_incoming_message(text, sender_username):
    # ১. কমান্ড চেক
    cmd_reply = handle_command(text, sender_username, config)
    if cmd_reply:
        return cmd_reply
    
    # ২. নরমাল রিপ্লাই চেক
    normal_reply = handle_message(text, replies_data)
    if normal_reply:
        return normal_reply
    
    return None

# ডেমো টেস্ট (এখানে আসল মেসেজ রিসিভ লজিক বসাতে হবে)
# while True:
#     # নতুন মেসেজ চেক করার লজিক
#     # msg = get_latest_message()
#     # if msg:
#     #     reply = process_incoming_message(msg.text, msg.user)
#     #     if reply:
#     #         cl.direct_send(reply, thread_ids=[msg.thread_id])
#     time.sleep(5)
