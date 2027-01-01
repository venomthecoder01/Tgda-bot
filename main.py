import os, random
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")

roasts = [
    "Bhai tu Red Flag nahi, pura Red Fort hai 😂",
    "Tera dimaag itna slow hai, Google bhi hang ho jaye",
    "Tu background me bajne wala notification sound hai",
    "Teri bezzati bhi outsource karni padti hai 😭",
    "Tu itna confused hai, Google Maps bhi bolta hai - bhai pehle decide kar jaana kahan hai",
    "Tera confidence Ambani ka, execution roadside momo wale ka",
    "Tere khayalo pe GST lagta to sarkar tujhe subsidy deti",
    "Tu main character banne ke delusion me hai, asli me tu extra hai",
    "Tera attention span dekh ke goldfish bhi bol de - bhai thoda concentrate kar le",
    "Tu wo hai jo Maggi bana ke poochta hai - ab isko khana hai kya?",
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🔥 TAGDA BOT ON HAI BHAI 🔥\n\n/roast - Roast karunga\n/song [naam] - Gaana download karke bhejunga\n/sticker - Photo pe reply karke likh\n/info - Full info\n/love [naam] - Love %\n/id - Teri ID")

async def roast(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(random.choice(roasts))

async def myid(update: Update, context: ContextTypes.DEFAULT_TYPE):
    u = update.message.from_user
    await update.message.reply_text(f"🆔 ID: {u.id}\n👤 Naam: {u.first_name}\n🔗 Username: @{u.username}")

async def info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    u = update.message.from_user
    await update.message.reply_text(f"📋 FULL INFO\n\nNaam: {u.first_name}\nUsername: @{u.username}\nID: {u.id}\nPremium: {u.is_premium}")

async def love(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Aise likh: /love Priya")
        return
    name = " ".join(context.args)
    percent = random.randint(5, 99)
    await update.message.reply_text(f"❤️ {update.message.from_user.first_name} + {name} =
