"""مولّد تلقائياً — مكتبة selective_deps لـ APL.

مكتبة selective_deps للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية selective_deps، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SELECTIVE_DEPS_FUNCS = {
    "سيليكتيف_ديبس_بارسير_بارس_مانيفيست": "selective_deps.parser.parse_manifest",
    "سيليكتيف_ديبس_بارسير_ديبيندينسي_ديكلاراتيون_خطأ": "selective_deps.parser.DependencyDeclarationError",
    "سيليكتيف_ديبس_بارسير_طابق_ينبوتس": "selective_deps.parser.match_inputs",
    "سيليكتيف_ديبس_بارسير_مانيفيست_يدجيس": "selective_deps.parser.manifest_edges",
    "سيليكتيف_ديبس_بارسير_هل_ديكلاراتيون": "selective_deps.parser.is_declaration",
    "سيليكتيف_ديبس_ديبيندينسي_يدجيس": "selective_deps.dependency_edges",
    "سيليكتيف_ديبس_كروديد_سيديكارس": "selective_deps.crowded_sidecars",
    "سيليكتيف_ديبس_موديلس_ديبيندينسي_مانيفيست": "selective_deps.models.DependencyManifest",
    "سيليكتيف_ديبس_موديلس_ديبيندينسي_ينبوتس": "selective_deps.models.DependencyInputs",
    "سيليكتيف_ديبس_موديلس_كونتينتس_نود": "selective_deps.models.contents_node",
    "سيليكتيف_ديبس_موديلس_مانيفيست_ديبيندينسي_رول": "selective_deps.models.ManifestDependencyRule",
    "سيليكتيف_ديبس_موديلس_ملف_من": "selective_deps.models.file_of",
}

SELECTIVE_DEPS_CONSTS = {
    "سيليكتيف_ديبس_بارسير_STEM": "selective_deps.parser.STEM",
    "سيليكتيف_ديبس_بارسير_ديريكتوري_مانيفيست": "selective_deps.parser.DIRECTORY_MANIFEST",
    "سيليكتيف_ديبس_بارسير_سيديكار_سوفيكس": "selective_deps.parser.SIDECAR_SUFFIX",
    "سيليكتيف_ديبس_ديريكتوري_مانيفيست": "selective_deps.DIRECTORY_MANIFEST",
    "سيليكتيف_ديبس_سيديكار_سوفيكس": "selective_deps.SIDECAR_SUFFIX",
    "سيليكتيف_ديبس_كونتينتس_بريفيكس": "selective_deps.CONTENTS_PREFIX",
    "سيليكتيف_ديبس_موديلس_كونتينتس_بريفيكس": "selective_deps.models.CONTENTS_PREFIX",
}

IMPORT_MODULES = ['selective_deps', 'selective_deps.models', 'selective_deps.parser']
IMPORT_CHECK = r"(?<![\w.])(?:selective_deps)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SELECTIVE_DEPS_HELP = [
    "# selective_deps - مكتبة selective_deps للغة APL",
]

_SELECTIVE_DEPS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _selective_deps_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SELECTIVE_DEPS_CONSTS:
        return SELECTIVE_DEPS_CONSTS[word]
    if word in SELECTIVE_DEPS_FUNCS:
        return SELECTIVE_DEPS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SELECTIVE_DEPS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SELECTIVE_DEPS_TOKEN.sub(_selective_deps_replace, text)
