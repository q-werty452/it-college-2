"""python manage.py seed_about — заполняет страницу «О нас» стартовым контентом.

Запуск безопасен в любой момент:
- на пустой странице создаёт все блоки сразу на трёх языках;
- на уже заполненной только дописывает недостающие переводы
  и ничего не меняет из того, что написано в админке.
"""
from django.core.management.base import BaseCommand

from about.models import (
    AboutPage, AboutFeature, AboutCardStat, AboutCounter, AboutValue,
    AboutMilestone, AboutAdvantage, AboutLinkCard,
)

# Тексты страницы: {поле AboutPage: (русский, кыргызский, английский)}
PAGE = {
    "hero_title": ("О нас", "Биз жөнүндө", "About Us"),
    "hero_subtitle": (
        "IT COLLEGE — место, где будущие программисты, дизайнеры и аналитики получают практические навыки и уверенный старт в профессии.",
        "IT COLLEGE — келечектеги программисттер, дизайнерлер жана аналитиктер практикалык көндүмдөргө ээ болуп, кесипте ишенимдүү старт алган жер.",
        "IT COLLEGE is a place where future programmers, designers and analysts gain practical skills and a confident start in their profession.",
    ),
    "about_tag": ("О колледже", "Колледж жөнүндө", "About the College"),
    "about_title": (
        "Учим тому, что востребовано на рынке",
        "Рынокто талап кылынган нерселерге үйрөтөбүз",
        "We teach what the market demands",
    ),
    "about_text": (
        "IT COLLEGE готовит специалистов среднего звена в сфере информационных технологий. Мы выстраиваем обучение вокруг реальных проектов, современных инструментов и тесной связи с работодателями — чтобы выпускник приходил на первое собеседование с готовым портфолио.",
        "IT COLLEGE маалымат технологиялары тармагында орто звенодогу адистерди даярдайт. Биз окутууну реалдуу долбоорлордун, заманбап куралдардын жана иш берүүчүлөр менен тыгыз байланыштын тегерегинде уюштурабыз — бүтүрүүчү биринчи маегине даяр портфолио менен келиши үчүн.",
        "IT COLLEGE trains mid-level specialists in information technology. We build our teaching around real projects, modern tools and close ties with employers, so that graduates arrive at their first interview with a ready portfolio.",
    ),
    "badge_text": (
        "Диплом государственного образца",
        "Мамлекеттик үлгүдөгү диплом",
        "State-recognized diploma",
    ),
    "card_title": ("IT COLLEGE", "IT COLLEGE", "IT COLLEGE"),
    "card_text": (
        "Современное образование в сфере IT — от основ программирования до дизайна и цифровой экономики.",
        "IT тармагындагы заманбап билим — программалоонун негиздеринен дизайнга жана санариптик экономикага чейин.",
        "Modern IT education — from programming fundamentals to design and the digital economy.",
    ),
    "values_tag": ("Миссия и ценности", "Миссия жана баалуулуктар", "Mission and Values"),
    "values_title": ("Во что мы верим", "Биз эмнеге ишенебиз", "What we believe in"),
    "values_subtitle": (
        "Принципы, на которых строится вся жизнь колледжа — от учебных планов до общения со студентами.",
        "Колледждин бүт жашоосу — окуу пландарынан студенттер менен баарлашууга чейин — курулган принциптер.",
        "The principles behind everything we do at the college — from curricula to how we work with students.",
    ),
    "history_tag": ("История", "Тарых", "History"),
    "history_title": ("Наш путь", "Биздин жол", "Our Journey"),
    "history_subtitle": (
        "Ключевые этапы развития колледжа.",
        "Колледждин өнүгүүсүнүн негизги баскычтары.",
        "Key milestones in the college's development.",
    ),
    "adv_tag": ("Преимущества", "Артыкчылыктар", "Advantages"),
    "adv_title": (
        "Почему выбирают IT COLLEGE",
        "Эмне үчүн IT COLLEGE тандалат",
        "Why choose IT COLLEGE",
    ),
    "gallery_tag": ("Галерея", "Галерея", "Gallery"),
    "gallery_title": ("Жизнь колледжа", "Колледждин жашоосу", "College Life"),
    "gallery_subtitle": (
        "Аудитории, мероприятия и студенческие будни в фотографиях.",
        "Аудиториялар, иш-чаралар жана студенттик күндөлүк турмуш сүрөттөрдө.",
        "Classrooms, events and everyday student life in photos.",
    ),
    "team_tag": ("Команда", "Команда", "Team"),
    "team_title": ("Люди колледжа", "Колледждин адамдары", "The People of the College"),
    "team_subtitle": (
        "Познакомьтесь с теми, кто отвечает за качество обучения, и с нашими выпускниками.",
        "Окутуунун сапаты үчүн жооптуу адамдар жана биздин бүтүрүүчүлөр менен таанышыңыз.",
        "Meet the people responsible for the quality of education, and our graduates.",
    ),
    "cta_title": (
        "Готовы стать частью IT COLLEGE?",
        "IT COLLEGE'дин бир бөлүгү болууга даярсызбы?",
        "Ready to become part of IT COLLEGE?",
    ),
    "cta_text": (
        "Подайте документы онлайн или приходите на день открытых дверей — мы расскажем о программах и ответим на все вопросы.",
        "Документтериңизди онлайн тапшырыңыз же ачык эшиктер күнүнө келиңиз — биз программалар жөнүндө айтып берип, бардык суроолорго жооп беребиз.",
        "Submit your documents online or come to an open day — we'll tell you about our programs and answer all your questions.",
    ),
}

