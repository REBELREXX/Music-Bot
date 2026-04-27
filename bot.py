import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

BOT_TOKEN = os.environ["BOT_TOKEN"]
SUPPORT_LINK = "https://t.me/ANIMEXVERSE"
CREATOR_LINK = "https://t.me/MysteryDemon"
START_PHOTO = "https://files.catbox.moe/hkh271.jpg"

START_CAPTION = (
    "ʜᴇʏ {name}! 👋\n\n"
    "ɪ ᴀᴍ ᴍɪᴛsᴜʀɪ — ʏᴏᴜʀ ᴘᴏᴡᴇʀꜰᴜʟ ɢʀᴏᴜᴘ ᴍᴀɴᴀɢᴇᴍᴇɴᴛ ʙᴏᴛ.\n"
    "ᴀᴅᴅ ᴍᴇ ᴛᴏ ʏᴏᴜʀ ɢʀᴏᴜᴘ ᴀɴᴅ ᴋᴇᴇᴘ ɪᴛ ᴄʟᴇᴀɴ, sᴀꜰᴇ & ᴀᴄᴛɪᴠᴇ! 🌸"
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    bot_username = context.bot.username

    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton(
                "➕ ᴀᴅᴅ ᴍᴇ ᴛᴏ ʏᴏᴜʀ ɢʀᴏᴜᴘ",
                url=f"https://t.me/{bot_username}?startgroup=start"
            )
        ],
        [
            InlineKeyboardButton("📜 ᴄᴏᴍᴍᴀɴᴅs", callback_data="commands"),
            InlineKeyboardButton("👤 ᴄʀᴇᴀᴛᴏʀ", url=CREATOR_LINK)
        ],
        [
            InlineKeyboardButton("🌸 sᴜᴘᴘᴏʀᴛ", url=SUPPORT_LINK)
        ]
    ])

    await update.message.reply_photo(
        photo=START_PHOTO,
        caption=START_CAPTION.format(name=user.first_name),
        reply_markup=keyboard
    )

async def commands_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.message.reply_text(
        "📜 *ᴄᴏᴍᴍᴀɴᴅs ʟɪsᴛ*\n\n"
        "ᴄᴏᴍɪɴɢ sᴏᴏɴ...",
        parse_mode="Markdown"
    )

if __name__ == "__main__":
    from telegram.ext import CallbackQueryHandler

    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(commands_callback, pattern="^commands$"))
    print("ᴍɪᴛsᴜʀɪ ɪs ʀᴜɴɴɪɴɢ... 🌸")
    app.run_polling()
