"""مولّد تلقائياً — مكتبة jsonquerylang لـ APL.

مكتبة jsonquerylang للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsonquerylang، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSONQUERYLANG_FUNCS = {
    "جسونكويريلانج_أنواع_جسون_كويري_بارس_خيارات": "jsonquerylang.types.JsonQueryParseOptions",
    "جسونكويريلانج_أنواع_جسون_كويري_خيارات": "jsonquerylang.types.JsonQueryOptions",
    "جسونكويريلانج_أنواع_جسون_كويري_سترينجيفي_خيارات": "jsonquerylang.types.JsonQueryStringifyOptions",
    "جسونكويريلانج_أنواع_كوستوم_وبيراتور_بعد": "jsonquerylang.types.CustomOperatorAfter",
    "جسونكويريلانج_أنواع_كوستوم_وبيراتور_عند": "jsonquerylang.types.CustomOperatorAt",
    "جسونكويريلانج_أنواع_كوستوم_وبيراتور_قبل": "jsonquerylang.types.CustomOperatorBefore",
    "جسونكويريلانج_فونكتيونس_إلى_رقم": "jsonquerylang.functions.to_number",
    "جسونكويريلانج_فونكتيونس_إلى_نص": "jsonquerylang.functions.to_string",
    "جسونكويريلانج_فونكتيونس_تروثي": "jsonquerylang.functions.truthy",
    "جسونكويريلانج_فونكتيونس_جلب_فونكتيونس": "jsonquerylang.functions.get_functions",
    "جسونكويريلانج_فونكتيونس_ريس_اري_يكسبيكتيد": "jsonquerylang.functions.raise_array_expected",
    "جسونكويريلانج_فونكتيونس_ريس_رونتيم_خطأ": "jsonquerylang.functions.raise_runtime_error",
    "جسونكويريلانج_فونكتيونس_فاليدات_قائمة": "jsonquerylang.functions.validate_list",
    "جسونكويريلانج_فونكتيونس_قسّم_تشارس": "jsonquerylang.functions.split_chars",
    "جسونكويريلانج_فونكتيونس_يمبتي": "jsonquerylang.functions.empty",
    "جسونكويريلانج_وبيراتورس_مدّد_وبيراتور": "jsonquerylang.operators.extend_operator",
    "جسونكويريلانج_وبيراتورس_مدّد_وبيراتورس": "jsonquerylang.operators.extend_operators",
    "جسونكويريلانج_وتيلس_جد_فهرس": "jsonquerylang.utils.find_index",
    "جسونكويريلانج_وتيلس_ميرج": "jsonquerylang.utils.merge",
}

JSONQUERYLANG_CONSTS = {
}

IMPORT_MODULES = ['jsonquerylang', 'jsonquerylang.compile', 'jsonquerylang.functions', 'jsonquerylang.jsonquery', 'jsonquerylang.operators', 'jsonquerylang.parse', 'jsonquerylang.stringify', 'jsonquerylang.types', 'jsonquerylang.utils']
IMPORT_CHECK = r"(?<![\w.])(?:jsonquerylang)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSONQUERYLANG_HELP = [
    "# jsonquerylang - مكتبة jsonquerylang للغة APL",
]

_JSONQUERYLANG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsonquerylang_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSONQUERYLANG_CONSTS:
        return JSONQUERYLANG_CONSTS[word]
    if word in JSONQUERYLANG_FUNCS:
        return JSONQUERYLANG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSONQUERYLANG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSONQUERYLANG_TOKEN.sub(_jsonquerylang_replace, text)
