import logging

from telethon import TelegramClient
from telethon.sessions import StringSession
from pytgcalls import PyTgCalls
from pytgcalls.types import GroupCallConfig

from app.config import Settings

logger = logging.getLogger(__name__)


class VoiceRuntime:
    """Owns the authorized MTProto client and PyTgCalls engine."""

    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.client: TelegramClient | None = None
        self.calls: PyTgCalls | None = None
        self.current_chat_id: int | None = None

    async def start(self) -> None:
        self.client = TelegramClient(
            StringSession(self.settings.session_string),
            self.settings.api_id,
            self.settings.api_hash,
        )
        await self.client.connect()
        if not await self.client.is_user_authorized():
            await self.client.disconnect()
            self.client = None
            raise RuntimeError(
                "SESSION_STRING is not authorized. Generate a valid user session first."
            )

        self.calls = PyTgCalls(self.client)
        await self.calls.start()
        logger.info("MTProto user session and PyTgCalls started.")

    async def join(self, chat_id: int) -> None:
        if not self.calls:
            raise RuntimeError("Voice engine is not initialized.")
        # Empty media description joins the existing call without publishing audio.
        await self.calls.play(
            chat_id,
            None,
            GroupCallConfig(auto_start=False),
        )
        self.current_chat_id = chat_id

    async def play_file(self, chat_id: int, file_path: str) -> None:
        if not self.calls:
            raise RuntimeError("Voice engine is not initialized.")
        await self.calls.play(chat_id, file_path)
        self.current_chat_id = chat_id

    async def pause(self) -> None:
        if not self.calls or self.current_chat_id is None:
            raise RuntimeError("The voice player is not connected.")
        await self.calls.pause(self.current_chat_id)

    async def resume(self) -> None:
        if not self.calls or self.current_chat_id is None:
            raise RuntimeError("The voice player is not connected.")
        await self.calls.resume(self.current_chat_id)

    async def stop_stream(self) -> None:
        if not self.calls or self.current_chat_id is None:
            raise RuntimeError("The voice player is not connected.")
        await self.calls.play(
            self.current_chat_id,
            None,
            GroupCallConfig(auto_start=False),
        )

    async def leave(self) -> None:
        if not self.calls or self.current_chat_id is None:
            raise RuntimeError("The voice player is not connected.")
        chat_id = self.current_chat_id
        await self.calls.leave_call(chat_id)
        self.current_chat_id = None

    async def shutdown(self) -> None:
        if self.calls and self.current_chat_id is not None:
            try:
                await self.calls.leave_call(self.current_chat_id)
            except Exception:
                logger.exception("Failed to leave Voice Chat during shutdown.")
        if self.client:
            await self.client.disconnect()
        self.current_chat_id = None
        self.calls = None
        self.client = None
