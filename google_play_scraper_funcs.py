"""مولّد تلقائياً — مكتبة google_play_scraper لـ APL.

مكتبة google_play_scraper للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية google_play_scraper، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GOOGLE_PLAY_SCRAPER_FUNCS = {
    "جوجل_بلي_سكرابير_فيتوريس_اب_اب": "google_play_scraper.features.app.app",
    "جوجل_بلي_سكرابير_فيتوريس_اب_بارس_دوم": "google_play_scraper.features.app.parse_dom",
    "جوجل_بلي_سكرابير_فيتوريس_بيرميسيونس_بيرميسيونس": "google_play_scraper.features.permissions.permissions",
    "جوجل_بلي_سكرابير_فيتوريس_ريفيوس_ريفيوس": "google_play_scraper.features.reviews.reviews",
    "جوجل_بلي_سكرابير_فيتوريس_ريفيوس_ريفيوس_كل": "google_play_scraper.features.reviews.reviews_all",
    "جوجل_بلي_سكرابير_فيتوريس_سيرتش_سيرتش": "google_play_scraper.features.search.search",
    "جوجل_بلي_سكرابير_كونستانتس_جوجل_بلي_ديفيك": "google_play_scraper.constants.google_play.Device",
    "جوجل_بلي_سكرابير_كونستانتس_جوجل_بلي_رتّب": "google_play_scraper.constants.google_play.Sort",
    "جوجل_بلي_سكرابير_كونستانتس_ريجيكس_ريجيكس": "google_play_scraper.constants.regex.Regex",
    "جوجل_بلي_سكرابير_كونستانتس_ريكويست_فورمات": "google_play_scraper.constants.request.Format",
    "جوجل_بلي_سكرابير_كونستانتس_ريكويست_فورمات_بويلد": "google_play_scraper.constants.request.Format.build",
    "جوجل_بلي_سكرابير_كونستانتس_ريكويست_فورمات_بويلد_بودي": "google_play_scraper.constants.request.Format.build_body",
    "جوجل_بلي_سكرابير_كونستانتس_ريكويست_فورماتس": "google_play_scraper.constants.request.Formats",
    "جوجل_بلي_سكرابير_كونستانتس_يليمينت_جلب_كاتيجوريس": "google_play_scraper.constants.element.get_categories",
    "جوجل_بلي_سكرابير_كونستانتس_يليمينت_يكستراكت_كاتيجوريس": "google_play_scraper.constants.element.extract_categories",
    "جوجل_بلي_سكرابير_كونستانتس_يليمينت_يليمينت_سبيك": "google_play_scraper.constants.element.ElementSpec",
    "جوجل_بلي_سكرابير_كونستانتس_يليمينت_يليمينت_سبيك_يكستراكت_كونتينت": "google_play_scraper.constants.element.ElementSpec.extract_content",
    "جوجل_بلي_سكرابير_كونستانتس_يليمينت_يليمينت_سبيكس": "google_play_scraper.constants.element.ElementSpecs",
    "جوجل_بلي_سكرابير_وتيلس_بيانات_بروسيسورس_ونيسكاب_نص": "google_play_scraper.utils.data_processors.unescape_text",
    "جوجل_بلي_سكرابير_وتيلس_ريكويست_بوست": "google_play_scraper.utils.request.post",
    "جوجل_بلي_سكرابير_وتيلس_ريكويست_جلب": "google_play_scraper.utils.request.get",
    "جوجل_بلي_سكرابير_وتيلس_نيستيد_لوكوب": "google_play_scraper.utils.nested_lookup",
    "جوجل_بلي_سكرابير_يكسيبتيونس_جوجل_بلي_سكرابير_استثناء": "google_play_scraper.exceptions.GooglePlayScraperException",
    "جوجل_بلي_سكرابير_يكسيبتيونس_ريفيو_باج_خطأ": "google_play_scraper.exceptions.ReviewPageError",
    "جوجل_بلي_سكرابير_يكسيبتيونس_نوت_فاوند_خطأ": "google_play_scraper.exceptions.NotFoundError",
    "جوجل_بلي_سكرابير_يكسيبتيونس_يكسترا_HTTP_خطأ": "google_play_scraper.exceptions.ExtraHTTPError",
}

GOOGLE_PLAY_SCRAPER_CONSTS = {
    "جوجل_بلي_سكرابير_فيتوريس_اب_افتراضي_مهلة": "google_play_scraper.features.app.DEFAULT_TIMEOUT",
    "جوجل_بلي_سكرابير_فيتوريس_بيرميسيونس_افتراضي_مهلة": "google_play_scraper.features.permissions.DEFAULT_TIMEOUT",
    "جوجل_بلي_سكرابير_فيتوريس_ريفيوس_MAX_COUNT_EACH_FETCH": "google_play_scraper.features.reviews.MAX_COUNT_EACH_FETCH",
    "جوجل_بلي_سكرابير_فيتوريس_ريفيوس_افتراضي_مهلة": "google_play_scraper.features.reviews.DEFAULT_TIMEOUT",
    "جوجل_بلي_سكرابير_فيتوريس_سيرتش_افتراضي_مهلة": "google_play_scraper.features.search.DEFAULT_TIMEOUT",
    "جوجل_بلي_سكرابير_كونستانتس_جوجل_بلي_ديفيك_TV": "google_play_scraper.constants.google_play.Device.TV",
    "جوجل_بلي_سكرابير_كونستانتس_جوجل_بلي_ديفيك_تابليت": "google_play_scraper.constants.google_play.Device.TABLET",
    "جوجل_بلي_سكرابير_كونستانتس_جوجل_بلي_ديفيك_تشروميبوك": "google_play_scraper.constants.google_play.Device.CHROMEBOOK",
    "جوجل_بلي_سكرابير_كونستانتس_جوجل_بلي_ديفيك_موبيل": "google_play_scraper.constants.google_play.Device.MOBILE",
    "جوجل_بلي_سكرابير_كونستانتس_جوجل_بلي_رتّب_MOST_ريليفانت": "google_play_scraper.constants.google_play.Sort.MOST_RELEVANT",
    "جوجل_بلي_سكرابير_كونستانتس_جوجل_بلي_رتّب_راتينج": "google_play_scraper.constants.google_play.Sort.RATING",
    "جوجل_بلي_سكرابير_كونستانتس_جوجل_بلي_رتّب_نيويست": "google_play_scraper.constants.google_play.Sort.NEWEST",
    "جوجل_بلي_سكرابير_كونستانتس_ريكويست_PLAY_STORE_BASE_URL": "google_play_scraper.constants.request.PLAY_STORE_BASE_URL",
    "جوجل_بلي_سكرابير_وتيلس_ريكويست_MAX_ريتريس": "google_play_scraper.utils.request.MAX_RETRIES",
    "جوجل_بلي_سكرابير_وتيلس_ريكويست_RATE_LIMIT_DELAY": "google_play_scraper.utils.request.RATE_LIMIT_DELAY",
    "جوجل_بلي_سكرابير_وتيلس_ريكويست_افتراضي_مهلة": "google_play_scraper.utils.request.DEFAULT_TIMEOUT",
}

IMPORT_MODULES = ['google_play_scraper', 'google_play_scraper.constants.element', 'google_play_scraper.constants.google_play', 'google_play_scraper.constants.regex', 'google_play_scraper.constants.request', 'google_play_scraper.exceptions', 'google_play_scraper.features.app', 'google_play_scraper.features.permissions', 'google_play_scraper.features.reviews', 'google_play_scraper.features.search', 'google_play_scraper.utils', 'google_play_scraper.utils.data_processors', 'google_play_scraper.utils.request']
IMPORT_CHECK = r"(?<![\w.])(?:google_play_scraper)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GOOGLE_PLAY_SCRAPER_HELP = [
    "# google_play_scraper - مكتبة google_play_scraper للغة APL",
]

_GOOGLE_PLAY_SCRAPER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _google_play_scraper_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GOOGLE_PLAY_SCRAPER_CONSTS:
        return GOOGLE_PLAY_SCRAPER_CONSTS[word]
    if word in GOOGLE_PLAY_SCRAPER_FUNCS:
        return GOOGLE_PLAY_SCRAPER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GOOGLE_PLAY_SCRAPER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GOOGLE_PLAY_SCRAPER_TOKEN.sub(_google_play_scraper_replace, text)
