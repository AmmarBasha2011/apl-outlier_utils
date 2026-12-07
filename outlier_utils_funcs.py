"""مولّد تلقائياً — مكتبة outlier_utils لـ APL.

مكتبة outliers للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية outliers، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OUTLIER_UTILS_FUNCS = {
    "اوتليرس_سميرنوف_جروبس_أدنى_تيست": "outliers.smirnov_grubbs.min_test",
    "اوتليرس_سميرنوف_جروبس_أدنى_تيست_اوتليرس": "outliers.smirnov_grubbs.min_test_outliers",
    "اوتليرس_سميرنوف_جروبس_أدنى_تيست_ينديسيس": "outliers.smirnov_grubbs.min_test_indices",
    "اوتليرس_سميرنوف_جروبس_أدنى_قيمة_جروبس_تيست": "outliers.smirnov_grubbs.MinValueGrubbsTest",
    "اوتليرس_سميرنوف_جروبس_أقصى_تيست": "outliers.smirnov_grubbs.max_test",
    "اوتليرس_سميرنوف_جروبس_أقصى_تيست_اوتليرس": "outliers.smirnov_grubbs.max_test_outliers",
    "اوتليرس_سميرنوف_جروبس_أقصى_تيست_ينديسيس": "outliers.smirnov_grubbs.max_test_indices",
    "اوتليرس_سميرنوف_جروبس_أقصى_قيمة_جروبس_تيست": "outliers.smirnov_grubbs.MaxValueGrubbsTest",
    "اوتليرس_سميرنوف_جروبس_اوتبوت_نوع": "outliers.smirnov_grubbs.OutputType",
    "اوتليرس_سميرنوف_جروبس_تو_سيديد_تيست": "outliers.smirnov_grubbs.two_sided_test",
    "اوتليرس_سميرنوف_جروبس_تو_سيديد_تيست_اوتليرس": "outliers.smirnov_grubbs.two_sided_test_outliers",
    "اوتليرس_سميرنوف_جروبس_تو_سيديد_تيست_ينديسيس": "outliers.smirnov_grubbs.two_sided_test_indices",
    "اوتليرس_سميرنوف_جروبس_تو_سيديد_جروبس_تيست": "outliers.smirnov_grubbs.TwoSidedGrubbsTest",
    "اوتليرس_سميرنوف_جروبس_تيست": "outliers.smirnov_grubbs.test",
    "اوتليرس_سميرنوف_جروبس_جروبس_تيست": "outliers.smirnov_grubbs.GrubbsTest",
    "اوتليرس_سميرنوف_جروبس_جروبس_تيست_شغّل": "outliers.smirnov_grubbs.GrubbsTest.run",
    "اوتليرس_سميرنوف_جروبس_واحد_سيديد_جروبس_تيست": "outliers.smirnov_grubbs.OneSidedGrubbsTest",
}

OUTLIER_UTILS_CONSTS = {
    "اوتليرس_سميرنوف_جروبس_افتراضي_ALPHA": "outliers.smirnov_grubbs.DEFAULT_ALPHA",
    "اوتليرس_سميرنوف_جروبس_اوتبوت_نوع_DATA": "outliers.smirnov_grubbs.OutputType.DATA",
    "اوتليرس_سميرنوف_جروبس_اوتبوت_نوع_اوتليرس": "outliers.smirnov_grubbs.OutputType.OUTLIERS",
    "اوتليرس_سميرنوف_جروبس_اوتبوت_نوع_ينديسيس": "outliers.smirnov_grubbs.OutputType.INDICES",
}

IMPORT_MODULES = ['outliers', 'outliers.smirnov_grubbs']
IMPORT_CHECK = r"(?<![\w.])(?:outliers)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OUTLIER_UTILS_HELP = [
    "# outlier_utils - مكتبة outliers للغة APL",
]

_OUTLIER_UTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _outlier_utils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OUTLIER_UTILS_CONSTS:
        return OUTLIER_UTILS_CONSTS[word]
    if word in OUTLIER_UTILS_FUNCS:
        return OUTLIER_UTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OUTLIER_UTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OUTLIER_UTILS_TOKEN.sub(_outlier_utils_replace, text)
