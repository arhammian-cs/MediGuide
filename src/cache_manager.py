from langchain_core.globals import set_llm_cache
from langchain_core.caches import InMemoryCache
from langchain_community.cache import SQLiteCache


def set_cache(cache_type):

    if cache_type == "InMemoryCache":

        set_llm_cache(
            InMemoryCache()
        )

        return "InMemoryCache enabled"


    elif cache_type == "SQLiteCache":

        set_llm_cache(
            SQLiteCache(
                database_path="cache.db"
            )
        )

        return "SQLiteCache enabled"


    else:

        set_llm_cache(None)

        return "Caching disabled"