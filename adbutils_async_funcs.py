"""مولّد تلقائياً — مكتبة adbutils_async لـ APL.

مكتبة adbutils_async للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية adbutils_async، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADBUTILS_ASYNC_FUNCS = {
    "ادبوتيلس_اسينك_ادب_كلينت": "adbutils_async.AdbClient",
    "ادبوتيلس_اسينك_ادب_كلينت_تزامن": "adbutils_async.AdbClient.sync",
    "ادبوتيلس_اسينك_ادب_كلينت_تكرار_ديفيك": "adbutils_async.AdbClient.iter_device",
    "ادبوتيلس_اسينك_ادب_كلينت_ديفيك": "adbutils_async.AdbClient.device",
    "ادبوتيلس_اسينك_ادب_كلينت_ديفيك_قائمة": "adbutils_async.AdbClient.device_list",
    "ادبوتيلس_اسينك_ادب_كلينت_قائمة": "adbutils_async.AdbClient.list",
    "ادبوتيلس_اسينك_يرورس_ادب_خطأ": "adbutils_async.errors.AdbError",
    "ادبوتيلس_اسينك_يرورس_ادب_كونيكتيون_خطأ": "adbutils_async.errors.AdbConnectionError",
    "ادبوتيلس_اسينك_يرورس_ادب_مهلة": "adbutils_async.errors.AdbTimeout",
    "ادبوتيلس_اسينك_يرورس_ادب_ينستال_خطأ": "adbutils_async.errors.AdbInstallError",
}

ADBUTILS_ASYNC_CONSTS = {
}

IMPORT_MODULES = ['adbutils_async', 'adbutils_async.errors']
IMPORT_CHECK = r"(?<![\w.])(?:adbutils_async)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADBUTILS_ASYNC_HELP = [
    "# adbutils_async - مكتبة adbutils_async للغة APL",
]

_ADBUTILS_ASYNC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adbutils_async_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADBUTILS_ASYNC_CONSTS:
        return ADBUTILS_ASYNC_CONSTS[word]
    if word in ADBUTILS_ASYNC_FUNCS:
        return ADBUTILS_ASYNC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADBUTILS_ASYNC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADBUTILS_ASYNC_TOKEN.sub(_adbutils_async_replace, text)
