import json
import os

def load_json(filepath):
    if not os.path.exists(filepath):
        return {}
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def get_reply(text, replies_data):
    text_lower = text.lower().strip()
    # যদি মেসেজের ভেতর কী-ওয়ার্ড থাকে
    for key, reply in replies_data.items():
        if key in text_lower:
            return reply
    return None
