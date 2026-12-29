Last updated: 2026-12-04

# مكتبة svcs للغة APL

مكتبة svcs للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `svcs`.

## التثبيت

```
عمار مكتبة تحميل svcs
```

أو من داخل مشروعك:

```apl
استورد svcs
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `svcs`، فلازم تكون متسطبة:

```
pip install svcs
```

## الكلمات اللي بتضيفها

**36 عنصراً عربياً** (الدوال: 34، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سفكس_ستارليت_SVCS_ميدليوار` | `svcs.starlette.SVCSMiddleware` | دالة |
| `سفكس_ستارليت_اجيت` | `svcs.starlette.aget` | دالة |
| `سفكس_ستارليت_اجيت_مجرد` | `svcs.starlette.aget_abstract` | دالة |
| `سفكس_ستارليت_جلب_بينجس` | `svcs.starlette.get_pings` | دالة |
| `سفكس_ستارليت_جلب_ريجيستري` | `svcs.starlette.get_registry` | دالة |
| `سفكس_ستارليت_سفكس_فروم` | `svcs.starlette.svcs_from` | دالة |
| `سفكس_ستارليت_ليفيسبان` | `svcs.starlette.lifespan` | دالة |
| `سفكس_فاستابي_جلب_ريجيستري` | `svcs.fastapi.get_registry` | دالة |
| `سفكس_فاستابي_ريجيستري` | `svcs.fastapi.registry` | دالة |
| `سفكس_فاستابي_كونتينير` | `svcs.fastapi.container` | دالة |
| `سفكس_فاستابي_ليفيسبان` | `svcs.fastapi.lifespan` | دالة |
| `سفكس_فلاسك_أغلق_ريجيستري` | `svcs.flask.close_registry` | دالة |
| `سفكس_فلاسك_تيردون` | `svcs.flask.teardown` | دالة |
| `سفكس_فلاسك_جلب` | `svcs.flask.get` | دالة |
| `سفكس_فلاسك_جلب_بينجس` | `svcs.flask.get_pings` | دالة |
| `سفكس_فلاسك_جلب_ريجيستري` | `svcs.flask.get_registry` | دالة |
| `سفكس_فلاسك_جلب_مجرد` | `svcs.flask.get_abstract` | دالة |
| `سفكس_فلاسك_ريجيستير_فاكتوري` | `svcs.flask.register_factory` | دالة |
| `سفكس_فلاسك_ريجيستير_قيمة` | `svcs.flask.register_value` | دالة |
| `سفكس_فلاسك_سفكس_فروم` | `svcs.flask.svcs_from` | دالة |
| `سفكس_فلاسك_وفيروريت_فاكتوري` | `svcs.flask.overwrite_factory` | دالة |
| `سفكس_فلاسك_وفيروريت_قيمة` | `svcs.flask.overwrite_value` | دالة |
| `سفكس_فلاسك_ينيت_اب` | `svcs.flask.init_app` | دالة |
| `سفكس_يكسيبتيونس_سيرفيك_نوت_فاوند_خطأ` | `svcs.exceptions.ServiceNotFoundError` | دالة |
| `سفكس_يوهتب_اجيت` | `svcs.aiohttp.aget` | دالة |
| `سفكس_يوهتب_اجيت_مجرد` | `svcs.aiohttp.aget_abstract` | دالة |
| `سفكس_يوهتب_اكلوس_ريجيستري` | `svcs.aiohttp.aclose_registry` | دالة |
| `سفكس_يوهتب_جلب_بينجس` | `svcs.aiohttp.get_pings` | دالة |
| `سفكس_يوهتب_جلب_ريجيستري` | `svcs.aiohttp.get_registry` | دالة |
| `سفكس_يوهتب_ريجيستير_فاكتوري` | `svcs.aiohttp.register_factory` | دالة |
| `سفكس_يوهتب_ريجيستير_قيمة` | `svcs.aiohttp.register_value` | دالة |
| `سفكس_يوهتب_سفكس_فروم` | `svcs.aiohttp.svcs_from` | دالة |
| `سفكس_يوهتب_سفكس_ميدليوار` | `svcs.aiohttp.svcs_middleware` | دالة |
| `سفكس_يوهتب_ينيت_اب` | `svcs.aiohttp.init_app` | دالة |
| `سفكس_ستارليت_TYPE_تشيكينج` | `svcs.starlette.TYPE_CHECKING` | ثابت |
| `سفكس_فاستابي_TYPE_تشيكينج` | `svcs.fastapi.TYPE_CHECKING` | ثابت |
