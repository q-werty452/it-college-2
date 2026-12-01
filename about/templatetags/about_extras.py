from django import template
from django.utils.safestring import mark_safe

from about.i18n import pick
from about.icons import ICONS

register = template.Library()


@register.filter
def svg_icon(key):
    """Возвращает внутренности <svg> для выбранной в админке иконки."""
    return mark_safe(ICONS.get(key, ICONS["check"]))


@register.filter
def tr(obj, field):
    """{{ page|tr:"hero_title" }} — текст поля на текущем языке сайта (ru/ky/en)."""
    return pick(obj, field)
