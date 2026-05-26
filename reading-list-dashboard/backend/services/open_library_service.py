import httpx
import time
from collections import OrderedDict
from typing import List, Optional, Dict, Any

SEARCH_URL = "https://openlibrary.org/search.json"
WORK_URL = "https://openlibrary.org/works"
COVER_URL = "https://covers.openlibrary.org/b/id"

MAX_CACHE_SIZE = 100
CACHE_TTL_SECONDS = 3600  # 1 hour


class LRUCache:
    """LRU cache with TTL using OrderedDict for O(1) get/put."""

    def __init__(self, max_size: int = MAX_CACHE_SIZE, ttl: int = CACHE_TTL_SECONDS):
        self._cache: OrderedDict = OrderedDict()
        self._max_size = max_size
        self._ttl = ttl

    def get(self, key: str) -> Optional[Any]:
        if key not in self._cache:
            return None
        value, timestamp = self._cache[key]
        if time.time() - timestamp > self._ttl:
            del self._cache[key]
            return None
        self._cache.move_to_end(key)
        return value

    def put(self, key: str, value: Any):
        if key in self._cache:
            self._cache.move_to_end(key)
        self._cache[key] = (value, time.time())
        if len(self._cache) > self._max_size:
            self._cache.popitem(last=False)


_search_cache = LRUCache()


def _build_cover_url(cover_id: Optional[int]) -> Optional[str]:
    if not cover_id:
        return None
    return f"{COVER_URL}/{cover_id}-M.jpg"


async def search_books(query: str) -> List[Dict]:
    cached = _search_cache.get(query.lower().strip())
    if cached is not None:
        return cached

    async with httpx.AsyncClient(timeout=15) as client:
        try:
            response = await client.get(
                SEARCH_URL,
                params={
                    "q": query,
                    "fields": "key,title,author_name,first_publish_year,number_of_pages_median,isbn,cover_i",
                    "limit": 10,
                },
            )
            response.raise_for_status()
        except Exception:
            return []

    data = response.json()
    docs = data.get("docs", [])

    results = []
    for doc in docs[:10]:
        ol_key = doc.get("key", "")
        ol_id = ol_key.replace("/works/", "") if ol_key else ""
        authors = doc.get("author_name", [])
        isbns = doc.get("isbn", [])
        cover_id = doc.get("cover_i")

        results.append({
            "open_library_id": ol_id,
            "title": doc.get("title", "Unknown"),
            "author": authors[0] if authors else "Unknown",
            "first_publish_year": doc.get("first_publish_year"),
            "number_of_pages": doc.get("number_of_pages_median"),
            "isbn": isbns[0] if isbns else None,
            "cover_url": _build_cover_url(cover_id),
        })

    _search_cache.put(query.lower().strip(), results)
    return results


async def get_work_details(ol_id: str) -> Optional[Dict]:
    cache_key = f"work:{ol_id}"
    cached = _search_cache.get(cache_key)
    if cached is not None:
        return cached

    async with httpx.AsyncClient(timeout=15) as client:
        try:
            response = await client.get(f"{WORK_URL}/{ol_id}.json")
            response.raise_for_status()
        except Exception:
            return None

    data = response.json()
    description = data.get("description", "")
    if isinstance(description, dict):
        description = description.get("value", "")

    result = {
        "title": data.get("title", ""),
        "description": description,
        "subjects": data.get("subjects", [])[:10],
        "covers": data.get("covers", []),
    }

    _search_cache.put(cache_key, result)
    return result
