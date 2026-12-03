"""Exact dictionary pronunciations for standalone spoken-title verification.

This is recognition normalization, not a TTS respelling table. No script words,
audio bytes, numeric ranks or subtitle text are changed.
"""
from __future__ import annotations

import re
from functools import lru_cache


@lru_cache(maxsize=1)
def _lexicon() -> dict:
    try:
        import cmudict
    except ImportError:
        # A missing optional normalization route must never accept uncertain speech.
        return {}
    return cmudict.dict()


@lru_cache(maxsize=2048)
def pronunciation_forms(token: str) -> frozenset[str]:
    """Known complete English pronunciations, retaining vowel and consonant identity."""
    if not re.fullmatch(r"[a-z]{1,64}", token):
        return frozenset()
    variants = _lexicon().get(token, ())
    return frozenset(
        "@" + ".".join(re.sub(r"\d", "", phone) for phone in phones)
        for phones in variants[:4]
        if phones
    )
