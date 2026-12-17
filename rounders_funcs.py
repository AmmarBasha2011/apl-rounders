"""مولّد تلقائياً — مكتبة rounders لـ APL.

مكتبة rounders للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rounders، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ROUNDERS_FUNCS = {
    "راونديرس_جينيريكس_إلى_نوع_من": "rounders.generics.to_type_of",
    "راونديرس_جينيريكس_بريراوند": "rounders.generics.preround",
    "راونديرس_جينيريكس_ديكاد": "rounders.generics.decade",
    "راونديرس_جينيريكس_هل_زيرو": "rounders.generics.is_zero",
    "راونديرس_جينيريكس_هل_فينيت": "rounders.generics.is_finite",
    "راونديرس_راوند_إلى_راوند": "rounders.round_to.round",
    "راونديرس_راوند_إلى_راوند_إلى_بلاسيس": "rounders.round_to.round_to_places",
    "راونديرس_راوند_إلى_راوند_إلى_صحيح": "rounders.round_to.round_to_int",
    "راونديرس_راوند_إلى_راوند_إلى_فيجوريس": "rounders.round_to.round_to_figures",
    "راونديرس_فورمات_فورمات": "rounders.format.format",
    "راونديرس_فورمات_فورمات_سبيسيفيكاتيون": "rounders.format.FormatSpecification",
    "راونديرس_فورمات_فورمات_سبيسيفيكاتيون_فروم_نص": "rounders.format.FormatSpecification.from_string",
    "راونديرس_فورمات_فورمات_سبيسيفيكاتيون_فورمات": "rounders.format.FormatSpecification.format",
    "راونديرس_موديس_راوندينج_نمط": "rounders.modes.RoundingMode",
    "راونديرس_موديس_راوندينج_نمط_راوند": "rounders.modes.RoundingMode.round",
    "راونديرس_نمط_سبيسيفيك_راوند_إلى_اوي": "rounders.mode_specific.round_to_away",
    "راونديرس_نمط_سبيسيفيك_راوند_إلى_زائد": "rounders.mode_specific.round_to_plus",
    "راونديرس_نمط_سبيسيفيك_راوند_إلى_زيرو": "rounders.mode_specific.round_to_zero",
    "راونديرس_نمط_سبيسيفيك_راوند_إلى_زيرو_05_اوي": "rounders.mode_specific.round_to_zero_05_away",
    "راونديرس_نمط_سبيسيفيك_راوند_إلى_ناقص": "rounders.mode_specific.round_to_minus",
    "راونديرس_نمط_سبيسيفيك_راوند_إلى_ود": "rounders.mode_specific.round_to_odd",
    "راونديرس_نمط_سبيسيفيك_راوند_إلى_يفين": "rounders.mode_specific.round_to_even",
    "راونديرس_نمط_سبيسيفيك_راوند_تيس_إلى_اوي": "rounders.mode_specific.round_ties_to_away",
    "راونديرس_نمط_سبيسيفيك_راوند_تيس_إلى_زائد": "rounders.mode_specific.round_ties_to_plus",
    "راونديرس_نمط_سبيسيفيك_راوند_تيس_إلى_زيرو": "rounders.mode_specific.round_ties_to_zero",
    "راونديرس_نمط_سبيسيفيك_راوند_تيس_إلى_ناقص": "rounders.mode_specific.round_ties_to_minus",
    "راونديرس_نمط_سبيسيفيك_راوند_تيس_إلى_ود": "rounders.mode_specific.round_ties_to_odd",
    "راونديرس_نمط_سبيسيفيك_راوند_تيس_إلى_يفين": "rounders.mode_specific.round_ties_to_even",
    "راونديرس_ينتيرميديات_ينتيرميديات_فورم": "rounders.intermediate.IntermediateForm",
    "راونديرس_ينتيرميديات_ينتيرميديات_فورم_راوند": "rounders.intermediate.IntermediateForm.round",
    "راونديرس_ينتيرميديات_ينتيرميديات_فورم_فروم_سيجنيد_فراكتيون": "rounders.intermediate.IntermediateForm.from_signed_fraction",
    "راونديرس_ينتيرميديات_ينتيرميديات_فورم_نودج": "rounders.intermediate.IntermediateForm.nudge",
}

ROUNDERS_CONSTS = {
}

IMPORT_MODULES = ['rounders', 'rounders.format', 'rounders.generics', 'rounders.intermediate', 'rounders.mode_specific', 'rounders.modes', 'rounders.round_to']
IMPORT_CHECK = r"(?<![\w.])(?:rounders)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ROUNDERS_HELP = [
    "# rounders - مكتبة rounders للغة APL",
]

_ROUNDERS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rounders_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ROUNDERS_CONSTS:
        return ROUNDERS_CONSTS[word]
    if word in ROUNDERS_FUNCS:
        return ROUNDERS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ROUNDERS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ROUNDERS_TOKEN.sub(_rounders_replace, text)
