"""
Loulou Support Bot
-------------------
A production-ready Telegram bot built with python-telegram-bot (v20+),
designed for deployment on Render.com.

Author: Loulou Digital Hub
"""

import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

# -----------------------------------------------------------------------
# LOGGING CONFIGURATION
# -----------------------------------------------------------------------
# Logs are printed to stdout so that Render.com (and other hosts) can
# capture them in the deployment logs dashboard.
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger("LoulouSupportBot")

# -----------------------------------------------------------------------
# ENVIRONMENT VARIABLES
# -----------------------------------------------------------------------
# The bot token MUST be stored as an environment variable, never hardcoded.
# On Render.com, set this in the "Environment" tab of your service.
BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")

if not BOT_TOKEN:
    logger.error("TELEGRAM_BOT_TOKEN environment variable is not set!")
    raise RuntimeError(
        "Missing TELEGRAM_BOT_TOKEN environment variable. "
        "Set it before starting the bot."
    )

# -----------------------------------------------------------------------
# STATIC TEXT RESPONSES
# -----------------------------------------------------------------------
WELCOME_TEXT = (
    "Welcome to Loulou Support Bot!\n\n"
    "Your AI assistant is available 24/7.\n\n"
    "Available commands:\n"
    "- /services\n"
    "- /pricing\n"
    "- /portfolio\n"
    "- /order\n"
    "- /faq\n"
    "- /contact\n"
    "- /help"
)

SERVICES_TEXT = (
    "Services:\n"
    "- Telegram Chatbots\n"
    "- WhatsApp Chatbots\n"
    "- Instagram DM Bots\n"
    "- Website Chatbots\n"
    "- AI Automation\n"
    "- API Integration"
)

PRICING_TEXT = (
    "Pricing:\n"
    "Basic: $10\n"
    "Standard: $25\n"
    "Premium: $50"
)

PORTFOLIO_TEXT = (
    "Recent Projects:\n"
    "1. Telegram Customer Support Bot\n"
    "2. WhatsApp Lead Generation Bot\n"
    "3. Instagram Auto Reply Bot\n"
    "4. AI Website Assistant"
)

ORDER_TEXT = (
    "Please provide:\n"
    "- Your Name\n"
    "- Business Type\n"
    "- Platform Needed\n"
    "- Required Features\n"
    "- Preferred Delivery Time"
)

FAQ_TEXT = (
    "FAQ:\n"
    "Q: Delivery time?\n"
    "A: 24-48 hours.\n\n"
    "Q: Do you provide support?\n"
    "A: Yes.\n\n"
    "Q: Do you support ChatGPT integration?\n"
    "A: Yes."
)

CONTACT_TEXT = (
    "Contact:\n"
    "Telegram: @loulou_support_bot\n"
    "Email: loulou@example.com"
)

HELP_TEXT = "Use any of the available commands to interact with the bot."

# -----------------------------------------------------------------------
# INLINE KEYBOARD (BONUS FEATURE)
# -----------------------------------------------------------------------
def build_main_keyboard() -> InlineKeyboardMarkup:
    """Builds the inline keyboard shown under the /start message."""
    keyboard = [
        [
            InlineKeyboardButton("💼 Services", callback_data="services"),
            InlineKeyboardButton("💰 Pricing", callback_data="pricing"),
        ],
        [InlineKeyboardButton("📞 Contact", callback_data="contact")],
    ]
    return InlineKeyboardMarkup(keyboard)


# -----------------------------------------------------------------------
# COMMAND HANDLERS
# -----------------------------------------------------------------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handles the /start command."""
    await update.message.reply_text(
        WELCOME_TEXT, reply_markup=build_main_keyboard()
    )


async def services(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handles the /services command."""
    await update.message.reply_text(SERVICES_TEXT)


async def pricing(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handles the /pricing command."""
    await update.message.reply_text(PRICING_TEXT)


async def portfolio(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handles the /portfolio command."""
    await update.message.reply_text(PORTFOLIO_TEXT)


async def order(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handles the /order command."""
    await update.message.reply_text(ORDER_TEXT)


async def faq(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handles the /faq command."""
    await update.message.reply_text(FAQ_TEXT)


async def contact(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handles the /contact command."""
    await update.message.reply_text(CONTACT_TEXT)


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handles the /help command."""
    await update.message.reply_text(HELP_TEXT)


# -----------------------------------------------------------------------
# INLINE BUTTON CALLBACK HANDLER
# -----------------------------------------------------------------------
async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handles inline keyboard button presses from /start."""
    query = update.callback_query
    await query.answer()  # Acknowledge the callback to remove the "loading" state

    text_map = {
        "services": SERVICES_TEXT,
        "pricing": PRICING_TEXT,
        "contact": CONTACT_TEXT,
    }

    response_text = text_map.get(query.data, "Unknown option selected.")
    await query.edit_message_text(text=response_text)


# -----------------------------------------------------------------------
# GLOBAL ERROR HANDLER
# -----------------------------------------------------------------------
async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Logs errors caused by updates and notifies the user gracefully."""
    logger.error("Update %s caused error: %s", update, context.error)

    if isinstance(update, Update) and update.effective_message:
        try:
            await update.effective_message.reply_text(
                "Sorry, something went wrong. Please try again later."
            )
        except Exception as exc:  # pragma: no cover
            logger.error("Failed to send error message to user: %s", exc)


# -----------------------------------------------------------------------
# UNKNOWN COMMAND HANDLER
# -----------------------------------------------------------------------
async def unknown_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handles any command that is not recognized."""
    await update.message.reply_text(
        "Unknown command. Type /help to see available commands."
    )


# -----------------------------------------------------------------------
# APPLICATION ENTRY POINT
# -----------------------------------------------------------------------
def main() -> None:
    """Builds the Telegram application, registers handlers, and starts polling."""
    application = ApplicationBuilder().token(BOT_TOKEN).build()

    # Register command handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("services", services))
    application.add_handler(CommandHandler("pricing", pricing))
    application.add_handler(CommandHandler("portfolio", portfolio))
    application.add_handler(CommandHandler("order", order))
    application.add_handler(CommandHandler("faq", faq))
    application.add_handler(CommandHandler("contact", contact))
    application.add_handler(CommandHandler("help", help_command))

    # Register inline keyboard callback handler
    application.add_handler(CallbackQueryHandler(button_callback))

    # Register global error handler
    application.add_error_handler(error_handler)

    # Catch-all for unrecognized commands (must be added last)
    from telegram.ext import MessageHandler, filters
    application.add_handler(MessageHandler(filters.COMMAND, unknown_command))

    logger.info("Loulou Support Bot is starting...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
