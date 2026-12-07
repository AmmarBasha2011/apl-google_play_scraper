# مكتبة google_play_scraper للغة APL

مكتبة google_play_scraper للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `google_play_scraper`.

## التثبيت

```
عمار مكتبة تحميل google_play_scraper
```

أو من داخل مشروعك:

```apl
استورد google_play_scraper
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `google_play_scraper`، فلازم تكون متسطبة:

```
pip install google-play-scraper
```

## الكلمات اللي بتضيفها

**42 عنصراً عربياً** (الدوال: 26، الثوابت: 16).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جوجل_بلي_سكرابير_فيتوريس_اب_اب` | `google_play_scraper.features.app.app` | دالة |
| `جوجل_بلي_سكرابير_فيتوريس_اب_بارس_دوم` | `google_play_scraper.features.app.parse_dom` | دالة |
| `جوجل_بلي_سكرابير_فيتوريس_بيرميسيونس_بيرميسيونس` | `google_play_scraper.features.permissions.permissions` | دالة |
| `جوجل_بلي_سكرابير_فيتوريس_ريفيوس_ريفيوس` | `google_play_scraper.features.reviews.reviews` | دالة |
| `جوجل_بلي_سكرابير_فيتوريس_ريفيوس_ريفيوس_كل` | `google_play_scraper.features.reviews.reviews_all` | دالة |
| `جوجل_بلي_سكرابير_فيتوريس_سيرتش_سيرتش` | `google_play_scraper.features.search.search` | دالة |
| `جوجل_بلي_سكرابير_كونستانتس_جوجل_بلي_ديفيك` | `google_play_scraper.constants.google_play.Device` | دالة |
| `جوجل_بلي_سكرابير_كونستانتس_جوجل_بلي_رتّب` | `google_play_scraper.constants.google_play.Sort` | دالة |
| `جوجل_بلي_سكرابير_كونستانتس_ريجيكس_ريجيكس` | `google_play_scraper.constants.regex.Regex` | دالة |
| `جوجل_بلي_سكرابير_كونستانتس_ريكويست_فورمات` | `google_play_scraper.constants.request.Format` | دالة |
| `جوجل_بلي_سكرابير_كونستانتس_ريكويست_فورمات_بويلد` | `google_play_scraper.constants.request.Format.build` | دالة |
| `جوجل_بلي_سكرابير_كونستانتس_ريكويست_فورمات_بويلد_بودي` | `google_play_scraper.constants.request.Format.build_body` | دالة |
| `جوجل_بلي_سكرابير_كونستانتس_ريكويست_فورماتس` | `google_play_scraper.constants.request.Formats` | دالة |
| `جوجل_بلي_سكرابير_كونستانتس_يليمينت_جلب_كاتيجوريس` | `google_play_scraper.constants.element.get_categories` | دالة |
| `جوجل_بلي_سكرابير_كونستانتس_يليمينت_يكستراكت_كاتيجوريس` | `google_play_scraper.constants.element.extract_categories` | دالة |
| `جوجل_بلي_سكرابير_كونستانتس_يليمينت_يليمينت_سبيك` | `google_play_scraper.constants.element.ElementSpec` | دالة |
| `جوجل_بلي_سكرابير_كونستانتس_يليمينت_يليمينت_سبيك_يكستراكت_كونتينت` | `google_play_scraper.constants.element.ElementSpec.extract_content` | دالة |
| `جوجل_بلي_سكرابير_كونستانتس_يليمينت_يليمينت_سبيكس` | `google_play_scraper.constants.element.ElementSpecs` | دالة |
| `جوجل_بلي_سكرابير_وتيلس_بيانات_بروسيسورس_ونيسكاب_نص` | `google_play_scraper.utils.data_processors.unescape_text` | دالة |
| `جوجل_بلي_سكرابير_وتيلس_ريكويست_بوست` | `google_play_scraper.utils.request.post` | دالة |
| `جوجل_بلي_سكرابير_وتيلس_ريكويست_جلب` | `google_play_scraper.utils.request.get` | دالة |
| `جوجل_بلي_سكرابير_وتيلس_نيستيد_لوكوب` | `google_play_scraper.utils.nested_lookup` | دالة |
| `جوجل_بلي_سكرابير_يكسيبتيونس_جوجل_بلي_سكرابير_استثناء` | `google_play_scraper.exceptions.GooglePlayScraperException` | دالة |
| `جوجل_بلي_سكرابير_يكسيبتيونس_ريفيو_باج_خطأ` | `google_play_scraper.exceptions.ReviewPageError` | دالة |
| `جوجل_بلي_سكرابير_يكسيبتيونس_نوت_فاوند_خطأ` | `google_play_scraper.exceptions.NotFoundError` | دالة |
| `جوجل_بلي_سكرابير_يكسيبتيونس_يكسترا_HTTP_خطأ` | `google_play_scraper.exceptions.ExtraHTTPError` | دالة |
| `جوجل_بلي_سكرابير_فيتوريس_اب_افتراضي_مهلة` | `google_play_scraper.features.app.DEFAULT_TIMEOUT` | ثابت |
| `جوجل_بلي_سكرابير_فيتوريس_بيرميسيونس_افتراضي_مهلة` | `google_play_scraper.features.permissions.DEFAULT_TIMEOUT` | ثابت |
| `جوجل_بلي_سكرابير_فيتوريس_ريفيوس_MAX_COUNT_EACH_FETCH` | `google_play_scraper.features.reviews.MAX_COUNT_EACH_FETCH` | ثابت |
| `جوجل_بلي_سكرابير_فيتوريس_ريفيوس_افتراضي_مهلة` | `google_play_scraper.features.reviews.DEFAULT_TIMEOUT` | ثابت |
| `جوجل_بلي_سكرابير_فيتوريس_سيرتش_افتراضي_مهلة` | `google_play_scraper.features.search.DEFAULT_TIMEOUT` | ثابت |
| `جوجل_بلي_سكرابير_كونستانتس_جوجل_بلي_ديفيك_TV` | `google_play_scraper.constants.google_play.Device.TV` | ثابت |
| `جوجل_بلي_سكرابير_كونستانتس_جوجل_بلي_ديفيك_تابليت` | `google_play_scraper.constants.google_play.Device.TABLET` | ثابت |
| `جوجل_بلي_سكرابير_كونستانتس_جوجل_بلي_ديفيك_تشروميبوك` | `google_play_scraper.constants.google_play.Device.CHROMEBOOK` | ثابت |
| `جوجل_بلي_سكرابير_كونستانتس_جوجل_بلي_ديفيك_موبيل` | `google_play_scraper.constants.google_play.Device.MOBILE` | ثابت |
| `جوجل_بلي_سكرابير_كونستانتس_جوجل_بلي_رتّب_MOST_ريليفانت` | `google_play_scraper.constants.google_play.Sort.MOST_RELEVANT` | ثابت |
| `جوجل_بلي_سكرابير_كونستانتس_جوجل_بلي_رتّب_راتينج` | `google_play_scraper.constants.google_play.Sort.RATING` | ثابت |
| `جوجل_بلي_سكرابير_كونستانتس_جوجل_بلي_رتّب_نيويست` | `google_play_scraper.constants.google_play.Sort.NEWEST` | ثابت |
| `جوجل_بلي_سكرابير_كونستانتس_ريكويست_PLAY_STORE_BASE_URL` | `google_play_scraper.constants.request.PLAY_STORE_BASE_URL` | ثابت |
| `جوجل_بلي_سكرابير_وتيلس_ريكويست_MAX_ريتريس` | `google_play_scraper.utils.request.MAX_RETRIES` | ثابت |
| `جوجل_بلي_سكرابير_وتيلس_ريكويست_RATE_LIMIT_DELAY` | `google_play_scraper.utils.request.RATE_LIMIT_DELAY` | ثابت |
| `جوجل_بلي_سكرابير_وتيلس_ريكويست_افتراضي_مهلة` | `google_play_scraper.utils.request.DEFAULT_TIMEOUT` | ثابت |
