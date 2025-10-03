# Leak Check Bot - Discord Version

Leak Checker is a Python script that checks a list of emails against the **Leak Lookup API** and sends the results to a **Discord webhook**. This script is ideal for friends that want automated alerts when an email appears in leaks.

---

## Features

- Checks multiple emails for leaks using the Leak Lookup API.
- Handles **API rate limits** automatically (429 errors).
- Sends results directly to a Discord channel via webhook.
- Supports **dynamic payload formatting** for better readability.
- Securely loads sensitive keys from a `.env` file.

---

## Requirements

```bash
pip install requests python-dotenv discord-webhook
```

## Setup

Clone the repository:
```
git clone https://github.com/yourusername/leak-check-bot.git
cd leak-check-bot
```
   
Create a .env file in the project root:

- LEAK_LOOKUP_API_KEY=your_api_key_here
- DISCORD_WEBHOOK_URL=https://discordapp.com/api/webhooks/your_webhook_id/your_webhook_token

Add the emails you want to check in emails.txt, one per line.

## Usage

python leak_check_discord.py

The script will query the Leak Lookup API for each email.
Results are formatted and sent to the configured Discord channel.
Each request respects API rate limits to prevent 429 Too Many Requests.

**Important Notes**
- Leak Lookup API limit: Only 10 requests per day per API key.
- Exceeding this limit will result in 429 Too Many Requests.
- The script includes basic delays to reduce hitting rate limits.
- Keep your .env file secure and do not commit it to version control.

**Customization**
- Modify build_discord_payload() to change message formatting.
- Add color codes or Markdown styling to make Discord messages more readable.
- Adjust sleep delays in LeakLookup.send_request() to better respect rate limits.

## License
This project is for educational and internal use only. Do not distribute your API key publicly.
