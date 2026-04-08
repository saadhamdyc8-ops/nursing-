import logging
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# توكن البوت الخاص بك
TOKEN = '8756249247:AAGy-mk6L9ZPzBvIlA3IsgunZJUUhjj-ORc'

# إعداد السجلات (Logging)
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """إرسال رسالة عند كتابة /start"""
    keyboard = [
        [InlineKeyboardButton("سنة أولى كلية تمريض", callback_data='year_1')],
        [InlineKeyboardButton("سنة تانية كلية تمريض", callback_data='year_2')],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text('أهلاً بك في بوت كلية التمريض. يرجى اختيار السنة الدراسية:', reply_markup=reply_markup)

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """التعامل مع ضغطات الأزرار"""
    query = update.callback_query
    await query.answer()

    data = query.data

    # إذا اختار السنة الدراسية، نعرض له الترمات
    if data == 'year_1' or data == 'year_2':
        year_text = "سنة أولى" if data == 'year_1' else "سنة تانية"
        keyboard = [
            [
                InlineKeyboardButton("الترم الأول", callback_data=f'{data}_term_1'),
                InlineKeyboardButton("الترم الثاني", callback_data=f'{data}_term_2'),
            ],
            [InlineKeyboardButton("⬅️ رجوع", callback_data='back_to_main')]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(text=f"لقد اخترت {year_text}. اختر الترم الآن:", reply_markup=reply_markup)

    # العودة للقائمة الرئيسية
    elif data == 'back_to_main':
        keyboard = [
            [InlineKeyboardButton("سنة أولى كلية تمريض", callback_data='year_1')],
            [InlineKeyboardButton("سنة تانية كلية تمريض", callback_data='year_2')],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(text='يرجى اختيار السنة الدراسية:', reply_markup=reply_markup)

    # هنا يمكنك إضافة الردود النهائية عند اختيار الترم
    else:
        info = data.split('_')
        year = "الأولى" if info[1] == '1' else "الثانية"
        term = "الأول" if info[3] == '1' else "الثاني"
        await query.edit_message_text(text=f"تم اختيار سنة {year} - الترم {term}. (يمكنك هنا وضع روابط المواد أو الملفات)")

def main() -> None:
    """تشغيل البوت"""
    application = Application.builder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(button))

    print("البوت يعمل الآن...")
    application.run_polling()

if __name__ == '__main__':
    main()