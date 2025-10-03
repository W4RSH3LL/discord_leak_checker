import requests
import time
import os
from dotenv import load_dotenv

# Load .env variables
load_dotenv()

class LeakLookup:
    def __init__(self, emails):
        self.emails = emails
        self.api_key = os.getenv("API_KEY")  # load from .env
        if not self.api_key:
            raise ValueError("API_KEY not found in .env")
        self.endpoint = "https://leak-lookup.com/api/search"

    def build_request(self, email):
        params = {
            "key": self.api_key,
            "type": "email_address",
            "query": email
        }
        return self.endpoint, params

    def send_request(self):
        responses = []
        for mail in self.emails:
            time.sleep(2)  # avoid hitting rate limits
            endpoint, params = self.build_request(mail)
            try:
                resp = requests.post(endpoint, data=params, timeout=15)
                resp.raise_for_status()
                data = resp.json()
                # Store only relevant info (message + email)
                responses.append({mail: data.get("message", data)})
            except Exception as e:
                responses.append({mail: f"Error: {e}"})
        return responses
