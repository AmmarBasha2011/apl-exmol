"""مولّد تلقائياً — مكتبة exmol لـ APL.

مكتبة exmol للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية exmol، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EXMOL_FUNCS = {
    "يكسمول_بلوت_وتيلس_أدرج_سفج": "exmol.plot_utils.insert_svg",
    "يكسمول_بلوت_وتيلس_بلوت_سباك_حسب_فيت": "exmol.plot_utils.plot_space_by_fit",
    "يكسمول_بلوت_وتيلس_تريم": "exmol.plot_utils.trim",
    "يكسمول_بلوت_وتيلس_سيميلاريتي_طبّق_وسينج_تستاتس": "exmol.plot_utils.similarity_map_using_tstats",
    "يكسمول_بلوت_وتيلس_مولديف": "exmol.plot_utils.moldiff",
    "يكسمول_بيانات_ديسكريبتورس": "exmol.data.Descriptors",
    "يكسمول_بيانات_يكسامبل": "exmol.data.Example",
    "يكسمول_ستونيد_ستونيد_جلب_سيلفي_تشارس": "exmol.stoned.stoned.get_selfie_chars",
    "يكسمول_ستونيد_ستونيد_جلب_فب_سكوريس": "exmol.stoned.stoned.get_fp_scores",
    "يكسمول_ستونيد_ستونيد_جلب_فينجيربرينت": "exmol.stoned.stoned.get_fingerprint",
    "يكسمول_ستونيد_ستونيد_جلب_موتاتيد_سيلفيس": "exmol.stoned.stoned.get_mutated_SELFIES",
    "يكسمول_ستونيد_ستونيد_راندوميز_سميليس": "exmol.stoned.stoned.randomize_smiles",
    "يكسمول_ستونيد_ستونيد_سانيتيز_سميليس": "exmol.stoned.stoned.sanitize_smiles",
    "يكسمول_ستونيد_ستونيد_لارجيست_مول": "exmol.stoned.stoned.largest_mol",
    "يكسمول_ستونيد_ستونيد_موتات_سيلفي": "exmol.stoned.stoned.mutate_selfie",
    "يكسمول_يكسمول_أضف_ديسكريبتورس": "exmol.exmol.add_descriptors",
    "يكسمول_يكسمول_اسم_مورجان_بيت": "exmol.exmol.name_morgan_bit",
    "يكسمول_يكسمول_امسح_ديسكريبتورس": "exmol.exmol.clear_descriptors",
    "يكسمول_يكسمول_بلوت_ديسكريبتورس": "exmol.exmol.plot_descriptors",
    "يكسمول_يكسمول_بلوت_سباك": "exmol.exmol.plot_space",
    "يكسمول_يكسمول_بلوت_كف": "exmol.exmol.plot_cf",
    "يكسمول_يكسمول_تشيك_مولتيبل_اروماتيك_رينجس": "exmol.exmol.check_multiple_aromatic_rings",
    "يكسمول_يكسمول_جلب_باسيك_الفابيت": "exmol.exmol.get_basic_alphabet",
    "يكسمول_يكسمول_جلب_فونكتيونال_جراوبس": "exmol.exmol.get_functional_groups",
    "يكسمول_يكسمول_ركف_يكسبلين": "exmol.exmol.rcf_explain",
    "يكسمول_يكسمول_شغّل_تشيميد": "exmol.exmol.run_chemed",
    "يكسمول_يكسمول_شغّل_ستونيد": "exmol.exmol.run_stoned",
    "يكسمول_يكسمول_شغّل_كوستوم": "exmol.exmol.run_custom",
    "يكسمول_يكسمول_عينة_سباك": "exmol.exmol.sample_space",
    "يكسمول_يكسمول_كف_يكسبلين": "exmol.exmol.cf_explain",
    "يكسمول_يكسمول_ليم_يكسبلين": "exmol.exmol.lime_explain",
    "يكسمول_يكسمول_ميرج_نص_يكسبلينس": "exmol.exmol.merge_text_explains",
    "يكسمول_يكسمول_نص_يكسبلين": "exmol.exmol.text_explain",
    "يكسمول_يكسمول_نص_يكسبلين_جينيرات": "exmol.exmol.text_explain_generate",
}

EXMOL_CONSTS = {
    "يكسمول_TYPE_تشيكينج": "exmol.TYPE_CHECKING",
    "يكسمول_بلوت_وتيلس_TYPE_تشيكينج": "exmol.plot_utils.TYPE_CHECKING",
    "يكسمول_يكسمول_TYPE_تشيكينج": "exmol.exmol.TYPE_CHECKING",
}

IMPORT_MODULES = ['exmol', 'exmol.data', 'exmol.exmol', 'exmol.plot_utils', 'exmol.stoned.stoned']
IMPORT_CHECK = r"(?<![\w.])(?:exmol)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EXMOL_HELP = [
    "# exmol - مكتبة exmol للغة APL",
]

_EXMOL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _exmol_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EXMOL_CONSTS:
        return EXMOL_CONSTS[word]
    if word in EXMOL_FUNCS:
        return EXMOL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EXMOL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EXMOL_TOKEN.sub(_exmol_replace, text)
