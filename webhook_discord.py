from discord_webhook import DiscordWebhook
from leak_lookup import LeakLookup
import datetime
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
DISCORD_WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL")
if not DISCORD_WEBHOOK_URL:
    raise ValueError("DISCORD_WEBHOOK_URL not found in .env")

def get_emails():
    with open('emails.txt') as file:
        data = file.readlines()
    return [email.strip() for email in data]

def research(emails):
    lookup = LeakLookup(emails)
    results = lookup.send_request()
    return results

def build_discord_payload(results):
    API_name = 'Leak Lookup'
    current_time = datetime.datetime.now()
    banner = f"\n### Leak Check Bot on {current_time}\nAPI used: **{API_name}**"
    pre_message = "Leak Check Results:\n"

    # Build message for Discord
    payload = banner + "\n" + pre_message + "\n"
    for r in results:
        for email, result in r.items():
            payload += f"[+] {email}: {result}\n"
    return payload

def send_to_webhook(payload):
    webhook = DiscordWebhook(url=DISCORD_WEBHOOK_URL, rate_limit_retry=True, content=payload)
    webhook.execute()

# ---------- Main ----------
emails = get_emails()
results = research(emails)
payload = build_discord_payload(results)
send_to_webhook(payload)
