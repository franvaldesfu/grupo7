# Gestiona persona, historial de conversación y el cliente de LLM.

from __future__ import annotations

from cheapgpt.chat.conversation import Conversation, Message
from cheapgpt.chat.persona import MOODS, format_reply, system_prompt_for
from cheapgpt.llm.client import LLMClient

COMMANDS = ("/ayuda", "/reiniciar")
RESET_REPLY = "Conversacion reiniciada"


class CheapGPTBot:
    def __init__(self, llm: LLMClient) -> None:
        self._llm = llm
        self._conversation = Conversation()

    def reply(self, message: str, mood: str) -> str:
        is_first_reply = not any(msg.role == "user" for msg in self._conversation.messages)
        self._conversation.add_user_message(message)
        raw_reply = self._llm.complete(system_prompt_for(mood), self._conversation.messages)
        formatted_reply = format_reply(raw_reply, mood, is_first_reply)
        self._conversation.add_bot_message(formatted_reply)
        return formatted_reply

    def run_command(self, message: str) -> str | None:
        command = message.strip().lower()
        if command not in COMMANDS:
            return None
        if command == "/reiniciar":
            self._conversation.clear()
            reply = RESET_REPLY
        else:
            reply = f"Comandos: {', '.join(COMMANDS)}. Humores disponibles: {', '.join(MOODS)}."
        self._conversation.add_bot_message(reply)
        return reply

    @property
    def history(self) -> list[Message]:
        return self._conversation.messages
