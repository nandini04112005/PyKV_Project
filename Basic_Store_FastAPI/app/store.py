import asyncio
from LRU_Cache.lru_cache import LRUCache

# Shared store and lock
lock = asyncio.Lock()
store = LRUCache(capacity=5)
