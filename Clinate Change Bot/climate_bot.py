import logging
import random
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

# Enable logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

# ----------------------------------------------------
# COMMAND FUNCTIONS
# ----------------------------------------------------

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hello! I am your Climate Change Bot 🌍\n"
        "Use /help to see my commands."
    )


async def help(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🌱 *Available Commands:*\n\n"
        "/cause – Causes of climate change\n"
        "/effects – Effects on the planet\n"
        "/solutions – Ways to reduce climate change\n"
        "/co2 – CO₂ information\n"
        "/renewables – Renewable energy list\n"
        "/tips – Daily eco-friendly tips\n"
        "/sea – Sea level rise info\n"
        "/deforestation – Deforestation facts\n"
        "/temp – Global temperature rise stats\n"
        "/meme – Sends a climate change meme\n"
        "/about – About this bot",
        parse_mode="Markdown"
    )


async def cause(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔥 *Main Causes of Climate Change:*\n"
        "• Burning fossil fuels\n"
        "• Deforestation\n"
        "• Industrial pollution\n"
        "• Agriculture emissions\n"
        "• Waste & landfills",
        parse_mode="Markdown"
    )


async def effects(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🌡️ *Effects of Climate Change:*\n"
        "• Rising global temperatures\n"
        "• Stronger storms\n"
        "• Melting glaciers\n"
        "• Droughts and wildfires\n"
        "• Rising sea levels",
        parse_mode="Markdown"
    )


async def solutions(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🌱 *Solutions:*\n"
        "• Renewable energy\n"
        "• Recycling\n"
        "• Public transport\n"
        "• Tree planting\n"
        "• Reducing electricity use",
        parse_mode="Markdown"
    )


async def co2(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🧪 CO₂ levels are now over 50% higher than in pre-industrial times."
    )


async def renewables(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔋 *Renewable Energy Types:*\n"
        "• Solar\n"
        "• Wind\n"
        "• Hydro\n"
        "• Geothermal\n"
        "• Biomass",
        parse_mode="Markdown"
    )


async def tips(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📘 *Eco Tips:*\n"
        "• Turn off unused electronics\n"
        "• Use reusable bags\n"
        "• Reduce plastic\n"
        "• Save water\n"
        "• Eat plant-based meals more often",
        parse_mode="Markdown"
    )


async def sea(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🌊 Sea levels have risen about 20 cm in the last century."
    )


async def deforestation(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🌲 The world loses ~10 million hectares of forest every year."
    )


async def temp(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🌡️ The planet has warmed about *1.1°C* since the 1800s.",
        parse_mode="Markdown"
    )


import os

async def meme(update: Update, context: ContextTypes.DEFAULT_TYPE):
    meme_folder = "memes"

    try:
        meme_files = [
            os.path.join(meme_folder, f)
            for f in os.listdir(meme_folder)
            if f.lower().endswith((".jpg", ".jpeg", ".png"))
        ]

        if not meme_files:
            await update.message.reply_text("⚠️ No memes found in the folder.")
            return

        meme_path = random.choice(meme_files)

        with open(meme_path, "rb") as meme_file:
            await update.message.reply_photo(
                photo=meme_file,
                caption="😂 Here's a climate change meme!"
            )

    except Exception as e:
        await update.message.reply_text(
            f"⚠️ Could not load meme. Error: {e}"
        )



async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 Climate Change Bot created using python-telegram-bot 20.x\n"
        "Made to educate about climate change."
    )


# ----------------------------------------------------
# MAIN BOT FUNCTION — NO ASYNCIO.RUN !!!
# ----------------------------------------------------

def main():
    TOKEN = "8033761978:AAEHrfUeZLExHK6NVD2gGnUEnu7XPZ7UI68"  # <-- replace safely

    app = Application.builder().token(TOKEN).build()

    # Register commands
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help))
    app.add_handler(CommandHandler("cause", cause))
    app.add_handler(CommandHandler("effects", effects))
    app.add_handler(CommandHandler("solutions", solutions))
    app.add_handler(CommandHandler("co2", co2))
    app.add_handler(CommandHandler("renewables", renewables))
    app.add_handler(CommandHandler("tips", tips))
    app.add_handler(CommandHandler("sea", sea))
    app.add_handler(CommandHandler("deforestation", deforestation))
    app.add_handler(CommandHandler("temp", temp))
    app.add_handler(CommandHandler("meme", meme))   # <--- NEW
    app.add_handler(CommandHandler("about", about))

    print("Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()