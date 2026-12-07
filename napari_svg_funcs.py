"""مولّد تلقائياً — مكتبة napari_svg لـ APL.

مكتبة napari_svg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية napari_svg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NAPARI_SVG_FUNCS = {
    "ناباري_سفج_كسمل_إلى_سفج_كسمل_إلى_سفج": "napari_svg.xml_to_svg.xml_to_svg",
    "ناباري_سفج_لير_إلى_كسمل_بوينتس_إلى_كسمل": "napari_svg.layer_to_xml.points_to_xml",
    "ناباري_سفج_لير_إلى_كسمل_شابيس_إلى_كسمل": "napari_svg.layer_to_xml.shapes_to_xml",
    "ناباري_سفج_لير_إلى_كسمل_فيكتورس_إلى_كسمل": "napari_svg.layer_to_xml.vectors_to_xml",
    "ناباري_سفج_لير_إلى_كسمل_لير_ترانسفورمس_إلى_كسمل_نص": "napari_svg.layer_to_xml.layer_transforms_to_xml_string",
    "ناباري_سفج_لير_إلى_كسمل_ماك_لينير_ماتريكس_اند_وفسيت": "napari_svg.layer_to_xml.make_linear_matrix_and_offset",
    "ناباري_سفج_لير_إلى_كسمل_يكستريما_بوينتس": "napari_svg.layer_to_xml.extrema_points",
    "ناباري_سفج_لير_إلى_كسمل_يكستريما_شابيس": "napari_svg.layer_to_xml.extrema_shapes",
    "ناباري_سفج_لير_إلى_كسمل_يكستريما_فيكتورس": "napari_svg.layer_to_xml.extrema_vectors",
    "ناباري_سفج_لير_إلى_كسمل_يكستريما_كوردس": "napari_svg.layer_to_xml.extrema_coords",
    "ناباري_سفج_لير_إلى_كسمل_يكستريما_يماج": "napari_svg.layer_to_xml.extrema_image",
    "ناباري_سفج_لير_إلى_كسمل_يماج_إلى_كسمل": "napari_svg.layer_to_xml.image_to_xml",
    "ناباري_سفج_هوك_يمبليمينتاتيونس_ناباري_اكتب_بوينتس": "napari_svg.hook_implementations.napari_write_points",
    "ناباري_سفج_هوك_يمبليمينتاتيونس_ناباري_اكتب_شابيس": "napari_svg.hook_implementations.napari_write_shapes",
    "ناباري_سفج_هوك_يمبليمينتاتيونس_ناباري_اكتب_فيكتورس": "napari_svg.hook_implementations.napari_write_vectors",
    "ناباري_سفج_هوك_يمبليمينتاتيونس_ناباري_اكتب_لابيلس": "napari_svg.hook_implementations.napari_write_labels",
    "ناباري_سفج_هوك_يمبليمينتاتيونس_ناباري_اكتب_يماج": "napari_svg.hook_implementations.napari_write_image",
    "ناباري_سفج_هوك_يمبليمينتاتيونس_ناباري_جلب_وريتير": "napari_svg.hook_implementations.napari_get_writer",
    "ناباري_سفج_هوك_يمبليمينتاتيونس_وريتير": "napari_svg.hook_implementations.writer",
}

NAPARI_SVG_CONSTS = {
}

IMPORT_MODULES = ['napari_svg', 'napari_svg.hook_implementations', 'napari_svg.layer_to_xml', 'napari_svg.xml_to_svg']
IMPORT_CHECK = r"(?<![\w.])(?:napari_svg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NAPARI_SVG_HELP = [
    "# napari_svg - مكتبة napari_svg للغة APL",
]

_NAPARI_SVG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _napari_svg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NAPARI_SVG_CONSTS:
        return NAPARI_SVG_CONSTS[word]
    if word in NAPARI_SVG_FUNCS:
        return NAPARI_SVG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NAPARI_SVG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NAPARI_SVG_TOKEN.sub(_napari_svg_replace, text)
