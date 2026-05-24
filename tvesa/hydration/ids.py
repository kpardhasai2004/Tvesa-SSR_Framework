from __future__ import annotations
import uuid


class HydrationIDGenerator:
    """
    Generates stable unique IDs for hydration markers.
    """

    def __init__(self) -> None:
        self._counter = 0

    def next_id(self) -> str:
        self._counter += 1
        return f"h{self._counter}_{uuid.uuid4().hex[:6]}"
