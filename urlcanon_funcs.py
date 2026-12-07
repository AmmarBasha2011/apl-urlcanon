"""مولّد تلقائياً — مكتبة urlcanon لـ APL.

مكتبة urlcanon للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية urlcanon، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

URLCANON_FUNCS = {
    "ورلكانون_اعكس_هوست": "urlcanon.reverse_host",
    "ورلكانون_بارس_بارس_باثيش": "urlcanon.parse.parse_pathish",
    "ورلكانون_بارس_بارس_ورل": "urlcanon.parse.parse_url",
    "ورلكانون_بارس_بارس_يبف_4": "urlcanon.parse.parse_ipv4",
    "ورلكانون_بارس_بارس_يبف_4_ور_6": "urlcanon.parse.parse_ipv4or6",
    "ورلكانون_بارس_بارسيد_ورل": "urlcanon.parse.ParsedUrl",
    "ورلكانون_بارس_بارسيد_ورل_سورت": "urlcanon.parse.ParsedUrl.ssurt",
    "ورلكانون_بارس_بارسيد_ورل_سورت_2": "urlcanon.parse.ParsedUrl.surt",
    "ورلكانون_بارس_بارسيد_ورل_سورت_انسيستري": "urlcanon.parse.ParsedUrl.surt_ancestry",
    "ورلكانون_روليس_طابق_رول": "urlcanon.rules.MatchRule",
    "ورلكانون_روليس_طابق_رول_ابليس": "urlcanon.rules.MatchRule.applies",
    "ورلكانون_روليس_هوست_مطابقات_دومين": "urlcanon.rules.host_matches_domain",
    "ورلكانون_روليس_هوست_مطابقات_دومين_بالضبط": "urlcanon.rules.host_matches_domain_exactly",
    "ورلكانون_روليس_ورل_مطابقات_دومين": "urlcanon.rules.url_matches_domain",
    "ورلكانون_روليس_ورل_مطابقات_دومين_بالضبط": "urlcanon.rules.url_matches_domain_exactly",
    "ورلكانون_سورت_هوست": "urlcanon.ssurt_host",
    "ورلكانون_كانون_احذف_تابس_اند_نيولينيس": "urlcanon.canon.remove_tabs_and_newlines",
    "ورلكانون_كانون_احذف_ريدوندانت_امبيرساندس_فروم_كويري": "urlcanon.canon.remove_redundant_ampersands_from_query",
    "ورلكانون_كانون_احذف_فراجمينت": "urlcanon.canon.remove_fragment",
    "ورلكانون_كانون_احذف_ليدينج_تريلينج_جونك": "urlcanon.canon.remove_leading_trailing_junk",
    "ورلكانون_كانون_احذف_وسيرينفو": "urlcanon.canon.remove_userinfo",
    "ورلكانون_كانون_اطوِ_كونسيكوتيف_سلاشيس": "urlcanon.canon.collapse_consecutive_slashes",
    "ورلكانون_كانون_افتراضي_ستشيم_هتب": "urlcanon.canon.default_scheme_http",
    "ورلكانون_كانون_الفا_ريوردير_كويري": "urlcanon.canon.alpha_reorder_query",
    "ورلكانون_كانون_بكت_ديكود_توكين_ريبيتيدلي": "urlcanon.canon.pct_decode_token_repeatedly",
    "ورلكانون_كانون_بكت_ديكود_ريبيتيدلي": "urlcanon.canon.pct_decode_repeatedly",
    "ورلكانون_كانون_بكت_ديكود_ريبيتيدلي_يكسيبت_كويري": "urlcanon.canon.pct_decode_repeatedly_except_query",
    "ورلكانون_كانون_بكت_ديكود_هوست": "urlcanon.canon.pct_decode_host",
    "ورلكانون_كانون_بكت_ينكود": "urlcanon.canon.pct_encode",
    "ورلكانون_كانون_بكت_ينكود_فراجمينت": "urlcanon.canon.pct_encode_fragment",
    "ورلكانون_كانون_بكت_ينكود_كويري": "urlcanon.canon.pct_encode_query",
    "ورلكانون_كانون_بكت_ينكود_مسار": "urlcanon.canon.pct_encode_path",
    "ورلكانون_كانون_بكت_ينكود_هوست": "urlcanon.canon.pct_encode_host",
    "ورلكانون_كانون_بكت_ينكود_وسيرينفو": "urlcanon.canon.pct_encode_userinfo",
    "ورلكانون_كانون_بونيكود_سبيسيال_هوست": "urlcanon.canon.punycode_special_host",
    "ورلكانون_كانون_تو_سلاشيس": "urlcanon.canon.two_slashes",
    "ورلكانون_كانون_جوجل_بكت_ينكود": "urlcanon.canon.google_pct_encode",
    "ورلكانون_كانون_دوتيد_ديسيمال": "urlcanon.canon.dotted_decimal",
    "ورلكانون_كانون_ريبارس_هوست": "urlcanon.canon.reparse_host",
    "ورلكانون_كانون_ريسولف_مسار_دوتس": "urlcanon.canon.resolve_path_dots",
    "ورلكانون_كانون_ستريب_تريلينج_سلاش_ونليس_يمبتي": "urlcanon.canon.strip_trailing_slash_unless_empty",
    "ورلكانون_كانون_ستريب_سيسيون_يدس_فروم_كويري": "urlcanon.canon.strip_session_ids_from_query",
    "ورلكانون_كانون_ستريب_سيسيون_يدس_فروم_مسار": "urlcanon.canon.strip_session_ids_from_path",
    "ورلكانون_كانون_ستريب_و": "urlcanon.canon.strip_www",
    "ورلكانون_كانون_فيكس_باكسلاشيس": "urlcanon.canon.fix_backslashes",
    "ورلكانون_كانون_فيكس_هوست_دوتس": "urlcanon.canon.fix_host_dots",
    "ورلكانون_كانون_كانونيكاليزير": "urlcanon.canon.Canonicalizer",
    "ورلكانون_كانون_كانونيكاليزير_رول_ابليس": "urlcanon.canon.Canonicalizer.rule_applies",
    "ورلكانون_كانون_كانونيكاليزير_كانونيكاليز": "urlcanon.canon.Canonicalizer.canonicalize",
    "ورلكانون_كانون_كلين_وب_وسيرينفو": "urlcanon.canon.clean_up_userinfo",
    "ورلكانون_كانون_لويركاس_ستشيم": "urlcanon.canon.lowercase_scheme",
    "ورلكانون_كانون_لويركاس_كويري": "urlcanon.canon.lowercase_query",
    "ورلكانون_كانون_لويركاس_مسار": "urlcanon.canon.lowercase_path",
    "ورلكانون_كانون_ليدينج_سلاش": "urlcanon.canon.leading_slash",
    "ورلكانون_كانون_ليس_دومب_بكت_ريكود_كويري": "urlcanon.canon.less_dumb_pct_recode_query",
    "ورلكانون_كانون_ليس_دومب_بكت_ينكود": "urlcanon.canon.less_dumb_pct_encode",
    "ورلكانون_كانون_نورماليز_مسار_دوتس": "urlcanon.canon.normalize_path_dots",
    "ورلكانون_كانون_نورماليز_هوست": "urlcanon.canon.normalize_host",
    "ورلكانون_كانون_نورماليز_يب_ادريس": "urlcanon.canon.normalize_ip_address",
    "ورلكانون_كانون_هتبس_إلى_هتب": "urlcanon.canon.https_to_http",
    "ورلكانون_كانون_وميت_كويستيون_مارك_يف_كويري_يمبتي": "urlcanon.canon.omit_question_mark_if_query_empty",
    "ورلكانون_كانون_يليد_افتراضي_بورت": "urlcanon.canon.elide_default_port",
    "ورلكانون_كانون_يمبتي_مسار_إلى_سلاش": "urlcanon.canon.empty_path_to_slash",
}

URLCANON_CONSTS = {
}

IMPORT_MODULES = ['urlcanon', 'urlcanon.canon', 'urlcanon.parse', 'urlcanon.rules']
IMPORT_CHECK = r"(?<![\w.])(?:urlcanon)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

URLCANON_HELP = [
    "# urlcanon - مكتبة urlcanon للغة APL",
]

_URLCANON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _urlcanon_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in URLCANON_CONSTS:
        return URLCANON_CONSTS[word]
    if word in URLCANON_FUNCS:
        return URLCANON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def URLCANON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _URLCANON_TOKEN.sub(_urlcanon_replace, text)
