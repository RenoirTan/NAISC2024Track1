from collections import Counter
import typing as t

from polyglot.detect import Detector
from polyglot.detect.base import UnknownLanguage
from textblob import TextBlob

from .bins import ALLOWED_LANGS


def text_length(text: str) -> int:
    """
    Return the number of characters in the text.
    """
    return len(text)


def char_weight(c: str) -> int:
    """
    Return the "weighted" length of a character. All characters are given a
    score of 1, while Chinese characters are given a score of 3 to reflect their
    info density.
    """
    if 0x4e00 <= ord(c) <= 0x9fff:
        return 3
    else:
        return 1


def text_weighted_length(text: str) -> int:
    return sum(map(char_weight, text))


def text_sentiment(text: str) -> float:
    return TextBlob(text).sentiment[0]


def likeliest_language(text: str, allowed_langs: t.Set[str] | None = None) -> str:
    try:
        detector = Detector(text, quiet=True)
    except UnknownLanguage:
        return "un"
    else:
        likeliest_lang = max(detector.languages, key=lambda l: l.confidence)
        name = likeliest_lang.name
        if allowed_langs is None:
            return name
        elif name in allowed_langs:
            return name
        else:
            return "un"


def detect_language(
    text: str,
    allowed_langs: t.Set[str] | None = None,
    remapping: t.Dict[str, str] | None = None
) -> str:
    tb = TextBlob(text)
    cnt = Counter()
    for sentence in tb.sentences:
        language = likeliest_language(str(sentence), allowed_langs)
        if type(remapping) == dict:
            language = remapping.get(language, language)
        cnt[language] += 1
    if len(cnt) == 0:
        return "un"
    else:
        return max(cnt)


def detect_allowed_language(text: str) -> str:
    al = ALLOWED_LANGS | {"Indonesian"}
    rm = {"Indonesian": "Malay"}
    return detect_language(text, allowed_langs=al, remapping=rm)