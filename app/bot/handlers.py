from aiogram import Bot, F, Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from app.bot.utils import format_review_message, split_message
from app.service import CodeReviewService

router = Router()
service = CodeReviewService()


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    await message.answer(
        "Привет! Я бот для автоматического код-ревью.\n\n"
        "Отправь мне любой Python-код, и я проведу его ревью "
        "с помощью нейросети.\n\n"
        "Поддерживаемые провайдеры: Gemini, OpenAI."
    )


@router.message(F.text)
async def handle_code(message: Message, bot: Bot) -> None:
    code = message.text.strip()
    if not code:
        await message.answer("Пустое сообщение. Отправь Python-код для ревью.")
        return

    processing = await message.answer("⏳ Анализирую код...")
    try:
        result = await service.review(code)
    except Exception as e:
        await bot.edit_message_text(
            text=f"\u274c Ошибка при ревью:\n`{e}`",
            chat_id=message.chat.id,
            message_id=processing.message_id,
        )
        return

    text = format_review_message(
        summary=result.summary,
        positives=result.positives,
        issues=[issue.model_dump() for issue in result.issues],
        improved_code=result.improved_code,
        learning_task=result.learning_task,
    )

    await bot.delete_message(chat_id=message.chat.id, message_id=processing.message_id)

    chunks = split_message(text)
    for chunk in chunks:
        await message.answer(chunk, parse_mode="HTML")
