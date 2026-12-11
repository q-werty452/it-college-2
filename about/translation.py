"""Какие поля приложения about переводятся (django-modeltranslation).

Для каждого поля из списка библиотека добавляет в базу колонки _ru, _ky, _en
и показывает их в админке. На сайте obj.<поле> отдаёт текст на текущем языке.
"""
from modeltranslation.translator import TranslationOptions, register

from .models import (
    AboutPage, AboutFeature, AboutCardStat, AboutCounter, AboutValue,
    AboutMilestone, AboutAdvantage, AboutLinkCard, GalleryImage,
)


class AboutTranslation(TranslationOptions):
    # Пустой перевод ("") считаем отсутствующим и показываем русский текст.
    # Без этого у полей со значением по умолчанию (например «О нас»)
    # пустой английский заголовок выводился бы пустой строкой.
    fallback_undefined = ""


@register(AboutPage)
class AboutPageTranslation(AboutTranslation):
    fields = (
        "hero_title", "hero_subtitle",
        "about_tag", "about_title", "about_text",
        "badge_text", "card_title", "card_text",
        "values_tag", "values_title", "values_subtitle",
        "history_tag", "history_title", "history_subtitle",
        "adv_tag", "adv_title",
        "gallery_tag", "gallery_title", "gallery_subtitle",
        "team_tag", "team_title", "team_subtitle",
        "cta_title", "cta_text",
    )


@register(AboutFeature)
class AboutFeatureTranslation(AboutTranslation):
    fields = ("title", "text")


@register(AboutCardStat)
class AboutCardStatTranslation(AboutTranslation):
    fields = ("label",)


@register(AboutCounter)
class AboutCounterTranslation(AboutTranslation):
    fields = ("label",)


@register(AboutValue)
class AboutValueTranslation(AboutTranslation):
    fields = ("title", "text")


@register(AboutMilestone)
class AboutMilestoneTranslation(AboutTranslation):
    fields = ("title", "text")


@register(AboutAdvantage)
class AboutAdvantageTranslation(AboutTranslation):
    fields = ("title", "text")


@register(AboutLinkCard)
class AboutLinkCardTranslation(AboutTranslation):
    fields = ("title", "text")


@register(GalleryImage)
class GalleryImageTranslation(AboutTranslation):
    fields = ("title",)