# Списки страницы. В каждой строке обычные поля (icon, number, url_name...)
# и переводимые поля в виде кортежа (русский, кыргызский, английский).
FEATURES = [
    dict(icon="code",
         title=("Практика с первого курса", "Биринчи курстан практика", "Hands-on practice from year one"),
         text=("Лабораторные, мини-проекты и командная разработка вместо чистой теории.",
               "Таза теориянын ордуна лабораториялык иштер, мини-долбоорлор жана командалык иштеп чыгуу.",
               "Labs, mini-projects and team development instead of pure theory.")),
    dict(icon="users",
         title=("Опытные преподаватели", "Тажрыйбалуу окутуучулар", "Experienced teachers"),
         text=("Педагоги и практики из индустрии, которые знают, что нужно на работе.",
               "Иште эмне керек экенин билген педагогдор жана индустриядан келген практиктер.",
               "Educators and industry practitioners who know what it takes on the job.")),
    dict(icon="briefcase",
         title=("Стажировки и трудоустройство", "Стажировка жана жумушка орноштуруу", "Internships and job placement"),
         text=("Сотрудничество с компаниями-партнёрами и поддержка при поиске первой работы.",
               "Өнөктөш компаниялар менен кызматташуу жана биринчи жумушту издөөдө колдоо.",
               "Cooperation with partner companies and support in finding a first job.")),
]

CARD_STATS = [
    dict(number="2023", label=("год основания", "негизделген жылы", "year founded")),
    dict(number="1500+", label=("студентов", "студент", "students")),
    dict(number="8", label=("программ обучения", "окуу программасы", "study programs")),
    dict(number="50+", label=("партнёров", "өнөктөш", "partners")),
]

COUNTERS = [
    dict(icon="graduation", value=1500, suffix="+", label=("Студентов обучается", "Студент окуйт", "Students enrolled")),
    dict(icon="users", value=80, suffix="+", label=("Преподавателей", "Окутуучу", "Teachers")),
    dict(icon="grid", value=8, suffix="", label=("Программ обучения", "Окуу программасы", "Study programs")),
    dict(icon="briefcase", value=50, suffix="+", label=("Компаний-партнёров", "Өнөктөш компания", "Partner companies")),
]

