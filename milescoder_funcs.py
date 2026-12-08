"""مولّد تلقائياً — مكتبة milescoder لـ APL.

مكتبة milescoder للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية milescoder، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MILESCODER_FUNCS = {
    "ميليسكودير_كونفيرتير_MILES_كودير": "milescoder.converter.MILESCoder",
    "ميليسكودير_كونفيرتير_MILES_كودير_ديكود": "milescoder.converter.MILESCoder.decode",
    "ميليسكودير_كونفيرتير_MILES_كودير_ينكود": "milescoder.converter.MILESCoder.encode",
    "ميليسكودير_موديلس_EBSD": "milescoder.models.EBSD",
    "ميليسكودير_موديلس_IPF_ينوم": "milescoder.models.IPFEnum",
    "ميليسكودير_موديلس_JSON_كونفيرسيون_ريسبونس": "milescoder.models.JSONConversionResponse",
    "ميليسكودير_موديلس_JSON_كونفيرسيون_ريكويست": "milescoder.models.JSONConversionRequest",
    "ميليسكودير_موديلس_L_0_باراميتيرس": "milescoder.models.L0Parameters",
    "ميليسكودير_موديلس_L_1_باراميتيرس": "milescoder.models.L1Parameters",
    "ميليسكودير_موديلس_L_2_باراميتيرس": "milescoder.models.L2Parameters",
    "ميليسكودير_موديلس_L_3_باراميتيرس": "milescoder.models.L3Parameters",
    "ميليسكودير_موديلس_L_4_باراميتيرس": "milescoder.models.L4Parameters",
    "ميليسكودير_موديلس_L_5_باراميتيرس": "milescoder.models.L5Parameters",
    "ميليسكودير_موديلس_MILES_بيانات": "milescoder.models.MILESData",
    "ميليسكودير_موديلس_MILES_فيلد": "milescoder.models.MILESField",
    "ميليسكودير_موديلس_MILES_كونفيرسيون_ريسبونس": "milescoder.models.MILESConversionResponse",
    "ميليسكودير_موديلس_MILES_كونفيرسيون_ريكويست": "milescoder.models.MILESConversionRequest",
    "ميليسكودير_موديلس_الوي_معلومات": "milescoder.models.AlloyInfo",
    "ميليسكودير_موديلس_الوي_معلومات_سانيتيز_نص": "milescoder.models.AlloyInfo.sanitize_string",
    "ميليسكودير_موديلس_انيمال_موديل": "milescoder.models.AnimalModel",
    "ميليسكودير_موديلس_بيتينج": "milescoder.models.Pitting",
    "ميليسكودير_موديلس_جرين_باونداري": "milescoder.models.GrainBoundary",
    "ميليسكودير_موديلس_جرينس": "milescoder.models.Grains",
    "ميليسكودير_موديلس_جينيراليزيد_كوروسيون": "milescoder.models.GeneralizedCorrosion",
    "ميليسكودير_موديلس_دروبليتس": "milescoder.models.Droplets",
    "ميليسكودير_موديلس_روليد_سورفاك": "milescoder.models.RolledSurface",
    "ميليسكودير_موديلس_سبيكتروسكوبي": "milescoder.models.Spectroscopy",
    "ميليسكودير_موديلس_سكانينج_ستراتيجي": "milescoder.models.ScanningStrategy",
    "ميليسكودير_موديلس_سوب_ورينتاتيون": "milescoder.models.SubOrientation",
    "ميليسكودير_موديلس_سورفاك_تريتمينت": "milescoder.models.SurfaceTreatment",
    "ميليسكودير_موديلس_سورفاك_تريتمينت_نوع": "milescoder.models.SurfaceTreatmentType",
    "ميليسكودير_موديلس_فيليفورم_كوروسيون": "milescoder.models.FiliformCorrosion",
    "ميليسكودير_موديلس_كريستال_ستروكتور": "milescoder.models.CrystalStructure",
    "ميليسكودير_موديلس_كريستال_فاس": "milescoder.models.CrystalPhase",
    "ميليسكودير_موديلس_كريستال_ورينتاتيون": "milescoder.models.CrystalOrientation",
    "ميليسكودير_موديلس_كلاد_لير": "milescoder.models.CladLayer",
    "ميليسكودير_موديلس_كومباوند": "milescoder.models.Compound",
    "ميليسكودير_موديلس_كومباوند_سانيتيز_سميليس_نص": "milescoder.models.Compound.sanitize_smiles_string",
    "ميليسكودير_موديلس_كومباوند_سانيتيز_كومباوند_اسم": "milescoder.models.Compound.sanitize_compound_name",
    "ميليسكودير_موديلس_كومبوسيتيون_جزء": "milescoder.models.CompositionPart",
    "ميليسكودير_موديلس_ميليس_فيلد": "milescoder.models.miles_field",
    "ميليسكودير_موديلس_هاردنيس": "milescoder.models.Hardness",
    "ميليسكودير_موديلس_هيت_تريتمينت": "milescoder.models.HeatTreatment",
    "ميليسكودير_موديلس_هيت_تريتمينت_نوع": "milescoder.models.HeatTreatmentType",
    "ميليسكودير_موديلس_يكستروسيون_نمط": "milescoder.models.ExtrusionMode",
    "ميليسكودير_موديلس_يليكتروليت": "milescoder.models.Electrolyte",
    "ميليسكودير_موديلس_يمبلانتاتيون_سيت": "milescoder.models.ImplantationSite",
}

MILESCODER_CONSTS = {
    "ميليسكودير_موديلس_IPF_ينوم_X": "milescoder.models.IPFEnum.X",
    "ميليسكودير_موديلس_IPF_ينوم_Y": "milescoder.models.IPFEnum.Y",
    "ميليسكودير_موديلس_IPF_ينوم_Z": "milescoder.models.IPFEnum.Z",
    "ميليسكودير_موديلس_كريستال_ستروكتور_BCC": "milescoder.models.CrystalStructure.BCC",
    "ميليسكودير_موديلس_كريستال_ستروكتور_FCC": "milescoder.models.CrystalStructure.FCC",
    "ميليسكودير_موديلس_كريستال_ستروكتور_HCP": "milescoder.models.CrystalStructure.HCP",
}

IMPORT_MODULES = ['milescoder', 'milescoder.converter', 'milescoder.models']
IMPORT_CHECK = r"(?<![\w.])(?:milescoder)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MILESCODER_HELP = [
    "# milescoder - مكتبة milescoder للغة APL",
]

_MILESCODER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _milescoder_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MILESCODER_CONSTS:
        return MILESCODER_CONSTS[word]
    if word in MILESCODER_FUNCS:
        return MILESCODER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MILESCODER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MILESCODER_TOKEN.sub(_milescoder_replace, text)
