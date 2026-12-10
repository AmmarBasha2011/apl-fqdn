"""مولّد تلقائياً — مكتبة fqdn لـ APL.

مكتبة fqdn للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fqdn، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FQDN_FUNCS = {
    "فقدن_FQDN": "fqdn.FQDN",
    "فقدن_FQDN_ابسولوت": "fqdn.FQDN.absolute",
    "فقدن_FQDN_ريلاتيف": "fqdn.FQDN.relative",
    "فقدن_FQDN_هل_فاليد": "fqdn.FQDN.is_valid",
    "فقدن_FQDN_هل_فاليد_ابسولوت": "fqdn.FQDN.is_valid_absolute",
    "فقدن_FQDN_هل_فاليد_ريلاتيف": "fqdn.FQDN.is_valid_relative",
}

FQDN_CONSTS = {
    "فقدن_FQDN_ALLOW_ونديرسكوريس_ريجيكستر": "fqdn.FQDN.ALLOW_UNDERSCORES_REGEXSTR",
    "فقدن_FQDN_بريفيريد_NAME_سينتاكس_ريجيكستر": "fqdn.FQDN.PREFERRED_NAME_SYNTAX_REGEXSTR",
}

IMPORT_MODULES = ['fqdn']
IMPORT_CHECK = r"(?<![\w.])(?:fqdn)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FQDN_HELP = [
    "# fqdn - مكتبة fqdn للغة APL",
]

_FQDN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fqdn_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FQDN_CONSTS:
        return FQDN_CONSTS[word]
    if word in FQDN_FUNCS:
        return FQDN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FQDN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FQDN_TOKEN.sub(_fqdn_replace, text)
