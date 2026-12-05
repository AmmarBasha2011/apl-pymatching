"""مولّد تلقائياً — مكتبة pymatching لـ APL.

مكتبة pymatching للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pymatching، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYMATCHING_FUNCS = {
    "بيماتشينج_ماتشينج_ماتشينج": "pymatching.matching.Matching",
    "بيماتشينج_ماتشينج_ماتشينج_أضف_باونداري_يدج": "pymatching.matching.Matching.add_boundary_edge",
    "بيماتشينج_ماتشينج_ماتشينج_أضف_نويس": "pymatching.matching.Matching.add_noise",
    "بيماتشينج_ماتشينج_ماتشينج_أضف_يدج": "pymatching.matching.Matching.add_edge",
    "بيماتشينج_ماتشينج_ماتشينج_إلى_روستوركس": "pymatching.matching.Matching.to_rustworkx",
    "بيماتشينج_ماتشينج_ماتشينج_إلى_ريتوركس": "pymatching.matching.Matching.to_retworkx",
    "بيماتشينج_ماتشينج_ماتشينج_إلى_نيتوركس": "pymatching.matching.Matching.to_networkx",
    "بيماتشينج_ماتشينج_ماتشينج_جلب_باونداري_يدج_بيانات": "pymatching.matching.Matching.get_boundary_edge_data",
    "بيماتشينج_ماتشينج_ماتشينج_جلب_يدج_بيانات": "pymatching.matching.Matching.get_edge_data",
    "بيماتشينج_ماتشينج_ماتشينج_حمّل_فروم_تشيك_ماتريكس": "pymatching.matching.Matching.load_from_check_matrix",
    "بيماتشينج_ماتشينج_ماتشينج_حمّل_فروم_روستوركس": "pymatching.matching.Matching.load_from_rustworkx",
    "بيماتشينج_ماتشينج_ماتشينج_حمّل_فروم_ريتوركس": "pymatching.matching.Matching.load_from_retworkx",
    "بيماتشينج_ماتشينج_ماتشينج_حمّل_فروم_نيتوركس": "pymatching.matching.Matching.load_from_networkx",
    "بيماتشينج_ماتشينج_ماتشينج_دراو": "pymatching.matching.Matching.draw",
    "بيماتشينج_ماتشينج_ماتشينج_ديكود": "pymatching.matching.Matching.decode",
    "بيماتشينج_ماتشينج_ماتشينج_ديكود_إلى_ماتشيد_ديتس_اري": "pymatching.matching.Matching.decode_to_matched_dets_array",
    "بيماتشينج_ماتشينج_ماتشينج_ديكود_إلى_ماتشيد_ديتس_قاموس": "pymatching.matching.Matching.decode_to_matched_dets_dict",
    "بيماتشينج_ماتشينج_ماتشينج_ديكود_إلى_يدجيس_اري": "pymatching.matching.Matching.decode_to_edges_array",
    "بيماتشينج_ماتشينج_ماتشينج_ديكود_باتش": "pymatching.matching.Matching.decode_batch",
    "بيماتشينج_ماتشينج_ماتشينج_ضبط_باونداري_نوديس": "pymatching.matching.Matching.set_boundary_nodes",
    "بيماتشينج_ماتشينج_ماتشينج_فروم_تشيك_ماتريكس": "pymatching.matching.Matching.from_check_matrix",
    "بيماتشينج_ماتشينج_ماتشينج_فروم_ديتيكتور_خطأ_موديل": "pymatching.matching.Matching.from_detector_error_model",
    "بيماتشينج_ماتشينج_ماتشينج_فروم_ديتيكتور_خطأ_موديل_ملف": "pymatching.matching.Matching.from_detector_error_model_file",
    "بيماتشينج_ماتشينج_ماتشينج_فروم_ستيم_سيركويت": "pymatching.matching.Matching.from_stim_circuit",
    "بيماتشينج_ماتشينج_ماتشينج_فروم_ستيم_سيركويت_ملف": "pymatching.matching.Matching.from_stim_circuit_file",
    "بيماتشينج_ماتشينج_ماتشينج_فروم_نيتوركس": "pymatching.matching.Matching.from_networkx",
    "بيماتشينج_ماتشينج_ماتشينج_يدجيس": "pymatching.matching.Matching.edges",
    "بيماتشينج_ماتشينج_ماتشينج_يملك_باونداري_يدج": "pymatching.matching.Matching.has_boundary_edge",
    "بيماتشينج_ماتشينج_ماتشينج_يملك_يدج": "pymatching.matching.Matching.has_edge",
    "بيماتشينج_ماتشينج_ماتشينج_ينسور_نوم_فاولت_يدس": "pymatching.matching.Matching.ensure_num_fault_ids",
}

PYMATCHING_CONSTS = {
    "بيماتشينج_ماتشينج_TYPE_تشيكينج": "pymatching.matching.TYPE_CHECKING",
}

IMPORT_MODULES = ['pymatching', 'pymatching.matching']
IMPORT_CHECK = r"(?<![\w.])(?:pymatching)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYMATCHING_HELP = [
    "# pymatching - مكتبة pymatching للغة APL",
]

_PYMATCHING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pymatching_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYMATCHING_CONSTS:
        return PYMATCHING_CONSTS[word]
    if word in PYMATCHING_FUNCS:
        return PYMATCHING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYMATCHING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYMATCHING_TOKEN.sub(_pymatching_replace, text)
