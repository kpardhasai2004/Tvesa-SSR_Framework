from __future__ import annotations

import time
from typing import Any, Dict, Optional, Tuple


class CacheEntry:
    def __init__(self, value: Any, expires_at: Optional[float]) -> None:
        self.value = value
        self.expires_at = expires_at

    def is_expired(self) -> bool:
        if self.expires_at is None:
            return False
        return time.time() > self.expires_at


class MemoryCache:
    """
    Simple in-memory cache backend.
    Replaceable with Redis or custom backend later.
    """

    def __init__(self) -> None:
        self._store: Dict[str, CacheEntry] = {}

    def get(self, key: str) -> Optional[Any]:
        entry = self._store.get(key)

        if not entry:
            return None

        if entry.is_expired():
            del self._store[key]
            return None

        return entry.value

    def set(self, key: str, value: Any, ttl: Optional[int] = None) -> None:
        expires_at = time.time() + ttl if ttl else None
        self._store[key] = CacheEntry(value, expires_at)

    def delete(self, key: str) -> None:
        self._store.pop(key, None)

    def clear(self) -> None:
        self._store.clear()

_default_cache = MemoryCache()

def get_cache() -> MemoryCache:
    return _default_cache
