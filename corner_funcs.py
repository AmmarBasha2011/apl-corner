"""مولّد تلقائياً — مكتبة corner لـ APL.

مكتبة corner للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية corner، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CORNER_FUNCS = {
    "كورنير_كور_اكسيس_فروم_بارام_ينديسيس": "corner.core.axis_from_param_indices",
    "كورنير_كور_بارام_ينديسيس_فروم_اكسيس": "corner.core.param_indices_from_axis",
    "كورنير_كور_كوانتيل": "corner.core.quantile",
    "كورنير_كور_كورنير_يمبل": "corner.core.corner_impl",
    "كورنير_كور_هيست_2_د": "corner.core.hist2d",
    "كورنير_كور_وفيربلوت_أسطر": "corner.core.overplot_lines",
    "كورنير_كور_وفيربلوت_بوينتس": "corner.core.overplot_points",
}

CORNER_CONSTS = {
}

IMPORT_MODULES = ['corner', 'corner.core', 'corner.corner']
IMPORT_CHECK = r"(?<![\w.])(?:corner)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CORNER_HELP = [
    "# corner - مكتبة corner للغة APL",
]

_CORNER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _corner_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CORNER_CONSTS:
        return CORNER_CONSTS[word]
    if word in CORNER_FUNCS:
        return CORNER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CORNER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CORNER_TOKEN.sub(_corner_replace, text)
