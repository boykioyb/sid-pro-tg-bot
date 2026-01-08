"""Global Configuration"""
import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Telegram Bot Configuration
BOT_TOKEN = os.getenv("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")
CHANNEL_USERNAME = os.getenv("CHANNEL_USERNAME", "pk_oa")
CHANNEL_URL = os.getenv("CHANNEL_URL", "https://t.me/pk_oa")

# Admin Configuration
ADMIN_USER_ID = int(os.getenv("ADMIN_USER_ID", "123456789"))

# Points Configuration
VERIFY_COST = 1  # Points cost per verification
CHECKIN_REWARD = 1  # Daily check-in reward
INVITE_REWARD = 2  # Invite reward
REGISTER_REWARD = 1  # Registration reward

# Help Link
HELP_NOTION_URL = "https://rhetorical-era-3f3.notion.site/dd78531dbac745af9bbac156b51da9cc"
