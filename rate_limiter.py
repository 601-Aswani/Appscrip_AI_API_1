import time

RATE_LIMIT = 5  # requests
TIME_WINDOW = 60  # seconds

users = {}

def check_rate_limit(user: str):
    now = time.time()
    if user not in users:
        users[user] = []
    users[user] = [t for t in users[user] if now - t < TIME_WINDOW]
    if len(users[user]) >= RATE_LIMIT:
        return False
    users[user].append(now)
    return True
