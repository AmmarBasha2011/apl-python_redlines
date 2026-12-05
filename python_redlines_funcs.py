"""مولّد تلقائياً — مكتبة python_redlines لـ APL.

مكتبة python_redlines للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية python_redlines، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_REDLINES_FUNCS = {
    "بيثون_ريدلينيس_ينجينيس_أساس_ينجين": "python_redlines.engines.BaseEngine",
    "بيثون_ريدلينيس_ينجينيس_أساس_ينجين_شغّل_ريدلين": "python_redlines.engines.BaseEngine.run_redline",
    "بيثون_ريدلينيس_ينجينيس_بيندينج_ريفيسيونس_وارنينج": "python_redlines.engines.PendingRevisionsWarning",
    "بيثون_ريدلينيس_ينجينيس_دوكسودوس_ينجين": "python_redlines.engines.DocxodusEngine",
    "بيثون_ريدلينيس_ينجينيس_كسمل_بوير_تولس_ينجين": "python_redlines.engines.XmlPowerToolsEngine",
    "بيثون_ريدلينيس_ينجينيس_ينجين_نوت_ينستاليد_خطأ": "python_redlines.engines.EngineNotInstalledError",
    "بيثون_ريدلينيس_ينجينيس_ينجين_يكسيكوتيون_خطأ": "python_redlines.engines.EngineExecutionError",
}

PYTHON_REDLINES_CONSTS = {
    "بيثون_ريدلينيس_ينجينيس_دوكسودوس_ينجين_EXTRA_NAME": "python_redlines.engines.DocxodusEngine.EXTRA_NAME",
    "بيثون_ريدلينيس_ينجينيس_دوكسودوس_ينجين_بيناري_BASE_NAME": "python_redlines.engines.DocxodusEngine.BINARY_BASE_NAME",
    "بيثون_ريدلينيس_ينجينيس_دوكسودوس_ينجين_بيناري_باكاج": "python_redlines.engines.DocxodusEngine.BINARY_PACKAGE",
    "بيثون_ريدلينيس_ينجينيس_كسمل_بوير_تولس_ينجين_EXTRA_NAME": "python_redlines.engines.XmlPowerToolsEngine.EXTRA_NAME",
    "بيثون_ريدلينيس_ينجينيس_كسمل_بوير_تولس_ينجين_بيناري_BASE_NAME": "python_redlines.engines.XmlPowerToolsEngine.BINARY_BASE_NAME",
    "بيثون_ريدلينيس_ينجينيس_كسمل_بوير_تولس_ينجين_بيناري_باكاج": "python_redlines.engines.XmlPowerToolsEngine.BINARY_PACKAGE",
}

IMPORT_MODULES = ['python_redlines', 'python_redlines.engines']
IMPORT_CHECK = r"(?<![\w.])(?:python_redlines)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_REDLINES_HELP = [
    "# python_redlines - مكتبة python_redlines للغة APL",
]

_PYTHON_REDLINES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_redlines_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_REDLINES_CONSTS:
        return PYTHON_REDLINES_CONSTS[word]
    if word in PYTHON_REDLINES_FUNCS:
        return PYTHON_REDLINES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_REDLINES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_REDLINES_TOKEN.sub(_python_redlines_replace, text)
