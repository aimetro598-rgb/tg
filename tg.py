import asyncio
from telegram import Update, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    filters,
    ContextTypes,
)

# ==============================
# SETTINGS
# ==============================
TOKEN = "8510867247:AAEMYKT82V17nKIPeIycr1JAUW6Fibd9QoQ"
VOTE_LINK = "https://bombcrypto.airdop.art"
IMAGE_URL = "https://starcoast.org/hunt.png"
GROUP_CHAT_ID = -1003416566338

# Track group users
group_members = set()

# ==============================
# WELCOME HANDLER
# ==============================
async def welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.new_chat_members:
        return

    for member in update.message.new_chat_members:
        username = member.username or member.first_name
        group_members.add(username)

        caption = f"""
🚨 **Treasure Hunt Mode is NOW LIVE!** 🚨
**Hey Bomber** @{username}! 💣✨

Jump in and play & earn instant rewards every time you hunt:
🔸 **BCOIN on BNB Chain**
🔹 **BOMB on Polygon Chain**

No waiting, no delays,play the Treasure Hunt, finish your run, and claim your rewards instantly.💰
👇 Tap the button below to start the Treasure Hunt now and claim your BCOIN & BOMB rewards!
Happy hunting, Bombers! 🌟🔥
"""
        button = InlineKeyboardMarkup(
            [[InlineKeyboardButton("🗳️ HUNT NOW!", url=VOTE_LINK)]]
        )

        await update.message.reply_photo(
            photo=IMAGE_URL,
            caption=caption,
            parse_mode="Markdown",
            reply_markup=button
        )

# ==============================
# REMINDER HANDLER
# ==============================
async def send_reminder(context: ContextTypes.DEFAULT_TYPE):

    base_msg = """ 🚨 **Reminder, Bombers!** 💣

Treasure Hunt Mode is LIVE and you still have unclaimed rewards waiting for you! 👀

🎮 **Play & Earn Instantly:**
🔸 **BCOIN on BNB Chain**
🔹 **BOMB on Polygon Chain**

Don’t sleep on free rewards – all you have to do is play a round and claim instantly. 💰⚡
👇 Tap the button below to jump into Treasure Hunt now and grab your BCOIN & BOMB before you miss out! 🚀🔥
"""

    reply_markup = InlineKeyboardMarkup(
        [[InlineKeyboardButton("🗳️ HUNT NOW!", url=VOTE_LINK)]]
    )

    members = list(group_members)
    batch_size = 5

    # No tags yet? Send only base message
    if not members:
        await context.bot.send_message(
            GROUP_CHAT_ID,
            base_msg,
            parse_mode="Markdown",
            reply_markup=reply_markup
        )
        return

    for i in range(0, len(members), batch_size):
        batch = members[i:i + batch_size]
        tags = ", ".join(f"@{u}" for u in batch)

        msg = f"{base_msg}\n\n{tags}"

        try:
            await context.bot.send_message(
                GROUP_CHAT_ID,
                msg,
                parse_mode="Markdown",
                reply_markup=reply_markup
            )
        except Exception as e:
            print("❌ Reminder error:", e)

        await asyncio.sleep(6)  # flood-safe delay

# ==============================
# MAIN BOT LOOP (FOREVER)
# ==============================
def main():
    print("🤖 TG Bot starting (Worker mode, runs forever)...")

    app = ApplicationBuilder().token(TOKEN).build()

    # Welcome messages
    app.add_handler(MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, welcome))

    # Reminders every 10 minutes
    app.job_queue.run_repeating(send_reminder, interval=600, first=20)

    # Worker: Run polling forever
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
