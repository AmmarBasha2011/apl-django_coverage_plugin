"""مولّد تلقائياً — مكتبة django_coverage_plugin لـ APL.

مكتبة django_coverage_plugin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_coverage_plugin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_COVERAGE_PLUGIN_FUNCS = {
    "دجانجو_كوفيراج_بلوجين_بلوجين_اقرأ_تيمبلات_ساورك": "django_coverage_plugin.plugin.read_template_source",
    "دجانجو_كوفيراج_بلوجين_بلوجين_بوسيتيون_فور_توكين": "django_coverage_plugin.plugin.position_for_token",
    "دجانجو_كوفيراج_بلوجين_بلوجين_بوسيتيون_فور_نود": "django_coverage_plugin.plugin.position_for_node",
    "دجانجو_كوفيراج_بلوجين_بلوجين_تشيك_ديبوج": "django_coverage_plugin.plugin.check_debug",
    "دجانجو_كوفيراج_بلوجين_بلوجين_جلب_سطر_رقم": "django_coverage_plugin.plugin.get_line_number",
    "دجانجو_كوفيراج_بلوجين_بلوجين_دجانجو_تيمبلات_بلوجين": "django_coverage_plugin.plugin.DjangoTemplatePlugin",
    "دجانجو_كوفيراج_بلوجين_بلوجين_دجانجو_تيمبلات_بلوجين_استثناء": "django_coverage_plugin.plugin.DjangoTemplatePluginException",
    "دجانجو_كوفيراج_بلوجين_بلوجين_دجانجو_تيمبلات_بلوجين_جد_يكسيكوتابل_فيليس": "django_coverage_plugin.plugin.DjangoTemplatePlugin.find_executable_files",
    "دجانجو_كوفيراج_بلوجين_بلوجين_دجانجو_تيمبلات_بلوجين_جلب_سطر_طبّق": "django_coverage_plugin.plugin.DjangoTemplatePlugin.get_line_map",
    "دجانجو_كوفيراج_بلوجين_بلوجين_دجانجو_تيمبلات_بلوجين_ديناميك_ساورك_فيلينام": "django_coverage_plugin.plugin.DjangoTemplatePlugin.dynamic_source_filename",
    "دجانجو_كوفيراج_بلوجين_بلوجين_دجانجو_تيمبلات_بلوجين_سطر_رقم_مدى": "django_coverage_plugin.plugin.DjangoTemplatePlugin.line_number_range",
    "دجانجو_كوفيراج_بلوجين_بلوجين_دجانجو_تيمبلات_بلوجين_سيس_معلومات": "django_coverage_plugin.plugin.DjangoTemplatePlugin.sys_info",
    "دجانجو_كوفيراج_بلوجين_بلوجين_دجانجو_تيمبلات_بلوجين_كونفيجور": "django_coverage_plugin.plugin.DjangoTemplatePlugin.configure",
    "دجانجو_كوفيراج_بلوجين_بلوجين_دجانجو_تيمبلات_بلوجين_ملف_تراسير": "django_coverage_plugin.plugin.DjangoTemplatePlugin.file_tracer",
    "دجانجو_كوفيراج_بلوجين_بلوجين_دجانجو_تيمبلات_بلوجين_ملف_ريبورتير": "django_coverage_plugin.plugin.DjangoTemplatePlugin.file_reporter",
    "دجانجو_كوفيراج_بلوجين_بلوجين_دجانجو_تيمبلات_بلوجين_يملك_ديناميك_ساورك_فيلينام": "django_coverage_plugin.plugin.DjangoTemplatePlugin.has_dynamic_source_filename",
    "دجانجو_كوفيراج_بلوجين_بلوجين_رونينج_مجموع": "django_coverage_plugin.plugin.running_sum",
    "دجانجو_كوفيراج_بلوجين_بلوجين_فرّغ_فرام": "django_coverage_plugin.plugin.dump_frame",
    "دجانجو_كوفيراج_بلوجين_بلوجين_فيلينام_فور_فرام": "django_coverage_plugin.plugin.filename_for_frame",
    "دجانجو_كوفيراج_بلوجين_بلوجين_ماك_سطر_طبّق": "django_coverage_plugin.plugin.make_line_map",
    "دجانجو_كوفيراج_بلوجين_بلوجين_ملف_ريبورتير": "django_coverage_plugin.plugin.FileReporter",
    "دجانجو_كوفيراج_بلوجين_بلوجين_ملف_ريبورتير_أسطر": "django_coverage_plugin.plugin.FileReporter.lines",
    "دجانجو_كوفيراج_بلوجين_بلوجين_ملف_ريبورتير_ساورك": "django_coverage_plugin.plugin.FileReporter.source",
    "دجانجو_كوفيراج_بلوجين_كوفيراج_ينيت": "django_coverage_plugin.coverage_init",
}

DJANGO_COVERAGE_PLUGIN_CONSTS = {
    "دجانجو_كوفيراج_بلوجين_بلوجين_SHOW_بارسينج": "django_coverage_plugin.plugin.SHOW_PARSING",
    "دجانجو_كوفيراج_بلوجين_بلوجين_SHOW_تراسينج": "django_coverage_plugin.plugin.SHOW_TRACING",
}

IMPORT_MODULES = ['django_coverage_plugin', 'django_coverage_plugin.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:django_coverage_plugin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_COVERAGE_PLUGIN_HELP = [
    "# django_coverage_plugin - مكتبة django_coverage_plugin للغة APL",
]

_DJANGO_COVERAGE_PLUGIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_coverage_plugin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_COVERAGE_PLUGIN_CONSTS:
        return DJANGO_COVERAGE_PLUGIN_CONSTS[word]
    if word in DJANGO_COVERAGE_PLUGIN_FUNCS:
        return DJANGO_COVERAGE_PLUGIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_COVERAGE_PLUGIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_COVERAGE_PLUGIN_TOKEN.sub(_django_coverage_plugin_replace, text)
