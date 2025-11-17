Q.1) Build a bot which provides all the information related to you in college [ 10Marks ]


import logging
from telegram import Update
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
college_name = "Your College Name"
location = "City, Country"
courses_offered = ["Computer Science", "Electrical Engineering", "Business Administration"]
contact_email = "contact@college.edu"
def start(update: Update, context: CallbackContext) -> None:
    update.message.reply_text(f"Hi! I'm your college information bot. Ask me anything about {college_name}!")
def info(update: Update, context: CallbackContext) -> None:
    update.message.reply_text(
        f"{college_name}\nLocation: {location}\nCourses Offered: {', '.join(courses_offered)}\nContact Email: {contact_email}"
    )
def echo(update: Update, context: CallbackContext) -> None:
    update.message.reply_text("I'm sorry, I can only provide information about the college. Use the /info command.")
def main() -> None:
    updater = Updater("YOUR_TELEGRAM_BOT_TOKEN")
    dp = updater.dispatcher
    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CommandHandler("info", info))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, echo))
    updater.start_polling()
    updater.idle()
if __name__ == '__main__':
    main()

