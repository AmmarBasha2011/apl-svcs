"""مولّد تلقائياً — مكتبة svcs لـ APL.

مكتبة svcs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية svcs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SVCS_FUNCS = {
    "سفكس_ستارليت_SVCS_ميدليوار": "svcs.starlette.SVCSMiddleware",
    "سفكس_ستارليت_اجيت": "svcs.starlette.aget",
    "سفكس_ستارليت_اجيت_مجرد": "svcs.starlette.aget_abstract",
    "سفكس_ستارليت_جلب_بينجس": "svcs.starlette.get_pings",
    "سفكس_ستارليت_جلب_ريجيستري": "svcs.starlette.get_registry",
    "سفكس_ستارليت_سفكس_فروم": "svcs.starlette.svcs_from",
    "سفكس_ستارليت_ليفيسبان": "svcs.starlette.lifespan",
    "سفكس_فاستابي_جلب_ريجيستري": "svcs.fastapi.get_registry",
    "سفكس_فاستابي_ريجيستري": "svcs.fastapi.registry",
    "سفكس_فاستابي_كونتينير": "svcs.fastapi.container",
    "سفكس_فاستابي_ليفيسبان": "svcs.fastapi.lifespan",
    "سفكس_فلاسك_أغلق_ريجيستري": "svcs.flask.close_registry",
    "سفكس_فلاسك_تيردون": "svcs.flask.teardown",
    "سفكس_فلاسك_جلب": "svcs.flask.get",
    "سفكس_فلاسك_جلب_بينجس": "svcs.flask.get_pings",
    "سفكس_فلاسك_جلب_ريجيستري": "svcs.flask.get_registry",
    "سفكس_فلاسك_جلب_مجرد": "svcs.flask.get_abstract",
    "سفكس_فلاسك_ريجيستير_فاكتوري": "svcs.flask.register_factory",
    "سفكس_فلاسك_ريجيستير_قيمة": "svcs.flask.register_value",
    "سفكس_فلاسك_سفكس_فروم": "svcs.flask.svcs_from",
    "سفكس_فلاسك_وفيروريت_فاكتوري": "svcs.flask.overwrite_factory",
    "سفكس_فلاسك_وفيروريت_قيمة": "svcs.flask.overwrite_value",
    "سفكس_فلاسك_ينيت_اب": "svcs.flask.init_app",
    "سفكس_يكسيبتيونس_سيرفيك_نوت_فاوند_خطأ": "svcs.exceptions.ServiceNotFoundError",
    "سفكس_يوهتب_اجيت": "svcs.aiohttp.aget",
    "سفكس_يوهتب_اجيت_مجرد": "svcs.aiohttp.aget_abstract",
    "سفكس_يوهتب_اكلوس_ريجيستري": "svcs.aiohttp.aclose_registry",
    "سفكس_يوهتب_جلب_بينجس": "svcs.aiohttp.get_pings",
    "سفكس_يوهتب_جلب_ريجيستري": "svcs.aiohttp.get_registry",
    "سفكس_يوهتب_ريجيستير_فاكتوري": "svcs.aiohttp.register_factory",
    "سفكس_يوهتب_ريجيستير_قيمة": "svcs.aiohttp.register_value",
    "سفكس_يوهتب_سفكس_فروم": "svcs.aiohttp.svcs_from",
    "سفكس_يوهتب_سفكس_ميدليوار": "svcs.aiohttp.svcs_middleware",
    "سفكس_يوهتب_ينيت_اب": "svcs.aiohttp.init_app",
}

SVCS_CONSTS = {
    "سفكس_ستارليت_TYPE_تشيكينج": "svcs.starlette.TYPE_CHECKING",
    "سفكس_فاستابي_TYPE_تشيكينج": "svcs.fastapi.TYPE_CHECKING",
}

IMPORT_MODULES = ['svcs', 'svcs.aiohttp', 'svcs.exceptions', 'svcs.fastapi', 'svcs.flask', 'svcs.starlette']
IMPORT_CHECK = r"(?<![\w.])(?:svcs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SVCS_HELP = [
    "# svcs - مكتبة svcs للغة APL",
]

_SVCS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _svcs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SVCS_CONSTS:
        return SVCS_CONSTS[word]
    if word in SVCS_FUNCS:
        return SVCS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SVCS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SVCS_TOKEN.sub(_svcs_replace, text)
