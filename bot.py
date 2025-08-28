import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, CallbackContext

# Включаем логи для отладки
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

# Токен вашего бота
TOKEN = '8233846036:AAH73r1yL8mgk5VTtclDsKGys4rENwdcbu4'

# Функция для обработки сообщений: эхо (отправляет то же самое в ответ)
async def echo(update: Update, context: CallbackContext) -> None:
    await update.message.reply_text(update.message.text)

# Функция для команды /start (просто приветствие)
async def start(update: Update, context: CallbackContext) -> None:
    await update.message.reply_text('Привет! Я эхо-бот. Отправь мне сообщение, и я повторю его.')

def main() -> None:
    # Создаем приложение
    application = Application.builder().token(TOKEN).build()

    # Добавляем хендлеры
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    # Запускаем polling (бот будет постоянно опрашивать Telegram)
    application.run_polling()

if __name__ == '__main__':
    main()
