from dataclasses import dataclass


@dataclass
class ConversationMemory:
    """State shared by messages in one chat only."""

    name: str | None = None
    ended: bool = False
