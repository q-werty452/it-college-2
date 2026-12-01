"""Выбор текста на нужном языке: русский / кыргызский / английский."""
from django.utils.translation import get_language

# какие коды языка Django считаем кыргызским / английским
_LANG_MAP = {"ky": "ky", "kg": "ky", "en": "en"}


def current_suffix():
    """'ky', 'en' или '' (русский — основной язык)."""
    code = (get_language() or "ru").split("-")[0].lower()
    return _LANG_MAP.get(code, "")


def pick(obj, field):
    """Возвращает obj.<field> на текущем языке. Если перевод пуст — русский."""
    suffix = current_suffix()
    if suffix:
        value = getattr(obj, f"{field}_{suffix}", "")
        if value:
            return value
    return getattr(obj, field)
