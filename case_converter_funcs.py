"""مولّد تلقائياً — مكتبة case_converter لـ APL.

مكتبة caseconverter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية caseconverter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CASE_CONVERTER_FUNCS = {
    "كاسيكونفيرتير_باسكال_باسكال": "caseconverter.pascal.Pascal",
    "كاسيكونفيرتير_باسكال_باسكال_بريبار_نص": "caseconverter.pascal.Pascal.prepare_string",
    "كاسيكونفيرتير_باسكال_باسكال_ديفين_باونداريس": "caseconverter.pascal.Pascal.define_boundaries",
    "كاسيكونفيرتير_باسكال_باسكال_موتات": "caseconverter.pascal.Pascal.mutate",
    "كاسيكونفيرتير_باسكال_باسكال_ينيت": "caseconverter.pascal.Pascal.init",
    "كاسيكونفيرتير_باسكال_باسكالكاس": "caseconverter.pascal.pascalcase",
    "كاسيكونفيرتير_باسكال_تيست_تيست_باسكال_ويث_افتراضي_ارجس": "caseconverter.pascal_test.test_pascal_with_default_args",
    "كاسيكونفيرتير_باونداريس_باونداري_هاندلير": "caseconverter.boundaries.BoundaryHandler",
    "كاسيكونفيرتير_باونداريس_باونداري_هاندلير_هاندل": "caseconverter.boundaries.BoundaryHandler.handle",
    "كاسيكونفيرتير_باونداريس_باونداري_هاندلير_هل_باونداري": "caseconverter.boundaries.BoundaryHandler.is_boundary",
    "كاسيكونفيرتير_باونداريس_عند_ديليميتير_لويركاس_التالي": "caseconverter.boundaries.OnDelimeterLowercaseNext",
    "كاسيكونفيرتير_باونداريس_عند_ديليميتير_لويركاس_التالي_هاندل": "caseconverter.boundaries.OnDelimeterLowercaseNext.handle",
    "كاسيكونفيرتير_باونداريس_عند_ديليميتير_لويركاس_التالي_هل_باونداري": "caseconverter.boundaries.OnDelimeterLowercaseNext.is_boundary",
    "كاسيكونفيرتير_باونداريس_عند_ديليميتير_وبيركاس_التالي": "caseconverter.boundaries.OnDelimeterUppercaseNext",
    "كاسيكونفيرتير_باونداريس_عند_ديليميتير_وبيركاس_التالي_هاندل": "caseconverter.boundaries.OnDelimeterUppercaseNext.handle",
    "كاسيكونفيرتير_باونداريس_عند_ديليميتير_وبيركاس_التالي_هل_باونداري": "caseconverter.boundaries.OnDelimeterUppercaseNext.is_boundary",
    "كاسيكونفيرتير_باونداريس_عند_وبير_بريسيديد_حسب_لوير_ألحق_لوير": "caseconverter.boundaries.OnUpperPrecededByLowerAppendLower",
    "كاسيكونفيرتير_باونداريس_عند_وبير_بريسيديد_حسب_لوير_ألحق_لوير_هاندل": "caseconverter.boundaries.OnUpperPrecededByLowerAppendLower.handle",
    "كاسيكونفيرتير_باونداريس_عند_وبير_بريسيديد_حسب_لوير_ألحق_لوير_هل_باونداري": "caseconverter.boundaries.OnUpperPrecededByLowerAppendLower.is_boundary",
    "كاسيكونفيرتير_باونداريس_عند_وبير_بريسيديد_حسب_لوير_ألحق_وبير": "caseconverter.boundaries.OnUpperPrecededByLowerAppendUpper",
    "كاسيكونفيرتير_باونداريس_عند_وبير_بريسيديد_حسب_لوير_ألحق_وبير_هاندل": "caseconverter.boundaries.OnUpperPrecededByLowerAppendUpper.handle",
    "كاسيكونفيرتير_باونداريس_عند_وبير_بريسيديد_حسب_لوير_ألحق_وبير_هل_باونداري": "caseconverter.boundaries.OnUpperPrecededByLowerAppendUpper.is_boundary",
    "كاسيكونفيرتير_باونداريس_عند_وبير_بريسيديد_حسب_وبير_ألحق_اربط": "caseconverter.boundaries.OnUpperPrecededByUpperAppendJoin",
    "كاسيكونفيرتير_باونداريس_عند_وبير_بريسيديد_حسب_وبير_ألحق_اربط_هاندل": "caseconverter.boundaries.OnUpperPrecededByUpperAppendJoin.handle",
    "كاسيكونفيرتير_باونداريس_عند_وبير_بريسيديد_حسب_وبير_ألحق_اربط_هل_باونداري": "caseconverter.boundaries.OnUpperPrecededByUpperAppendJoin.is_boundary",
    "كاسيكونفيرتير_باونداريس_عند_وبير_بريسيديد_حسب_وبير_ألحق_كورينت": "caseconverter.boundaries.OnUpperPrecededByUpperAppendCurrent",
    "كاسيكونفيرتير_باونداريس_عند_وبير_بريسيديد_حسب_وبير_ألحق_كورينت_هاندل": "caseconverter.boundaries.OnUpperPrecededByUpperAppendCurrent.handle",
    "كاسيكونفيرتير_باونداريس_عند_وبير_بريسيديد_حسب_وبير_ألحق_كورينت_هل_باونداري": "caseconverter.boundaries.OnUpperPrecededByUpperAppendCurrent.is_boundary",
    "كاسيكونفيرتير_تيتل_تيتل": "caseconverter.title.Title",
    "كاسيكونفيرتير_تيتل_تيتل_بريبار_نص": "caseconverter.title.Title.prepare_string",
    "كاسيكونفيرتير_تيتل_تيتل_ديفين_باونداريس": "caseconverter.title.Title.define_boundaries",
    "كاسيكونفيرتير_تيتل_تيتل_موتات": "caseconverter.title.Title.mutate",
    "كاسيكونفيرتير_تيتل_تيتل_ينيت": "caseconverter.title.Title.init",
    "كاسيكونفيرتير_تيتل_تيتليكاس": "caseconverter.title.titlecase",
    "كاسيكونفيرتير_تيتل_تيست_تيست_تيتل_ويث_افتراضي_ارجس": "caseconverter.title_test.test_title_with_default_args",
    "كاسيكونفيرتير_تيتل_عند_ديليميتير_بريسيرف_اند_وبير_التالي": "caseconverter.title.OnDelimeterPreserveAndUpperNext",
    "كاسيكونفيرتير_تيتل_عند_ديليميتير_بريسيرف_اند_وبير_التالي_هاندل": "caseconverter.title.OnDelimeterPreserveAndUpperNext.handle",
    "كاسيكونفيرتير_تيتل_عند_وبير_بريسيديد_حسب_لوير_أضف_سباك": "caseconverter.title.OnUpperPrecededByLowerAddSpace",
    "كاسيكونفيرتير_تيتل_عند_وبير_بريسيديد_حسب_لوير_أضف_سباك_هاندل": "caseconverter.title.OnUpperPrecededByLowerAddSpace.handle",
    "كاسيكونفيرتير_تيتل_عند_وبير_بريسيديد_حسب_لوير_أضف_سباك_هل_باونداري": "caseconverter.title.OnUpperPrecededByLowerAddSpace.is_boundary",
    "كاسيكونفيرتير_سناك_تيست_تيست_سناك_ويث_افتراضي_ارجس": "caseconverter.snake_test.test_snake_with_default_args",
    "كاسيكونفيرتير_سناك_سناك": "caseconverter.snake.Snake",
    "كاسيكونفيرتير_سناك_سناك_بريبار_نص": "caseconverter.snake.Snake.prepare_string",
    "كاسيكونفيرتير_سناك_سناك_ديفين_باونداريس": "caseconverter.snake.Snake.define_boundaries",
    "كاسيكونفيرتير_سناك_سناك_موتات": "caseconverter.snake.Snake.mutate",
    "كاسيكونفيرتير_سناك_سناكيكاس": "caseconverter.snake.snakecase",
    "كاسيكونفيرتير_فلات_تيست_تيست_فلات_ويث_افتراضي_ارجس": "caseconverter.flat_test.test_flat_with_default_args",
    "كاسيكونفيرتير_فلات_فلات": "caseconverter.flat.Flat",
    "كاسيكونفيرتير_فلات_فلات_بريبار_نص": "caseconverter.flat.Flat.prepare_string",
    "كاسيكونفيرتير_فلات_فلات_ديفين_باونداريس": "caseconverter.flat.Flat.define_boundaries",
    "كاسيكونفيرتير_فلات_فلات_موتات": "caseconverter.flat.Flat.mutate",
    "كاسيكونفيرتير_فلات_فلاتكاس": "caseconverter.flat.flatcase",
    "كاسيكونفيرتير_كاسيكونفيرتير_تيست_تيست_نو_ستريب_بونكتواتيون": "caseconverter.caseconverter_test.test_no_strip_punctuation",
    "كاسيكونفيرتير_كاسيكونفيرتير_تيست_تيست_ويث_أرقام": "caseconverter.caseconverter_test.test_with_numbers",
    "كاسيكونفيرتير_كاسيكونفيرتير_ستريبابل_بونكتواتيون": "caseconverter.caseconverter.stripable_punctuation",
    "كاسيكونفيرتير_كاسيكونفيرتير_كاس_كونفيرتير": "caseconverter.caseconverter.CaseConverter",
    "كاسيكونفيرتير_كاسيكونفيرتير_كاس_كونفيرتير_أضف_باونداري_هاندلير": "caseconverter.caseconverter.CaseConverter.add_boundary_handler",
    "كاسيكونفيرتير_كاسيكونفيرتير_كاس_كونفيرتير_بريبار_نص": "caseconverter.caseconverter.CaseConverter.prepare_string",
    "كاسيكونفيرتير_كاسيكونفيرتير_كاس_كونفيرتير_ديفين_باونداريس": "caseconverter.caseconverter.CaseConverter.define_boundaries",
    "كاسيكونفيرتير_كاسيكونفيرتير_كاس_كونفيرتير_ديليميتيرس": "caseconverter.caseconverter.CaseConverter.delimiters",
    "كاسيكونفيرتير_كاسيكونفيرتير_كاس_كونفيرتير_راو": "caseconverter.caseconverter.CaseConverter.raw",
    "كاسيكونفيرتير_كاسيكونفيرتير_كاس_كونفيرتير_كونفيرت": "caseconverter.caseconverter.CaseConverter.convert",
    "كاسيكونفيرتير_كاسيكونفيرتير_كاس_كونفيرتير_موتات": "caseconverter.caseconverter.CaseConverter.mutate",
    "كاسيكونفيرتير_كاسيكونفيرتير_كاس_كونفيرتير_ينيت": "caseconverter.caseconverter.CaseConverter.init",
    "كاسيكونفيرتير_كاسيكونفيرتير_نص_بوفير": "caseconverter.caseconverter.StringBuffer",
    "كاسيكونفيرتير_كاسيكونفيرتير_نص_بوفير_اكتب": "caseconverter.caseconverter.StringBuffer.write",
    "كاسيكونفيرتير_كاميل_تيست_تيست_كاميل_ويث_افتراضي_ارجس": "caseconverter.camel_test.test_camel_with_default_args",
    "كاسيكونفيرتير_كاميل_كاميل": "caseconverter.camel.Camel",
    "كاسيكونفيرتير_كاميل_كاميل_بريبار_نص": "caseconverter.camel.Camel.prepare_string",
    "كاسيكونفيرتير_كاميل_كاميل_ديفين_باونداريس": "caseconverter.camel.Camel.define_boundaries",
    "كاسيكونفيرتير_كاميل_كاميل_موتات": "caseconverter.camel.Camel.mutate",
    "كاسيكونفيرتير_كاميل_كاميلكاس": "caseconverter.camel.camelcase",
    "كاسيكونفيرتير_كوبول_تيست_تيست_كوبول_ويث_افتراضي_ارجس": "caseconverter.cobol_test.test_cobol_with_default_args",
    "كاسيكونفيرتير_كوبول_كوبول": "caseconverter.cobol.Cobol",
    "كاسيكونفيرتير_كوبول_كوبول_ديفين_باونداريس": "caseconverter.cobol.Cobol.define_boundaries",
    "كاسيكونفيرتير_كوبول_كوبول_كونفيرت": "caseconverter.cobol.Cobol.convert",
    "كاسيكونفيرتير_كوبول_كوبول_موتات": "caseconverter.cobol.Cobol.mutate",
    "كاسيكونفيرتير_كوبول_كوبولكاس": "caseconverter.cobol.cobolcase",
    "كاسيكونفيرتير_كيباب_تيست_تيست_كيباب_ويث_افتراضي_ارجس": "caseconverter.kebab_test.test_kebab_with_default_args",
    "كاسيكونفيرتير_كيباب_كيباب": "caseconverter.kebab.Kebab",
    "كاسيكونفيرتير_كيباب_كيباب_بريبار_نص": "caseconverter.kebab.Kebab.prepare_string",
    "كاسيكونفيرتير_كيباب_كيباب_ديفين_باونداريس": "caseconverter.kebab.Kebab.define_boundaries",
    "كاسيكونفيرتير_كيباب_كيباب_موتات": "caseconverter.kebab.Kebab.mutate",
    "كاسيكونفيرتير_كيباب_كيبابكاس": "caseconverter.kebab.kebabcase",
    "كاسيكونفيرتير_ماكرو_تيست_تيست_ماكرو_ويث_افتراضي_ارجس": "caseconverter.macro_test.test_macro_with_default_args",
    "كاسيكونفيرتير_ماكرو_تيست_تيست_ماكرو_ويث_ديليمس_فقط": "caseconverter.macro_test.test_macro_with_delims_only",
    "كاسيكونفيرتير_ماكرو_ماكرو": "caseconverter.macro.Macro",
    "كاسيكونفيرتير_ماكرو_ماكرو_ديفين_باونداريس": "caseconverter.macro.Macro.define_boundaries",
    "كاسيكونفيرتير_ماكرو_ماكرو_كونفيرت": "caseconverter.macro.Macro.convert",
    "كاسيكونفيرتير_ماكرو_ماكرو_موتات": "caseconverter.macro.Macro.mutate",
    "كاسيكونفيرتير_ماكرو_ماكروكاس": "caseconverter.macro.macrocase",
}

CASE_CONVERTER_CONSTS = {
    "كاسيكونفيرتير_باسكال_تيست_ديليميتيرس": "caseconverter.pascal_test.DELIMITERS",
    "كاسيكونفيرتير_ديليميتيرس": "caseconverter.DELIMITERS",
    "كاسيكونفيرتير_سناك_تيست_ديليميتيرس": "caseconverter.snake_test.DELIMITERS",
    "كاسيكونفيرتير_سناك_سناك_JOIN_CHAR": "caseconverter.snake.Snake.JOIN_CHAR",
    "كاسيكونفيرتير_فلات_تيست_ديليميتيرس": "caseconverter.flat_test.DELIMITERS",
    "كاسيكونفيرتير_كاسيكونفيرتير_تيست_ديليميتيرس": "caseconverter.caseconverter_test.DELIMITERS",
    "كاسيكونفيرتير_كاسيكونفيرتير_ديليميتيرس": "caseconverter.caseconverter.DELIMITERS",
    "كاسيكونفيرتير_كاميل_تيست_ديليميتيرس": "caseconverter.camel_test.DELIMITERS",
    "كاسيكونفيرتير_كوبول_تيست_ديليميتيرس": "caseconverter.cobol_test.DELIMITERS",
    "كاسيكونفيرتير_كوبول_كوبول_JOIN_CHAR": "caseconverter.cobol.Cobol.JOIN_CHAR",
    "كاسيكونفيرتير_كيباب_تيست_ديليميتيرس": "caseconverter.kebab_test.DELIMITERS",
    "كاسيكونفيرتير_كيباب_كيباب_JOIN_CHAR": "caseconverter.kebab.Kebab.JOIN_CHAR",
    "كاسيكونفيرتير_ماكرو_تيست_ديليميتيرس": "caseconverter.macro_test.DELIMITERS",
    "كاسيكونفيرتير_ماكرو_ماكرو_JOIN_CHAR": "caseconverter.macro.Macro.JOIN_CHAR",
}

IMPORT_MODULES = ['caseconverter', 'caseconverter.boundaries', 'caseconverter.camel', 'caseconverter.camel_test', 'caseconverter.caseconverter', 'caseconverter.caseconverter_test', 'caseconverter.cobol', 'caseconverter.cobol_test', 'caseconverter.flat', 'caseconverter.flat_test', 'caseconverter.kebab', 'caseconverter.kebab_test', 'caseconverter.macro', 'caseconverter.macro_test', 'caseconverter.pascal', 'caseconverter.pascal_test', 'caseconverter.snake', 'caseconverter.snake_test', 'caseconverter.title', 'caseconverter.title_test']
IMPORT_CHECK = r"(?<![\w.])(?:caseconverter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CASE_CONVERTER_HELP = [
    "# case_converter - مكتبة caseconverter للغة APL",
]

_CASE_CONVERTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _case_converter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CASE_CONVERTER_CONSTS:
        return CASE_CONVERTER_CONSTS[word]
    if word in CASE_CONVERTER_FUNCS:
        return CASE_CONVERTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CASE_CONVERTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CASE_CONVERTER_TOKEN.sub(_case_converter_replace, text)