VALUES = [
    dict(icon="target",
         title=("Наша миссия", "Биздин миссия", "Our mission"),
         text=("Давать доступное качественное образование в сфере IT и растить специалистов, способных развивать цифровую экономику страны.",
               "IT тармагында жеткиликтүү сапаттуу билим берүү жана өлкөнүн санариптик экономикасын өнүктүрүүгө жөндөмдүү адистерди тарбиялоо.",
               "To provide accessible, high-quality IT education and nurture specialists capable of developing the country's digital economy.")),
    dict(icon="star",
         title=("Качество", "Сапат", "Quality"),
         text=("Актуальные программы, современное оборудование и регулярное обновление курсов вместе с индустрией.",
               "Актуалдуу программалар, заманбап жабдуулар жана курстарды индустрия менен бирге үзгүлтүксүз жаңыртуу.",
               "Up-to-date programs, modern equipment and courses regularly refreshed together with the industry.")),
    dict(icon="pencil",
         title=("Практика", "Практика", "Practice"),
         text=("Учимся делать, а не только слушать: проекты, хакатоны и стажировки — часть учебного процесса.",
               "Угуп гана койбостон, иштеп үйрөнөбүз: долбоорлор, хакатондор жана стажировкалар — окуу процессинин бир бөлүгү.",
               "We learn by doing, not just listening: projects, hackathons and internships are part of the curriculum.")),
    dict(icon="heart",
         title=("Поддержка", "Колдоо", "Support"),
         text=("Внимательное отношение к каждому студенту: кураторы, наставники и комфортная среда для учёбы.",
               "Ар бир студентке көңүл буруу: кураторлор, насаатчылар жана окууга ыңгайлуу чөйрө.",
               "Attention to every student: curators, mentors and a comfortable learning environment.")),
    dict(icon="globe",
         title=("Открытость", "Ачыктык", "Openness"),
         text=("Сотрудничаем с компаниями, вузами и международными программами, открывая студентам новые возможности.",
               "Компаниялар, жогорку окуу жайлары жана эл аралык программалар менен кызматташып, студенттерге жаңы мүмкүнчүлүктөрдү ачабыз.",
               "We work with companies, universities and international programs, opening new opportunities for students.")),
    dict(icon="trend",
         title=("Развитие", "Өнүгүү", "Growth"),
         text=("Поощряем любопытство и самостоятельность — чтобы выпускники продолжали учиться и расти всю карьеру.",
               "Кызыгуучулукту жана өз алдынчалыкты колдойбуз — бүтүрүүчүлөр бүт карьерасында үйрөнүп, өсүүнү улантышы үчүн.",
               "We encourage curiosity and independence so graduates keep learning and growing throughout their careers.")),
]

MILESTONES = [
    dict(year="2023",
         title=("Основание колледжа", "Колледждин негизделиши", "Founding of the college"),
         text=("Открыт набор на первые IT-программы. Начало работы с первой группой студентов.",
               "Алгачкы IT-программаларга кабыл алуу ачылды. Студенттердин биринчи тобу менен иш башталды.",
               "Enrollment opened for the first IT programs. Work began with the first group of students.")),
    dict(year="2024",
         title=("Расширение программ", "Программалардын кеңейиши", "Program expansion"),
         text=("Появились новые направления, запущена электронная система обучения E-bilim, оснащены компьютерные лаборатории.",
               "Жаңы багыттар пайда болду, E-bilim электрондук окутуу системасы ишке киргизилди, компьютердик лабораториялар жабдылды.",
               "New tracks appeared, the E-bilim e-learning system was launched and computer labs were equipped.")),
    dict(year="2025",
         title=("Партнёрства с индустрией", "Индустрия менен өнөктөштүк", "Industry partnerships"),
         text=("Заключены соглашения с IT-компаниями о стажировках и совместных проектах.",
               "IT-компаниялар менен стажировкалар жана биргелешкен долбоорлор боюнча макулдашуулар түзүлдү.",
               "Agreements were signed with IT companies on internships and joint projects.")),
    dict(year="2026",
         title=("Сегодня", "Бүгүн", "Today"),
         text=("Молодой и быстрорастущий колледж, который каждый год расширяет набор и учебные программы.",
               "Жаш жана тез өсүп жаткан колледж, жыл сайын кабылдоону жана окуу программаларын кеңейтип келет.",
               "A young, fast-growing college that expands its enrollment and programs every year.")),
]

ADVANTAGES = [
    dict(icon="monitor",
         title=("Современные лаборатории", "Заманбап лабораториялар", "Modern labs"),
         text=("Компьютерные классы с актуальным ПО и оборудованием.",
               "Актуалдуу программалык камсыздоосу жана жабдуулары бар компьютердик класстар.",
               "Computer classrooms with up-to-date software and equipment.")),
    dict(icon="book",
         title=("Актуальные программы", "Актуалдуу программалар", "Relevant programs"),
         text=("Учебные планы обновляются вместе с требованиями рынка.",
               "Окуу пландары рыноктун талаптары менен бирге жаңыртылат.",
               "Curricula are updated along with market requirements.")),
    dict(icon="user",
         title=("Наставничество", "Насаатчылык", "Mentoring"),
         text=("Кураторы и менторы сопровождают студентов на всём пути.",
               "Кураторлор жана менторлор студенттерге бүт жол бою шериктеш болот.",
               "Curators and mentors support students every step of the way.")),
    dict(icon="briefcase",
         title=("Стажировки", "Стажировкалар", "Internships"),
         text=("Практика в компаниях-партнёрах ещё во время учёбы.",
               "Окуу учурунда эле өнөктөш компанияларда практика.",
               "Practice at partner companies while still studying.")),
    dict(icon="bolt",
         title=("Мероприятия и хакатоны", "Иш-чаралар жана хакатондор", "Events and hackathons"),
         text=("Конкурсы, олимпиады и встречи с профессионалами отрасли.",
               "Конкурстар, олимпиадалар жана тармактын профессионалдары менен жолугушуулар.",
               "Contests, olympiads and meetings with industry professionals.")),
    dict(icon="award",
         title=("Диплом государственного образца", "Мамлекеттик үлгүдөгү диплом", "State-recognized diploma"),
         text=("Документ, который признают работодатели и вузы.",
               "Иш берүүчүлөр жана жогорку окуу жайлары тааныган документ.",
               "A document recognized by employers and universities.")),
]

