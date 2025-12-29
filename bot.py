from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, ContextTypes, filters

TOKEN = "7684172514:AAGCcvQMtxX0jaTELREte7KRLL1iHpsPe3w"

kasa = 0

async def start(update, context):
    await update.message.reply_text("Toplama botu aktif.")

async def mesaj_yakala(update, context):
    global kasa
    text = update.message.text.lower()

    # "Tutar: 5000" gibi mesajlar
    if "tutar" in text:
        sayilar = [int(s) for s in text.split() if s.isdigit()]
        if sayilar:
            kasa += sayilar[0]
            await update.message.reply_text(f"💰 Kasaya eklendi: {sayilar[0]} ₺")

    # kasa
    elif text == "kasa":
        await update.message.reply_text(
            f"📊 KASA DURUMU\n"
            f"———————————\n"
            f"Toplam: {kasa} ₺"
        )

    # kasa ekle 3000 (her sayı geçerli)
    elif text.startswith("kasa ekle"):
        sayilar = [int(s) for s in text.split() if s.isdigit()]
        if sayilar:
            kasa += sayilar[0]
            await update.message.reply_text(f"➕ Kasa artırıldı: {sayilar[0]} ₺")

    # kasa kes
    elif text == "kasa kes":
        await update.message.reply_text(
            f"🧾 KASA KAPATILDI\n"
            f"Son Tutar: {kasa} ₺\n"
            f"Yeni kasa başlatıldı."
        )
        kasa = 0


app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, mesaj_yakala))

print("Bot çalışıyor...")
app.run_polling()
