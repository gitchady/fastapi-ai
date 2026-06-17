import asyncio
import logging
import sys

import uvicorn
from aiogram import Bot, Dispatcher
from fastapi import Body, FastAPI
from fastapi.responses import JSONResponse

from app.bot.handlers import router as bot_router
from app.config import settings
from app.schemas import CodeReviewResult
from app.service import CodeReviewService

logging.basicConfig(level=logging.INFO, stream=sys.stdout)
logger = logging.getLogger(__name__)

app = FastAPI(title="Code Review Bot", version="1.0.0")
service = CodeReviewService()


@app.post("/review", response_model=CodeReviewResult)
async def review_endpoint(code: str = Body(..., media_type="text/plain")) -> CodeReviewResult:
    try:
        return await service.review(code)
    except Exception as e:
        raise JSONResponse(status_code=500, content={"error": str(e)})


async def run_telegram_bot() -> None:
    bot = Bot(token=settings.telegram_bot_token)
    dp = Dispatcher()
    dp.include_router(bot_router)
    logger.info("Telegram-бот запущен")
    await dp.start_polling(bot)


async def run_fastapi() -> None:
    config = uvicorn.Config(app, host="0.0.0.0", port=8000, log_level="info")
    server = uvicorn.Server(config)
    logger.info("FastAPI сервер запущен на http://0.0.0.0:8000")
    await server.serve()


async def main() -> None:
    await asyncio.gather(run_fastapi(), run_telegram_bot())


if __name__ == "__main__":
    asyncio.run(main())
