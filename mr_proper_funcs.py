"""مولّد تلقائياً — مكتبة mr_proper لـ APL.

مكتبة mr_proper للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mr_proper، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MR_PROPER_FUNCS = {
    "مر_بروبير_بوبليك_ابي_هل_فونكتيون_بور": "mr_proper.public_api.is_function_pure",
    "مر_بروبير_بور_فاليداتورس_نوت_موتاتيس_ارجس": "mr_proper.pure_validators.not_mutates_args",
    "مر_بروبير_بور_فاليداتورس_نوت_وسيس_سيلف_ور_كلاس_فارس": "mr_proper.pure_validators.not_uses_self_or_class_vars",
    "مر_بروبير_بور_فاليداتورس_نوت_يملك_فوربيدين_ارجومينتس_أنواع": "mr_proper.pure_validators.not_has_forbidden_arguments_types",
    "مر_بروبير_بور_فاليداتورس_نوت_يملك_لوكال_يمبورتس": "mr_proper.pure_validators.not_has_local_imports",
    "مر_بروبير_بور_فاليداتورس_وسيس_فقط_ارجس_اند_لوكال_فارس": "mr_proper.pure_validators.uses_only_args_and_local_vars",
    "مر_بروبير_بور_فاليداتورس_يملك_ريتورنس": "mr_proper.pure_validators.has_returns",
    "مر_بروبير_بور_فاليداتورس_يملك_نو_بلاكليستيد_كالس": "mr_proper.pure_validators.has_no_blacklisted_calls",
    "مر_بروبير_مين_تشيك_ملف": "mr_proper.main.check_file",
    "مر_بروبير_وتيلس_است_بور_جلب_اسم_يمبورت_مسار": "mr_proper.utils.ast_pure.get_name_import_path",
    "مر_بروبير_وتيلس_است_بور_جلب_فونكديف_حسب": "mr_proper.utils.ast_pure.get_funcdef_by",
    "مر_بروبير_وتيلس_است_بور_جلب_ملف_مسار_حسب": "mr_proper.utils.ast_pure.get_file_path_by",
    "مر_بروبير_وتيلس_است_بور_جلب_نوت_بور_ينتيرنال_كالس": "mr_proper.utils.ast_pure.get_not_pure_internal_calls",
    "مر_بروبير_وتيلس_است_بور_يكستراكت_يمبورت_معلومات_فروم_يمبورت_نود": "mr_proper.utils.ast_pure.extract_import_info_from_import_node",
    "مر_بروبير_وتيلس_است_بور_ينتيتي_يمبورت_معلومات": "mr_proper.utils.ast_pure.EntityImportInfo",
    "مر_بروبير_وتيلس_است_جلب_است_تري": "mr_proper.utils.ast.get_ast_tree",
    "مر_بروبير_وتيلس_است_جلب_فول_يمبورت_باثيس": "mr_proper.utils.ast.get_full_import_pathes",
    "مر_بروبير_وتيلس_است_جلب_كل_جلوبال_يمبورت_نوديس": "mr_proper.utils.ast.get_all_global_import_nodes",
    "مر_بروبير_وتيلس_است_جلب_كل_فونكديفس_فروم": "mr_proper.utils.ast.get_all_funcdefs_from",
    "مر_بروبير_وتيلس_است_جلب_لوكال_فار_ناميس_فروم_فونكديف": "mr_proper.utils.ast.get_local_var_names_from_funcdef",
    "مر_بروبير_وتيلس_است_جلب_لوكال_فار_ناميس_فروم_لوب": "mr_proper.utils.ast.get_local_var_names_from_loop",
    "مر_بروبير_وتيلس_است_جلب_نوديس_فروم_فونكديف_بودي": "mr_proper.utils.ast.get_nodes_from_funcdef_body",
    "مر_بروبير_وتيلس_است_ضبط_بارينتس": "mr_proper.utils.ast.set_parents",
    "مر_بروبير_وتيلس_است_هل_يمبورتيد_فروم_ستدليب": "mr_proper.utils.ast.is_imported_from_stdlib",
    "مر_بروبير_وتيلس_بيثون_نامينج_هل_بيثون_كلاس_اسم": "mr_proper.utils.python_naming.is_python_class_name",
}

MR_PROPER_CONSTS = {
    "مر_بروبير_إعداد_تارجيت_بيثون_فيرسيون": "mr_proper.config.TARGET_PYTHON_VERSION",
    "مر_بروبير_وتيلس_است_تارجيت_بيثون_فيرسيون": "mr_proper.utils.ast.TARGET_PYTHON_VERSION",
}

IMPORT_MODULES = ['mr_proper', 'mr_proper.config', 'mr_proper.main', 'mr_proper.public_api', 'mr_proper.pure_validators', 'mr_proper.utils.ast', 'mr_proper.utils.ast_pure', 'mr_proper.utils.python_naming']
IMPORT_CHECK = r"(?<![\w.])(?:mr_proper)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MR_PROPER_HELP = [
    "# mr_proper - مكتبة mr_proper للغة APL",
]

_MR_PROPER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mr_proper_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MR_PROPER_CONSTS:
        return MR_PROPER_CONSTS[word]
    if word in MR_PROPER_FUNCS:
        return MR_PROPER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MR_PROPER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MR_PROPER_TOKEN.sub(_mr_proper_replace, text)
