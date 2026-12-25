"""
Node Searching with Cache.

Each search function caches up to 32 results for hashable arguments.
Calls with unhashable arguments bypass the cache.

Use cached searches on stable trees. After modifying the tree or changing
the state used by a filter, clear each affected function's cache, for
example with ``findall.cache_clear()``, or use :any:`search` instead.
"""

from functools import lru_cache, wraps

from . import search

CACHE_SIZE = 32


def _cache(func):
    @lru_cache(maxsize=CACHE_SIZE)
    def cached(_node_id, node, *args, **kwargs):
        return func(node, *args, **kwargs)

    @wraps(func)
    def wrapped(node, *args, **kwargs):
        # Check the key separately so a TypeError in a filter never retries the search.
        try:
            hash((node, args, tuple(kwargs.values())))
        except TypeError:
            return func(node, *args, **kwargs)
        # Equal nodes can be the roots of different trees.
        return cached(id(node), node, *args, **kwargs)

    wrapped.cache_clear = cached.cache_clear
    wrapped.cache_info = cached.cache_info
    return wrapped


@_cache
def findall(node, filter_=None, stop=None, maxlevel=None, mincount=None, maxcount=None):
    """Identical to :any:`search.findall` but cached."""
    return search.findall(node, filter_=filter_, stop=stop, maxlevel=maxlevel, mincount=mincount, maxcount=maxcount)


@_cache
def findall_by_attr(node, value, name="name", maxlevel=None, mincount=None, maxcount=None):
    """Identical to :any:`search.findall_by_attr` but cached."""
    return search.findall_by_attr(node, value, name=name, maxlevel=maxlevel, mincount=mincount, maxcount=maxcount)


@_cache
def find(node, filter_=None, stop=None, maxlevel=None):
    """Identical to :any:`search.find` but cached."""
    return search.find(node, filter_=filter_, stop=stop, maxlevel=maxlevel)


@_cache
def find_by_attr(node, value, name="name", maxlevel=None):
    """Identical to :any:`search.find_by_attr` but cached."""
    return search.find_by_attr(node, value, name=name, maxlevel=maxlevel)
