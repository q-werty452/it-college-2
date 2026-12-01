from django.contrib import admin
from django.shortcuts import redirect
from django.urls import reverse
from django.utils.html import format_html

from .models import (
    AboutPage, AboutFeature, AboutCardStat, AboutCounter, AboutValue,
    AboutMilestone, AboutAdvantage, AboutLinkCard, GalleryImage,
)


def tri(*names):
    """('title',) -> ('title', 'title_ky', 'title_en'): рус / кырг / англ подряд."""
    out = []
    for n in names:
        out += [n, f"{n}_ky", f"{n}_en"]
    return tuple(out)


class BaseInline(admin.StackedInline):
    """Каждый элемент списка — карточка: порядок, иконка, затем рус/кырг/англ."""
    extra = 0
    ordering = ("order",)


class FeatureInline(BaseInline):
    model = AboutFeature
    fields = ("order", "icon", *tri("title", "text"))
    verbose_name_plural = "Пункты блока «О колледже»"


class CardStatInline(BaseInline):
    model = AboutCardStat
    fields = ("order", "number", *tri("label"))
    verbose_name_plural = "Цифры в карточке справа"


class CounterInline(BaseInline):
    model = AboutCounter
    fields = ("order", "icon", "value", "suffix", *tri("label"))
    verbose_name_plural = "Счётчики статистики"


class ValueInline(BaseInline):
    model = AboutValue
    fields = ("order", "icon", *tri("title", "text"))
    verbose_name_plural = "Миссия и ценности"


class MilestoneInline(BaseInline):
    model = AboutMilestone
    fields = ("order", "year", *tri("title", "text"))
    verbose_name_plural = "История (этапы)"


class AdvantageInline(BaseInline):
    model = AboutAdvantage
    fields = ("order", "icon", *tri("title", "text"))
    verbose_name_plural = "Преимущества"


class LinkCardInline(BaseInline):
    model = AboutLinkCard
    fields = ("order", "icon", "url_name", *tri("title", "text"))
    verbose_name_plural = "Карточки-ссылки (Команда)"


@admin.register(AboutPage)
class AboutPageAdmin(admin.ModelAdmin):
    """Одна страница редактирования: тексты + все списки через inline."""

    fieldsets = (
        ("Шапка страницы", {"fields": tri("hero_title", "hero_subtitle")}),
        ("Блок «О колледже»", {"fields": tri("about_tag", "about_title", "about_text")}),
        ("Карточка справа", {"fields": tri("badge_text", "card_title", "card_text")}),
        ("Миссия и ценности (заголовки)", {"classes": ("collapse",), "fields": tri("values_tag", "values_title", "values_subtitle")}),
        ("История (заголовки)", {"classes": ("collapse",), "fields": tri("history_tag", "history_title", "history_subtitle")}),
        ("Преимущества (заголовки)", {"classes": ("collapse",), "fields": tri("adv_tag", "adv_title")}),
        ("Галерея (заголовки и лимит)", {"classes": ("collapse",), "fields": (*tri("gallery_tag", "gallery_title", "gallery_subtitle"), "gallery_limit")}),
        ("Команда (заголовки)", {"classes": ("collapse",), "fields": tri("team_tag", "team_title", "team_subtitle")}),
        ("Призыв к действию", {"classes": ("collapse",), "fields": tri("cta_title", "cta_text")}),
    )
    inlines = [
        FeatureInline, CardStatInline, CounterInline, ValueInline,
        MilestoneInline, AdvantageInline, LinkCardInline,
    ]

    def has_add_permission(self, request):
        return not AboutPage.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        obj = AboutPage.load()
        return redirect(reverse("admin:about_aboutpage_change", args=[obj.pk]))


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ("preview", "title", "title_ky", "title_en", "size", "order", "is_active", "created_at")
    list_display_links = ("preview", "title")
    list_editable = ("size", "order", "is_active")
    list_filter = ("is_active", "size")
    search_fields = ("title", "title_ky", "title_en")
    readonly_fields = ("preview_large",)
    fields = ("image", "preview_large", *tri("title"), "size", "order", "is_active")

    @admin.display(description="Фото")
    def preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="height:56px;width:80px;object-fit:cover;border-radius:6px">',
                obj.image.url,
            )
        return "—"

    @admin.display(description="Предпросмотр")
    def preview_large(self, obj):
        if obj.pk and obj.image:
            return format_html('<img src="{}" style="max-height:240px;border-radius:10px">', obj.image.url)
        return "—"
