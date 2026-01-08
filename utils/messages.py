"""Message Templates"""
from config import CHANNEL_URL, VERIFY_COST, HELP_NOTION_URL


def get_welcome_message(full_name: str, invited_by: bool = False) -> str:
    """Get welcome message"""
    msg = (
        f"🎉 Welcome, {full_name}!\n"
        "You have successfully registered and received 1 point.\n"
    )
    if invited_by:
        msg += "Thanks for joining via an invite link. The inviter has received 2 points.\n"

    msg += (
        "\nThis bot can automatically complete SheerID verifications.\n"
        "Quick Start:\n"
        "/about - Learn about bot features\n"
        "/balance - Check point balance\n"
        "/help - View full command list\n\n"
        "Get more points:\n"
        "/qd - Daily check-in\n"
        "/invite - Invite friends\n"
        f"Join Channel: {CHANNEL_URL}"
    )
    return msg


def get_about_message() -> str:
    """Get about message"""
    return (
        "🤖 SheerID Auto Verification Bot\n"
        "\n"
        "Features:\n"
        "- Automatically complete SheerID Student/Teacher verification\n"
        "- Supports Gemini One Pro, ChatGPT Teacher K12, Spotify Student, YouTube Student, Bolt.new Teacher\n"
        "\n"
        "Get Points:\n"
        "- Register: +1 point\n"
        "- Daily Check-in: +1 point\n"
        "- Invite Friends: +2 points/person\n"
        "- Use Key Code (based on key rules)\n"
        f"- Join Channel: {CHANNEL_URL}\n"
        "\n"
        "How to use:\n"
        "1. Start verification on the website and copy the full verification link\n"
        "2. Send /verify, /verify2, /verify3, /verify4, or /verify5 with the link\n"
        "3. Wait for processing and view the result\n"
        "4. Bolt.new verification auto-retrieves the code. If needed, query manually with /getV4Code <verification_id>\n"
        "\n"
        "For more commands, send /help"
    )


def get_help_message(is_admin: bool = False) -> str:
    """Get help message"""
    msg = (
        "📖 SheerID Auto Verification Bot - Help\n"
        "\n"
        "User Commands:\n"
        "/start - Start (Register)\n"
        "/about - Learn about bot features\n"
        "/balance - Check point balance\n"
        "/qd - Daily check-in (+1 point)\n"
        "/invite - Generate invite link (+2 points/person)\n"
        "/use <key> - Redeem points with a key code\n"
        f"/verify <link> - Gemini One Pro Verification (-{VERIFY_COST} points)\n"
        f"/verify2 <link> - ChatGPT Teacher K12 Verification (-{VERIFY_COST} points)\n"
        f"/verify3 <link> - Spotify Student Verification (-{VERIFY_COST} points)\n"
        f"/verify4 <link> - Bolt.new Teacher Verification (-{VERIFY_COST} points)\n"
        f"/verify5 <link> - YouTube Student Premium Verification (-{VERIFY_COST} points)\n"
        "/getV4Code <verification_id> - Get Bolt.new reward code\n"
        "/help - View this help message\n"
        f"Verification failed? Check: {HELP_NOTION_URL}\n"
    )

    if is_admin:
        msg += (
            "\nAdmin Commands:\n"
            "/addbalance <user_id> <points> - Add points to user\n"
            "/block <user_id> - Block user\n"
            "/white <user_id> - Unblock user\n"
            "/blacklist - View blacklist\n"
            "/genkey <key> <points> [count] [days] - Generate key code\n"
            "/listkeys - View key code list\n"
            "/broadcast <text> - Broadcast message to all users\n"
        )

    return msg


def get_insufficient_balance_message(current_balance: int) -> str:
    """Get insufficient balance message"""
    return (
        f"Insufficient points! Need {VERIFY_COST} points, current balance: {current_balance} points.\n\n"
        "Ways to get points:\n"
        "- Daily Check-in /qd\n"
        "- Invite Friends /invite\n"
        "- Use Key Code /use <key>"
    )


def get_verify_usage_message(command: str, service_name: str) -> str:
    """Get verification usage message"""
    return (
        f"Usage: {command} <SheerID Link>\n\n"
        "Example:\n"
        f"{command} https://services.sheerid.com/verify/xxx/?verificationId=xxx\n\n"
        "How to get the link:\n"
        f"1. Visit the {service_name} verification page\n"
        "2. Start the verification process\n"
        "3. Copy the full URL from the browser address bar\n"
        f"4. Submit using the {command} command"
    )