LINK_CARDS = [
    dict(icon="user", url_name="director-url",
         title=("Директор", "Директор", "Director"),
         text=("Обращение директора и стратегия развития колледжа.",
               "Директордун кайрылуусу жана колледждин өнүгүү стратегиясы.",
               "The director's address and the college's development strategy.")),
    dict(icon="users", url_name="sotrudniki-url",
         title=("Сотрудники", "Кызматкерлер", "Staff"),
         text=("Преподаватели и административная команда колледжа.",
               "Колледждин окутуучулары жана административдик команда.",
               "The college's teachers and administrative team.")),
    dict(icon="graduation", url_name="graduates-url",
         title=("Выпускники", "Бүтүрүүчүлөр", "Graduates"),
         text=("Истории успеха тех, кто начал карьеру в IT с нашего колледжа.",
               "Карьерасын IT тармагында биздин колледжден баштагандардын ийгилик окуялары.",
               "Success stories of those who started their IT careers at our college.")),
]


def fill_translations(obj, texts):
    """Дописывает недостающие переводы в колонки modeltranslation (поле_ru / _ky / _en).

    texts: {"title": ("рус", "кырг", "англ"), ...}
    Текст, уже написанный в админке, не трогаем. Перевод считаем недостающим,
    если он пустой или совпадает с русским: AboutPage.load() при создании
    кладёт русское значение по умолчанию во все три языка.
    Возвращает True, если что-то изменилось и запись нужно сохранить.
    """
    changed = False
    for name, (ru, ky, en) in texts.items():
        ru_field = f"{name}_ru"
        if not getattr(obj, ru_field):
            setattr(obj, ru_field, ru)
            changed = True
        ru_now = getattr(obj, ru_field)
        for lang, new in (("ky", ky), ("en", en)):
            field = f"{name}_{lang}"
            current = getattr(obj, field)
            if (not current or current == ru_now) and current != new:
                setattr(obj, field, new)
                changed = True
    return changed


class Command(BaseCommand):
    help = (
        "Заполняет страницу «О нас» (рус / кырг / англ). Безопасно запускать повторно: "
        "на пустой странице создаёт весь контент, на заполненной — только дописывает пустые переводы."
    )

    def handle(self, *args, **options):
        page = AboutPage.load()
        created = updated = 0
        # Первый запуск = списков ещё нет. Только тогда создаём новые записи.
        first_run = not (page.features.exists() or page.values.exists())

        if fill_translations(page, PAGE):
            page.save()
            updated += 1

        def sync(model, rows, key):
            """Создаёт или дополняет записи одного списка.

            key — поле, по русскому тексту которого ищем уже существующую запись
            (например, "title": пункт «Наша миссия» найдётся по title_ru).
            """
            nonlocal created, updated
            existing = {getattr(o, f"{key}_ru"): o for o in model.objects.filter(page=page)}
            for order, row in enumerate(rows):
                # row: обычные поля (icon, number, ...) + переводимые {поле: (ru, ky, en)}
                plain = {k: v for k, v in row.items() if not isinstance(v, tuple)}
                texts = {k: v for k, v in row.items() if isinstance(v, tuple)}
                obj = existing.get(texts[key][0])
                if obj is None:
                    if not first_run:
                        continue  # страница уже ведётся в админке — удалённое не воскрешаем
                    obj = model(page=page, order=order, **plain)
                    fill_translations(obj, texts)
                    obj.save()
                    created += 1
                elif fill_translations(obj, texts):
                    obj.save()
                    updated += 1

        sync(AboutFeature, FEATURES, "title")
        sync(AboutCardStat, CARD_STATS, "label")
        sync(AboutCounter, COUNTERS, "label")
        sync(AboutValue, VALUES, "title")
        sync(AboutMilestone, MILESTONES, "title")
        sync(AboutAdvantage, ADVANTAGES, "title")
        sync(AboutLinkCard, LINK_CARDS, "title")

        self.stdout.write(self.style.SUCCESS(
            f"Готово: создано записей — {created}, дополнено переводами — {updated}."
        ))
