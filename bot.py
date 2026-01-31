import os
import math
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.getenv("TOKEN", "")

async def camp(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        DEF = int(context.args[0])
        if DEF <= 0:
            raise ValueError
    except:
        await update.message.reply_text(
            "Использование:\n"
            "/camp <DEF>\n\n"
            "Пример:\n"
            "/camp 16720"
        )
        return

    atk = math.ceil(DEF * 75)
    atk_safe = math.ceil(atk * 1.01)

    text = (
        f"DEF: {DEF}\n\n"
        f"0% потерь: {atk}\n"
        f"С запасом +1%: {atk_safe}\n\n"
        f"Комментарий:\n"
        f"Ниже ×75 не допускается.\n"
        f"Рекомендуется запас ~+1% (только выше)."
    )
    await update.message.reply_text(text)

def main():
    if not TOKEN:
        raise RuntimeError("TOKEN env var is missing")
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("camp", camp))
    app.run_polling()

if __name__ == "__main__":
    main()
    