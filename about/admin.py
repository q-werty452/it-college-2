"""Админка страницы «О нас» и галереи.

TranslationAdmin и TranslationStackedInline из django-modeltranslation сами
показывают у каждого переводимого поля три версии: [ru], [en], [ky].
Русская версия обязательна, остальные можно оставить пустыми — тогда на
сайте будет русский текст.
"""
from django.contrib import admin
from django.shortcuts import redirect
from django.urls import reverse
from django.utils.html import format_html
from modeltranslation.admin import TranslationAdmin, TranslationStackedInline

from .models import (
    AboutPage, AboutFeature, AboutCardStat, AboutCounter, AboutValue,
    AboutMilestone, AboutAdvantage, AboutLinkCard, GalleryImage,
)


# ---------- Списки внутри страницы «О нас» ----------

class BaseInline(TranslationStackedInline):
    """Каждый элемент списка — отдельная карточка с полями на трёх языках."""
    extra = 0
    ordering = ("order",)


class FeatureInline(BaseInline):
    model = AboutFeature
    verbose_name_plural = "Пункты блока «О колледже»"


class CardStatInline(BaseInline):
    model = AboutCardStat
    verbose_name_plural = "Цифры в карточке справа"


class CounterInline(BaseInline):
    model = AboutCounter
    verbose_name_plural = "Счётчики статистики"


class ValueInline(BaseInline):
    model = AboutValue
    verbose_name_plural = "Миссия и ценности"


class MilestoneInline(BaseInline):
    model = AboutMilestone
    verbose_name_plural = "История (этапы)"


class AdvantageInline(BaseInline):
    model = AboutAdvantage
    verbose_name_plural = "Преимущества"


class LinkCardInline(BaseInline):
    model = AboutLinkCard
    verbose_name_plural = "Карточки-ссылки (Команда)"


# ---------- Сама страница «О нас» ----------

@admin.register(AboutPage)
class AboutPageAdmin(TranslationAdmin):
    """Всё на одной странице: тексты по блокам + списки через inline.

    В fieldsets указаны исходные имена полей (hero_title и т. д.) —
    modeltranslation сам заменит их на hero_title_ru / _en / _ky.
    """

    fieldsets = (
        ("Шапка страницы", {"fields": ("hero_title", "hero_subtitle")}),
        ("Блок «О колледже»", {"fields": ("about_tag", "about_title", "about_text")}),
        ("Карточка справа", {"fields": ("badge_text", "card_title", "card_text")}),
        ("Миссия и ценности (заголовки)", {"classes": ("collapse",), "fields": ("values_tag", "values_title", "values_subtitle")}),
        ("История (заголовки)", {"classes": ("collapse",), "fields": ("history_tag", "history_title", "history_subtitle")}),
        ("Преимущества (заголовки)", {"classes": ("collapse",), "fields": ("adv_tag", "adv_title")}),
        ("Галерея (заголовки и лимит)", {"classes": ("collapse",), "fields": ("gallery_tag", "gallery_title", "gallery_subtitle", "gallery_limit")}),
        ("Команда (заголовки)", {"classes": ("collapse",), "fields": ("team_tag", "team_title", "team_subtitle")}),
        ("Призыв к действию", {"classes": ("collapse",), "fields": ("cta_title", "cta_text")}),
    )
    inlines = [
        FeatureInline, CardStatInline, CounterInline, ValueInline,
        MilestoneInline, AdvantageInline, LinkCardInline,
    ]

    # Страница одна: создавать вторую и удалять нельзя
    def has_add_permission(self, request):
        return not AboutPage.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        """Вместо списка из одной записи сразу открываем её редактирование."""
        obj = AboutPage.load()
        return redirect(reverse("admin:about_aboutpage_change", args=[obj.pk]))


# ---------- Галерея ----------

@admin.register(GalleryImage)
class GalleryImageAdmin(TranslationAdmin):
    list_display = ("preview", "title", "size", "order", "is_active", "created_at")
    list_display_links = ("preview", "title")
    list_editable = ("size", "order", "is_active")  # можно менять прямо в списке
    list_filter = ("is_active", "size")
    search_fields = ("title_ru", "title_ky", "title_en")
    readonly_fields = ("preview_large",)
    fields = ("image", "preview_large", "title", "size", "order", "is_active")

    @admin.display(description="Фото")
    def preview(self, obj):
        """Маленькая картинка в списке фото."""
        if obj.image:
            return format_html(
                '<img src="{}" style="height:56px;width:80px;object-fit:cover;border-radius:6px">',
                obj.image.url,
            )
        return "—"

    @admin.display(description="Предпросмотр")
    def preview_large(self, obj):
        """Крупная картинка на странице редактирования фото."""
        if obj.pk and obj.image:
            return format_html('<img src="{}" style="max-height:240px;border-radius:10px">', obj.image.url)
        return "—"
