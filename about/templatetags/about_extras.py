"""Шаблонные фильтры страницы «О нас». Подключение: {% load about_extras %}."""
from django import template
from django.utils.safestring import mark_safe

from about.icons import ICONS

register = template.Library()


@register.filter
def svg_icon(key):
    """{{ item.icon|svg_icon }} — содержимое <svg> для иконки, выбранной в админке.

    Неизвестный ключ заменяется галочкой, чтобы страница не ломалась.
    """
    return mark_safe(ICONS.get(key, ICONS["check"]))
