def handle_command(text, sender_username, config):
    prefix = config.get("prefix", "!")
    if not text.startswith(prefix):
        return None
    
    cmd = text[len(prefix):].strip().lower()
    
    if cmd == "ping":
        return "Pong! 🏓"
    
    elif cmd == "help":
        return f"Available commands:\n{prefix}ping\n{prefix}help\n{prefix}prefix\n{prefix}admin"
    
    elif cmd == "prefix":
        return f"Current prefix is: {prefix}"
    
    elif cmd == "admin":
        admin = config.get("admin_username", "Not set")
        return f"Admin is: @{admin}"
    
    return None
