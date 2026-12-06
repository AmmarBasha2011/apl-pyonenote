"""مولّد تلقائياً — مكتبة pyonenote لـ APL.

مكتبة pyOneNote للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyOneNote، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYONENOTE_FUNCS = {
    "بي_واحد_نوت_ملف_نود_JCID": "pyOneNote.FileNode.JCID",
    "بي_واحد_نوت_ملف_نود_JCID_جلب_جسيد_اسم": "pyOneNote.FileNode.JCID.get_jcid_name",
    "بي_واحد_نوت_ملف_نود_اقرأ_فقط_وبجيكت_ديكلاراتيون_2_ريف_عدد_FND": "pyOneNote.FileNode.ReadOnlyObjectDeclaration2RefCountFND",
    "بي_واحد_نوت_ملف_نود_اقرأ_فقط_وبجيكت_ديكلاراتيون_2_لارج_ريف_عدد_FND": "pyOneNote.FileNode.ReadOnlyObjectDeclaration2LargeRefCountFND",
    "بي_واحد_نوت_ملف_نود_برت_فاور_بايتات_من_طول_فولويد_حسب_بيانات": "pyOneNote.FileNode.PrtFourBytesOfLengthFollowedByData",
    "بي_واحد_نوت_ملف_نود_بروبيرتي_ID": "pyOneNote.FileNode.PropertyID",
    "بي_واحد_نوت_ملف_نود_بروبيرتي_ID_جلب_بروبيرتي_اسم": "pyOneNote.FileNode.PropertyID.get_property_name",
    "بي_واحد_نوت_ملف_نود_بروبيرتي_ضبط": "pyOneNote.FileNode.PropertySet",
    "بي_واحد_نوت_ملف_نود_بروبيرتي_ضبط_بارس_فيليتيم": "pyOneNote.FileNode.PropertySet.parse_filetime",
    "بي_واحد_نوت_ملف_نود_بروبيرتي_ضبط_جلب_بروبيرتيس": "pyOneNote.FileNode.PropertySet.get_properties",
    "بي_واحد_نوت_ملف_نود_بروبيرتي_ضبط_جلب_كومباكت_يدس": "pyOneNote.FileNode.PropertySet.get_compact_ids",
    "بي_واحد_نوت_ملف_نود_بروبيرتي_ضبط_لسيد_إلى_نص": "pyOneNote.FileNode.PropertySet.lcid_to_string",
    "بي_واحد_نوت_ملف_نود_بروبيرتي_ضبط_هالف_ينتش_حجم_إلى_بيكسيلس": "pyOneNote.FileNode.PropertySet.half_inch_size_to_pixels",
    "بي_واحد_نوت_ملف_نود_بروبيرتي_ضبط_وقت_32_إلى_تاريخ_ووقت": "pyOneNote.FileNode.PropertySet.time32_to_datetime",
    "بي_واحد_نوت_ملف_نود_بيانات_سيجناتور_جمّع_ديفينيتيون_FND": "pyOneNote.FileNode.DataSignatureGroupDefinitionFND",
    "بي_واحد_نوت_ملف_نود_جلوبال_يد_تابل_ينتري_FNDX": "pyOneNote.FileNode.GlobalIdTableEntryFNDX",
    "بي_واحد_نوت_ملف_نود_روت_وبجيكت_ريفيرينك_2_FNDX": "pyOneNote.FileNode.RootObjectReference2FNDX",
    "بي_واحد_نوت_ملف_نود_روت_وبجيكت_ريفيرينك_3_FND": "pyOneNote.FileNode.RootObjectReference3FND",
    "بي_واحد_نوت_ملف_نود_ريفيسيون_رول_اند_كونتيكست_ديكلاراتيون_FND": "pyOneNote.FileNode.RevisionRoleAndContextDeclarationFND",
    "بي_واحد_نوت_ملف_نود_ريفيسيون_رول_ديكلاراتيون_FND": "pyOneNote.FileNode.RevisionRoleDeclarationFND",
    "بي_واحد_نوت_ملف_نود_ريفيسيون_مانيفيست_بدء_4_FND": "pyOneNote.FileNode.RevisionManifestStart4FND",
    "بي_واحد_نوت_ملف_نود_ريفيسيون_مانيفيست_بدء_6_FND": "pyOneNote.FileNode.RevisionManifestStart6FND",
    "بي_واحد_نوت_ملف_نود_ريفيسيون_مانيفيست_بدء_7_FND": "pyOneNote.FileNode.RevisionManifestStart7FND",
    "بي_واحد_نوت_ملف_نود_ريفيسيون_مانيفيست_قائمة_بدء_FND": "pyOneNote.FileNode.RevisionManifestListStartFND",
    "بي_واحد_نوت_ملف_نود_ريفيسيون_مانيفيست_قائمة_ريفيرينك_FND": "pyOneNote.FileNode.RevisionManifestListReferenceFND",
    "بي_واحد_نوت_ملف_نود_كومباكت_ID": "pyOneNote.FileNode.CompactID",
    "بي_واحد_نوت_ملف_نود_ملف_بيانات_ستور_قائمة_ريفيرينك_FND": "pyOneNote.FileNode.FileDataStoreListReferenceFND",
    "بي_واحد_نوت_ملف_نود_ملف_بيانات_ستور_وبجيكت": "pyOneNote.FileNode.FileDataStoreObject",
    "بي_واحد_نوت_ملف_نود_ملف_بيانات_ستور_وبجيكت_ريفيرينك_FND": "pyOneNote.FileNode.FileDataStoreObjectReferenceFND",
    "بي_واحد_نوت_ملف_نود_ملف_مقطع_ريفيرينك_32": "pyOneNote.FileNode.FileChunkReference32",
    "بي_واحد_نوت_ملف_نود_ملف_مقطع_ريفيرينك_64_كس_32": "pyOneNote.FileNode.FileChunkReference64x32",
    "بي_واحد_نوت_ملف_نود_ملف_نود": "pyOneNote.FileNode.FileNode",
    "بي_واحد_نوت_ملف_نود_ملف_نود_قائمة": "pyOneNote.FileNode.FileNodeList",
    "بي_واحد_نوت_ملف_نود_ملف_نود_قائمة_فراجمينت": "pyOneNote.FileNode.FileNodeListFragment",
    "بي_واحد_نوت_ملف_نود_ملف_نود_قائمة_هيدير": "pyOneNote.FileNode.FileNodeListHeader",
    "بي_واحد_نوت_ملف_نود_ملف_نود_مقطع_ريفيرينك": "pyOneNote.FileNode.FileNodeChunkReference",
    "بي_واحد_نوت_ملف_نود_ملف_نود_مقطع_ريفيرينك_هل_فكر_نيل": "pyOneNote.FileNode.FileNodeChunkReference.isFcrNil",
    "بي_واحد_نوت_ملف_نود_ملف_نود_هيدير": "pyOneNote.FileNode.FileNodeHeader",
    "بي_واحد_نوت_ملف_نود_نص_ين_ستوراج_بوفير": "pyOneNote.FileNode.StringInStorageBuffer",
    "بي_واحد_نوت_ملف_نود_وبجيكت_جمّع_بدء_FND": "pyOneNote.FileNode.ObjectGroupStartFND",
    "بي_واحد_نوت_ملف_نود_وبجيكت_جمّع_قائمة_ريفيرينك_FND": "pyOneNote.FileNode.ObjectGroupListReferenceFND",
    "بي_واحد_نوت_ملف_نود_وبجيكت_ديكلاراتيون_2_بودي": "pyOneNote.FileNode.ObjectDeclaration2Body",
    "بي_واحد_نوت_ملف_نود_وبجيكت_ديكلاراتيون_2_ريف_عدد_FND": "pyOneNote.FileNode.ObjectDeclaration2RefCountFND",
    "بي_واحد_نوت_ملف_نود_وبجيكت_ديكلاراتيون_2_لارج_ريف_عدد_FND": "pyOneNote.FileNode.ObjectDeclaration2LargeRefCountFND",
    "بي_واحد_نوت_ملف_نود_وبجيكت_ديكلاراتيون_ملف_بيانات_3_ريف_عدد_FND": "pyOneNote.FileNode.ObjectDeclarationFileData3RefCountFND",
    "بي_واحد_نوت_ملف_نود_وبجيكت_سباك_مانيفيست_روت_FND": "pyOneNote.FileNode.ObjectSpaceManifestRootFND",
    "بي_واحد_نوت_ملف_نود_وبجيكت_سباك_مانيفيست_قائمة_بدء_FND": "pyOneNote.FileNode.ObjectSpaceManifestListStartFND",
    "بي_واحد_نوت_ملف_نود_وبجيكت_سباك_مانيفيست_قائمة_ريفيرينك_FND": "pyOneNote.FileNode.ObjectSpaceManifestListReferenceFND",
    "بي_واحد_نوت_ملف_نود_وبجيكت_سباك_وبجيكت_بروب_ضبط": "pyOneNote.FileNode.ObjectSpaceObjectPropSet",
    "بي_واحد_نوت_ملف_نود_وبجيكت_سباك_وبجيكت_تدفق_من_I_دس": "pyOneNote.FileNode.ObjectSpaceObjectStreamOfIDs",
    "بي_واحد_نوت_ملف_نود_وبجيكت_سباك_وبجيكت_تدفق_من_I_دس_اقرأ": "pyOneNote.FileNode.ObjectSpaceObjectStreamOfIDs.read",
    "بي_واحد_نوت_ملف_نود_وبجيكت_سباك_وبجيكت_تدفق_من_I_دس_ريسيت": "pyOneNote.FileNode.ObjectSpaceObjectStreamOfIDs.reset",
    "بي_واحد_نوت_ملف_نود_وبجيكت_سباك_وبجيكت_تدفق_هيدير": "pyOneNote.FileNode.ObjectSpaceObjectStreamHeader",
    "بي_واحد_نوت_ملف_نود_وبجيكت_معلومات_ديبيندينسي_وفيريد_32": "pyOneNote.FileNode.ObjectInfoDependencyOverride32",
    "بي_واحد_نوت_ملف_نود_وبجيكت_معلومات_ديبيندينسي_وفيريد_8": "pyOneNote.FileNode.ObjectInfoDependencyOverride8",
    "بي_واحد_نوت_ملف_نود_وبجيكت_معلومات_ديبيندينسي_وفيريد_بيانات": "pyOneNote.FileNode.ObjectInfoDependencyOverrideData",
    "بي_واحد_نوت_ملف_نود_وبجيكت_معلومات_ديبيندينسي_وفيريديس_FND": "pyOneNote.FileNode.ObjectInfoDependencyOverridesFND",
    "بي_واحد_نوت_ملف_نود_يكستينديد_GUID": "pyOneNote.FileNode.ExtendedGUID",
    "بي_واحد_نوت_مين_بروسيس_ونينوت_ملف": "pyOneNote.Main.process_onenote_file",
    "بي_واحد_نوت_مين_تشيك_فاليد": "pyOneNote.Main.check_valid",
    "بي_واحد_نوت_مين_جلب_هيكس_فورمات": "pyOneNote.Main.get_hex_format",
    "بي_واحد_نوت_مين_مين": "pyOneNote.Main.main",
    "بي_واحد_نوت_هيدير_هيدير": "pyOneNote.Header.Header",
    "بي_واحد_نوت_هيدير_هيدير_كونفيرت_إلى_ديكتيوناري": "pyOneNote.Header.Header.convert_to_dictionary",
    "بي_واحد_نوت_واحد_دوكومينت_واحد_دوكمينت": "pyOneNote.OneDocument.OneDocment",
    "بي_واحد_نوت_واحد_دوكومينت_واحد_دوكمينت_ترافيرس_نوديس": "pyOneNote.OneDocument.OneDocment.traverse_nodes",
    "بي_واحد_نوت_واحد_دوكومينت_واحد_دوكمينت_جلب_بروبيرتيس": "pyOneNote.OneDocument.OneDocment.get_properties",
    "بي_واحد_نوت_واحد_دوكومينت_واحد_دوكمينت_جلب_جسون": "pyOneNote.OneDocument.OneDocment.get_json",
    "بي_واحد_نوت_واحد_دوكومينت_واحد_دوكمينت_جلب_جلوبال_يدينتيفيكاتيون_تابل": "pyOneNote.OneDocument.OneDocment.get_global_identification_table",
    "بي_واحد_نوت_واحد_دوكومينت_واحد_دوكمينت_جلب_فيليس": "pyOneNote.OneDocument.OneDocment.get_files",
}

PYONENOTE_CONSTS = {
    "بي_واحد_نوت_ملف_نود_DEBUG": "pyOneNote.FileNode.DEBUG",
    "بي_واحد_نوت_مين_DEBUG": "pyOneNote.Main.DEBUG",
    "بي_واحد_نوت_هيدير_DEBUG": "pyOneNote.Header.DEBUG",
    "بي_واحد_نوت_هيدير_هيدير_هيدير_فورمات": "pyOneNote.Header.Header.HEADER_FORMAT",
    "بي_واحد_نوت_واحد_دوكومينت_DEBUG": "pyOneNote.OneDocument.DEBUG",
}

IMPORT_MODULES = ['pyOneNote', 'pyOneNote.FileNode', 'pyOneNote.Header', 'pyOneNote.Main', 'pyOneNote.OneDocument']
IMPORT_CHECK = r"(?<![\w.])(?:pyOneNote)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYONENOTE_HELP = [
    "# pyonenote - مكتبة pyOneNote للغة APL",
]

_PYONENOTE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyonenote_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYONENOTE_CONSTS:
        return PYONENOTE_CONSTS[word]
    if word in PYONENOTE_FUNCS:
        return PYONENOTE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYONENOTE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYONENOTE_TOKEN.sub(_pyonenote_replace, text)
