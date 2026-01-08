"""User Command Handlers"""
import logging
from typing import Optional

from telegram import Update
from telegram.ext import ContextTypes

from config import ADMIN_USER_ID
from database_mysql import Database
from utils.checks import reject_group_command
from utils.messages import (
    get_welcome_message,
    get_about_message,
    get_help_message,
)

logger = logging.getLogger(__name__)


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE, db: Database):
    """Handle /start command"""
    if await reject_group_command(update):
        return

    user = update.effective_user
    user_id = user.id
    username = user.username or ""
    full_name = user.full_name or ""

    # Return immediately if already initialized
    if db.user_exists(user_id):
        await update.message.reply_text(
            f"Welcome back, {full_name}!\n"
            "You have already initialized.\n"
            "Send /help to view available commands."
        )
        return

    # Invitation handling
    invited_by: Optional[int] = None
    if context.args:
        try:
            invited_by = int(context.args[0])
            if not db.user_exists(invited_by):
                invited_by = None
        except Exception:
            invited_by = None

    # Create user
    if db.create_user(user_id, username, full_name, invited_by):
        welcome_msg = get_welcome_message(full_name, bool(invited_by))
        await update.message.reply_text(welcome_msg)
    else:
        await update.message.reply_text("Registration failed, please try again later.")


async def about_command(update: Update, context: ContextTypes.DEFAULT_TYPE, db: Database):
    """Handle /about command"""
    if await reject_group_command(update):
        return

    await update.message.reply_text(get_about_message())


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE, db: Database):
    """Handle /help command"""
    if await reject_group_command(update):
        return

    user_id = update.effective_user.id
    is_admin = user_id == ADMIN_USER_ID
    await update.message.reply_text(get_help_message(is_admin))


async def balance_command(update: Update, context: ContextTypes.DEFAULT_TYPE, db: Database):
    """Handle /balance command"""
    if await reject_group_command(update):
        return

    user_id = update.effective_user.id

    if db.is_user_blocked(user_id):
        await update.message.reply_text("You are blocked and cannot use this feature.")
        return

    user = db.get_user(user_id)
    if not user:
        await update.message.reply_text("Please register with /start first.")
        return

    await update.message.reply_text(
        f"💰 Point Balance\n\nCurrent points: {user['balance']} points"
    )


async def checkin_command(update: Update, context: ContextTypes.DEFAULT_TYPE, db: Database):
    """Handle /qd check-in command"""
    user_id = update.effective_user.id

    # Temporarily disable check-in (fixing bugs)
    # await update.message.reply_text(
    #     "⚠️ Daily check-in is temporarily under maintenance\n\n"
    #     "Due to a bug, the check-in feature is temporarily disabled and is being fixed.\n"
    #     "It is expected to be restored soon. We apologize for any inconvenience.\n\n"
    #     "💡 You can earn points in the following ways:\n"
    #     "• Invite friends /invite (+2 points)\n"
    #     "• Redeem key code /use <code_key>"
    # )
    # return
    
    # ===== Code below is disabled =====
    if db.is_user_blocked(user_id):
        await update.message.reply_text("You are blocked and cannot use this feature.")
        return

    if not db.user_exists(user_id):
        await update.message.reply_text("Please register with /start first.")
        return

    # Level 1 check: Check at the command handler level
    if not db.can_checkin(user_id):
        await update.message.reply_text("❌ You have already checked in today, please come back tomorrow.")
        return

    # Level 2 check: Check at the database level (SQL atomic operation)
    if db.checkin(user_id):
        user = db.get_user(user_id)
        await update.message.reply_text(
            f"✅ Check-in successful!\nPoints earned: +1\nCurrent points: {user['balance']} points"
        )
    else:
        # If database returns False, it means already checked in today (double safety)
        await update.message.reply_text("❌ You have already checked in today, please come back tomorrow.")


async def invite_command(update: Update, context: ContextTypes.DEFAULT_TYPE, db: Database):
    """Handle /invite command"""
    if await reject_group_command(update):
        return

    user_id = update.effective_user.id

    if db.is_user_blocked(user_id):
        await update.message.reply_text("You are blocked and cannot use this feature.")
        return

    if not db.user_exists(user_id):
        await update.message.reply_text("Please register with /start first.")
        return

    bot_username = context.bot.username
    invite_link = f"https://t.me/{bot_username}?start={user_id}"

    await update.message.reply_text(
        f"🎁 Your exclusive invite link:\n{invite_link}\n\n"
        "You will earn 2 points for every user who registers successfully."
    )


async def use_command(update: Update, context: ContextTypes.DEFAULT_TYPE, db: Database):
    """Handle /use command - Redeem key code"""
    if await reject_group_command(update):
        return

    user_id = update.effective_user.id

    if db.is_user_blocked(user_id):
        await update.message.reply_text("You are blocked and cannot use this feature.")
        return

    if not db.user_exists(user_id):
        await update.message.reply_text("Please register with /start first.")
        return

    if not context.args:
        await update.message.reply_text(
            "Usage: /use <key_code>\n\nExample: /use wandouyu"
        )
        return

    key_code = context.args[0].strip()
    result = db.use_card_key(key_code, user_id)

    if result is None:
        await update.message.reply_text("Key code does not exist, please check and try again.")
    elif result == -1:
        await update.message.reply_text("Key code usage limit reached.")
    elif result == -2:
        await update.message.reply_text("Key code has expired.")
    elif result == -3:
        await update.message.reply_text("You have already used this key code.")
    else:
        user = db.get_user(user_id)
        await update.message.reply_text(
            f"Key used successfully!\nPoints earned: {result}\nCurrent points: {user['balance']}"
        )
