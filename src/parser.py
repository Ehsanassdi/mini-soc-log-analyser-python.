# It takes one raw log line and safely extracts structured fields like timestamp, log level, user, and IP address into a dictionary.

def parse_log_line(log_line):
    data = {}

    # Timestamp
    data["timestamp"] = log_line[0:19]
    
    words = log_line.split()

    
    # Log level (INFO, ERROR, WARNING)
    if len(words) > 2:
        data["level"] = words[2]

    # IP address (after "from")
    if "from" in words:
        from_index = words.index('from')
        if from_index + 1 < len(words):
            data["IP"] = words[from_index + 1]

    # Username (after "User")
    if "User" in words:
        user_index = words.index('User')
        if user_index + 1 < len(words):
            data["user"] = words[user_index + 1]

    # Username (after "for") — only if not already set
    elif "for" in words:
        for_index = words.index("for")
        if for_index + 1 < len(words):
            data["user"] = words[for_index + 1]
            
    return data