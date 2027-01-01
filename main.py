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
    await update.message.reply_text(f"ID: {u.id}\nNaam: {u.first_name}\nUsername: @{u.username}")

async def info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    u = update.message.from_user
    await update.message.reply_text(f"FULL INFO\nNaam: {u.first_name}\nUsername: @{u.username}\nID: {u.id}\nPremium: {u.is_premium}")

async def love(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Aise likh: /love Priya")
        return
    name = " ".join(context.args)
    percent = random.randint(5, 99)
    msg = f"{update.message.from_user.first_name} + {name} = {percent}% LOVE"
    await update.message.reply_text(msg)

async def song(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Aise likh: /song Tum Hi Ho")
        return
    q = " ".join(context.args)
    await update.message.reply_text(f"'{q}' download kar raha hu bhai, 10 sec ruk...")
    try:
        import yt_dlp, glob
        for f in glob.glob("*.mp3"):
            os.remove(f)
        ydl_opts = {
            'format': 'bestaudio/best',
            'postprocessors': [{'key': 'FFmpegExtractAudio','preferredcodec': 'mp3','preferredquality': '192'}],
            'outtmpl': '%(title)s.%(ext)s',
            'noplaylist': True,
            'quiet': True
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([f"ytsearch1:{q}"])
        mp3 = glob.glob("*.mp3")[0]
        await update.message.reply_audio(audio=open(mp3, 'rb'), title=q)
        await update.message.reply_text("Ho gaya bhai, gaana aa gaya 😎")
    except Exception as e:
        await update.message.reply_text(f"Bhai error aa gaya: {e}")

async def sticker(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message.reply_to_message or not update.message.reply_to_message.photo:
        await update.message.reply_text("Kisi photo pe reply karke /sticker likh bhai!")
        return
    photo = update.message.reply_to_message.photo[-1]
    file = await photo.get_file()
    await update.message.reply_sticker(sticker=file.file_id)

async def auto_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()
    if "hi" in text or "hello" in text:
        await update.message.reply_text("Hii bhai, kaisa hai? 🔥")
    elif "bhai" in text:
        await update.message.reply_text("Haan bhai bol, /roast likh ke dekh")
    else:
        await update.message.reply_text("Samajh gaya bhai 😎 /roast likh ke dekh")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("roast", roast))
app.add_handler(CommandHandler("id", myid))
app.add_handler(CommandHandler("info", info))
app.add_handler(CommandHandler("love", love))
app.add_handler(CommandHandler("song", song))
app.add_handler(CommandHandler("sticker", sticker))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, auto_reply))
print("TAGDA BOT ON HAI...")
app.run_polling()
