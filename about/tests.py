from io import StringIO

from django.core.management import call_command
from django.test import TestCase


class AboutPageTests(TestCase):
    def test_empty_pages_open(self):
        for lang in ('ru', 'en', 'ky'):
            for url in ('about/', 'about/gallery/'):
                response = self.client.get(f'/{lang}/{url}')
                self.assertEqual(response.status_code, 200, f'/{lang}/{url}')

    def test_seeded_page(self):
        call_command('seed_about', stdout=StringIO())
        response = self.client.get('/ru/about/')
        self.assertContains(response, '<title>О нас — IT COLLEGE</title>', html=False)
        self.assertContains(response, 'Практика с первого курса')
        self.assertContains(response, 'href="/ru/director/"')

    def test_seeded_page_translations(self):
        call_command('seed_about', stdout=StringIO())
        self.assertContains(self.client.get('/ky/about/'), 'Биринчи курстан практика')
        self.assertContains(self.client.get('/en/about/'), 'Hands-on practice from year one')

    def test_empty_translation_falls_back_to_russian(self):
        from about.models import AboutPage
        page = AboutPage.load()
        # пустой английский перевод у поля со значением по умолчанию («О нас»)
        # должен показывать русский текст, а не пустую строку
        page.hero_title_ru, page.hero_title_en = 'Про колледж', ''
        page.save()
        self.assertContains(self.client.get('/en/about/'), '<h1>Про колледж</h1>', html=False)
