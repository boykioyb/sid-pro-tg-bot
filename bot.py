"""Telegram Bot Main Program"""
import logging
from functools import partial

from telegram.ext import Application, CommandHandler

from config import BOT_TOKEN
from database_mysql import Database
from handlers.user_commands import (
    start_command,
    about_command,
    help_command,
    balance_command,
    checkin_command,
    invite_command,
    use_command,
)
from handlers.verify_commands import (
    verify_command,
    verify2_command,
    verify3_command,
    verify4_command,
    getV4Code_command,
)
from handlers.admin_commands import (
    addbalance_command,
    block_command,
    white_command,
    blacklist_command,
    genkey_command,
    listkeys_command,
    broadcast_command,
)

# Configure logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


async def error_handler(update: object, context) -> None:
    """Global error handler"""
    logger.exception("Exception while handling an update: %s", context.error, exc_info=context.error)


def main():
    """Main function"""
    # Initialize database
    db = Database()

    # Create application - Enable concurrency
    application = (
        Application.builder()
        .token(BOT_TOKEN)
        .concurrent_updates(True)
        .post_init(post_init)  # Register init hook
        .build()
    )


async def post_init(application: Application) -> None:
    """Init hook: Set command menu"""
    from telegram import BotCommand
    
    # 1. Default/User command menu
    user_commands = [
        BotCommand("start", "Start & Register"),
        BotCommand("balance", "Check Balance"),
        BotCommand("qd", "Daily Check-in"),
        BotCommand("invite", "Get Invite Link"),
        BotCommand("use", "Redeem Key Code"),
        BotCommand("verify4", "Bolt.new Teacher Verify"),
        BotCommand("verify3", "Spotify Student Verify"),
        BotCommand("verify", "Gemini One Pro Verify"),
        BotCommand("verify2", "ChatGPT Teacher K12 Verify"),
        BotCommand("help", "Help & Pricing"),
        BotCommand("about", "About Bot"),
    ]
    await application.bot.set_my_commands(user_commands)
    
    # 2. Admin command menu (Visible only to admins)
    admin_commands = user_commands + [
        BotCommand("addbalance", "Add/Deduct Balance"),
        BotCommand("genkey", "Generate Key"),
        BotCommand("listkeys", "List Keys"),
        BotCommand("block", "Block User"),
        BotCommand("white", "Unblock User"),
        BotCommand("blacklist", "View Blacklist"),
        BotCommand("broadcast", "Broadcast Message"),
    ]
    
    # Get Admin ID and set exclusive menu
    from config import ADMIN_USER_ID
    if ADMIN_USER_ID:
        try:
            from telegram import BotCommandScopeChat
            await application.bot.set_my_commands(
                admin_commands, 
                scope=BotCommandScopeChat(chat_id=ADMIN_USER_ID)
            )
            logger.info(f"Exclusive menu set for admin {ADMIN_USER_ID}")
        except Exception as e:
            logger.error(f"Failed to set admin menu: {e}")

    logger.info("Bot command menu setup complete")

    # Register user commands (Use partial to pass db arg)
    application.add_handler(CommandHandler("start", partial(start_command, db=db)))
    application.add_handler(CommandHandler("about", partial(about_command, db=db)))
    application.add_handler(CommandHandler("help", partial(help_command, db=db)))
    application.add_handler(CommandHandler("balance", partial(balance_command, db=db)))
    application.add_handler(CommandHandler("qd", partial(checkin_command, db=db)))
    application.add_handler(CommandHandler("invite", partial(invite_command, db=db)))
    application.add_handler(CommandHandler("use", partial(use_command, db=db)))

    # Register verify commands
    application.add_handler(CommandHandler("verify", partial(verify_command, db=db)))
    application.add_handler(CommandHandler("verify2", partial(verify2_command, db=db)))
    application.add_handler(CommandHandler("verify3", partial(verify3_command, db=db)))
    application.add_handler(CommandHandler("verify4", partial(verify4_command, db=db)))
    application.add_handler(CommandHandler("getV4Code", partial(getV4Code_command, db=db)))

    # Register admin commands
    application.add_handler(CommandHandler("addbalance", partial(addbalance_command, db=db)))
    application.add_handler(CommandHandler("block", partial(block_command, db=db)))
    application.add_handler(CommandHandler("white", partial(white_command, db=db)))
    application.add_handler(CommandHandler("blacklist", partial(blacklist_command, db=db)))
    application.add_handler(CommandHandler("genkey", partial(genkey_command, db=db)))
    application.add_handler(CommandHandler("listkeys", partial(listkeys_command, db=db)))
    application.add_handler(CommandHandler("broadcast", partial(broadcast_command, db=db)))

    # Register error handler
    application.add_error_handler(error_handler)

    logger.info("Bot starting...")
    application.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()
