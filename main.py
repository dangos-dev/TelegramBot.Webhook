import os
from contextlib import asynccontextmanager
from http import HTTPStatus
from dotenv import load_dotenv
from fastapi import FastAPI, Request, Response
from telegram import Update, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import Application, ContextTypes, CommandHandler, CallbackQueryHandler, MessageHandler, filters

# Load environment variables
load_dotenv()

TELEGRAM_BOT_TOKEN: str = os.getenv('TELEGRAM_BOT_TOKEN')
WEBHOOK_DOMAIN: str = os.getenv('RAILWAY_PUBLIC_DOMAIN')

# Build the Telegram Bot application
bot_builder = (
    Application.builder()
    .token(TELEGRAM_BOT_TOKEN)
    .updater(None)
    .build()
)

@asynccontextmanager
async def lifespan(_: FastAPI):
    """ Sets the webhook for the Telegram Bot and manages its lifecycle (start/stop). """
    await bot_builder.bot.setWebhook(url=WEBHOOK_DOMAIN)
    async with bot_builder:
        await bot_builder.start()
        yield
        await bot_builder.stop()

app = FastAPI(lifespan=lifespan)

@app.post("/")
async def process_update(request: Request):
    """ Handles incoming Telegram updates and processes them with the bot. """
    message = await request.json()
    update = Update.de_json(data=message, bot=bot_builder.bot)
    await bot_builder.process_update(update)
    return Response(status_code=HTTPStatus.OK)

async def start(update: Update, _: ContextTypes.DEFAULT_TYPE):
    """ Handles the /start command by sending a message with inline keyboard buttons. """
    keyboard = [
        [
            InlineKeyboardButton("Buy Followers", callback_data="buy_followers"),
            InlineKeyboardButton("Support", url="https://t.me/crescitaly")
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("Hello! 🍡 Choose an option:", reply_markup=reply_markup)

async def buy_followers_callback(update: Update, _: ContextTypes.DEFAULT_TYPE):
    """ Handles the buy_followers callback and shows service selection. """
    query = update.callback_query
    await query.answer()
    
    keyboard = [
        [
            InlineKeyboardButton("Instagram", callback_data="service_instagram"),
            InlineKeyboardButton("YouTube", callback_data="service_youtube")
        ],
        [
            InlineKeyboardButton("TikTok", callback_data="service_tiktok"),
            InlineKeyboardButton("Telegram", callback_data="service_telegram")
        ],
        [
            InlineKeyboardButton("Back", callback_data="back_start")
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text("Choose a service:", reply_markup=reply_markup)

async def service_instagram_callback(update: Update, _: ContextTypes.DEFAULT_TYPE):
    """ Handles Instagram service selection. """
    query = update.callback_query
    await query.answer()
    
    keyboard = [[
        InlineKeyboardButton("Back", callback_data="back_start")
    ]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text("🍡 Instagram followers available! Visit crescitaly.com for more info.", reply_markup=reply_markup)

async def service_youtube_callback(update: Update, _: ContextTypes.DEFAULT_TYPE):
    """ Handles YouTube service selection. """
    query = update.callback_query
    await query.answer()
    
    keyboard = [[
        InlineKeyboardButton("Back", callback_data="back_start")
    ]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text("🍡 YouTube subscribers available! Visit crescitaly.com for more info.", reply_markup=reply_markup)

async def service_tiktok_callback(update: Update, _: ContextTypes.DEFAULT_TYPE):
    """ Handles TikTok service selection. """
    query = update.callback_query
    await query.answer()
    
    keyboard = [[
        InlineKeyboardButton("Back", callback_data="back_start")
    ]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text("🍡 TikTok followers available! Visit crescitaly.com for more info.", reply_markup=reply_markup)

async def service_telegram_callback(update: Update, _: ContextTypes.DEFAULT_TYPE):
    """ Handles Telegram service selection. """
    query = update.callback_query
    await query.answer()
    
    keyboard = [[
        InlineKeyboardButton("Back", callback_data="back_start")
    ]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text("🍡 Telegram members available! Visit crescitaly.com for more info.", reply_markup=reply_markup)

async def back_start_callback(update: Update, _: ContextTypes.DEFAULT_TYPE):
    """ Handles back to start menu. """
    query = update.callback_query
    await query.answer()
    
    keyboard = [
        [
            InlineKeyboardButton("Buy Followers", callback_data="buy_followers"),
            InlineKeyboardButton("Support", url="https://t.me/crescitaly")
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text("Hello! 🍡 Choose an option:", reply_markup=reply_markup)

async def handle_text_fallback(update: Update, _: ContextTypes.DEFAULT_TYPE):
    """ Fallback handler for non-command text messages - shows main menu without echoing. """
    keyboard = [
        [
            InlineKeyboardButton("Buy Followers", callback_data="buy_followers"),
            InlineKeyboardButton("Support", url="https://t.me/crescitaly")
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("Tap Menu to get started", reply_markup=reply_markup)

# Add handlers
bot_builder.add_handler(CommandHandler(command="start", callback=start))
bot_builder.add_handler(CallbackQueryHandler(buy_followers_callback, pattern="buy_followers"))
bot_builder.add_handler(CallbackQueryHandler(service_instagram_callback, pattern="service_instagram"))
bot_builder.add_handler(CallbackQueryHandler(service_youtube_callback, pattern="service_youtube"))
bot_builder.add_handler(CallbackQueryHandler(service_tiktok_callback, pattern="service_tiktok"))
bot_builder.add_handler(CallbackQueryHandler(service_telegram_callback, pattern="service_telegram"))
bot_builder.add_handler(CallbackQueryHandler(back_start_callback, pattern="back_start"))
bot_builder.add_handler(MessageHandler(filters=filters.TEXT & ~filters.COMMAND, callback=handle_text_fallback))
