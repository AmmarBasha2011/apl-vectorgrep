"""مولّد تلقائياً — مكتبة vectorgrep لـ APL.

مكتبة vectorgrep للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vectorgrep، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VECTORGREP_FUNCS = {
    "فيكتورجريب_سكانير_بارس_ارجس": "vectorgrep.scanner.parse_args",
    "فيكتورجريب_سكانير_عند_طابق": "vectorgrep.scanner.on_match",
    "فيكتورجريب_سكانير_مين": "vectorgrep.scanner.main",
    "فيكتورجريب_مولتيسكانير_إلى_باسيك_ريجولار_يكسبريسيونس": "vectorgrep.multiscanner.to_basic_regular_expressions",
    "فيكتورجريب_مولتيسكانير_إلى_جنو_ريجولار_يكسبريسيونس": "vectorgrep.multiscanner.to_gnu_regular_expressions",
    "فيكتورجريب_مولتيسكانير_اقرأ_ستدين": "vectorgrep.multiscanner.read_stdin",
    "فيكتورجريب_مولتيسكانير_باراليل_جريب": "vectorgrep.multiscanner.parallel_grep",
    "فيكتورجريب_مولتيسكانير_بارس_ارجس": "vectorgrep.multiscanner.parse_args",
    "فيكتورجريب_مولتيسكانير_برينت_ريسولتس": "vectorgrep.multiscanner.print_results",
    "فيكتورجريب_مولتيسكانير_جلب_ارجبارس_باتيرنس": "vectorgrep.multiscanner.get_argparse_patterns",
    "فيكتورجريب_مولتيسكانير_جلب_ارجبارس_فيليس": "vectorgrep.multiscanner.get_argparse_files",
    "فيكتورجريب_مولتيسكانير_مين": "vectorgrep.multiscanner.main",
    "فيكتورجريب_وتيلس_بريبار_باتيرنس": "vectorgrep.utils.prepare_patterns",
    "فيكتورجريب_وتيلس_تشيك_كومباتيبيليتي": "vectorgrep.utils.check_compatibility",
    "فيكتورجريب_وتيلس_جريب": "vectorgrep.utils.grep",
    "فيكتورجريب_وتيلس_سكان": "vectorgrep.utils.scan",
    "فيكتورجريب_وتيلس_كونفيجور_ليبراريس": "vectorgrep.utils.configure_libraries",
    "فيكتورجريب_وتيلس_نتيجة": "vectorgrep.utils.Result",
}

VECTORGREP_CONSTS = {
    "فيكتورجريب_HS_FLAG_دوتال": "vectorgrep.HS_FLAG_DOTALL",
    "فيكتورجريب_HS_FLAG_سينجليماتش": "vectorgrep.HS_FLAG_SINGLEMATCH",
    "فيكتورجريب_HS_FLAG_كاسيليس": "vectorgrep.HS_FLAG_CASELESS",
    "فيكتورجريب_HS_FLAG_مولتيلين": "vectorgrep.HS_FLAG_MULTILINE",
    "فيكتورجريب_RC_ينفاليد_FILE": "vectorgrep.RC_INVALID_FILE",
    "فيكتورجريب_وتيلس_HS_FLAG_دوتال": "vectorgrep.utils.HS_FLAG_DOTALL",
    "فيكتورجريب_وتيلس_HS_FLAG_سينجليماتش": "vectorgrep.utils.HS_FLAG_SINGLEMATCH",
    "فيكتورجريب_وتيلس_HS_FLAG_كاسيليس": "vectorgrep.utils.HS_FLAG_CASELESS",
    "فيكتورجريب_وتيلس_HS_FLAG_مولتيلين": "vectorgrep.utils.HS_FLAG_MULTILINE",
    "فيكتورجريب_وتيلس_RC_ينفاليد_FILE": "vectorgrep.utils.RC_INVALID_FILE",
}

IMPORT_MODULES = ['vectorgrep', 'vectorgrep.multiscanner', 'vectorgrep.scanner', 'vectorgrep.utils']
IMPORT_CHECK = r"(?<![\w.])(?:vectorgrep)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VECTORGREP_HELP = [
    "# vectorgrep - مكتبة vectorgrep للغة APL",
]

_VECTORGREP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vectorgrep_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VECTORGREP_CONSTS:
        return VECTORGREP_CONSTS[word]
    if word in VECTORGREP_FUNCS:
        return VECTORGREP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VECTORGREP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VECTORGREP_TOKEN.sub(_vectorgrep_replace, text)
