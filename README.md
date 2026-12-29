Last updated: 2026-12-07

# مكتبة urlcanon للغة APL

مكتبة urlcanon للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `urlcanon`.

## التثبيت

```
عمار مكتبة تحميل urlcanon
```

أو من داخل مشروعك:

```apl
استورد urlcanon
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `urlcanon`، فلازم تكون متسطبة:

```
pip install urlcanon
```

## الكلمات اللي بتضيفها

**63 عنصراً عربياً** (الدوال: 63، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ورلكانون_اعكس_هوست` | `urlcanon.reverse_host` | دالة |
| `ورلكانون_بارس_بارس_باثيش` | `urlcanon.parse.parse_pathish` | دالة |
| `ورلكانون_بارس_بارس_ورل` | `urlcanon.parse.parse_url` | دالة |
| `ورلكانون_بارس_بارس_يبف_4` | `urlcanon.parse.parse_ipv4` | دالة |
| `ورلكانون_بارس_بارس_يبف_4_ور_6` | `urlcanon.parse.parse_ipv4or6` | دالة |
| `ورلكانون_بارس_بارسيد_ورل` | `urlcanon.parse.ParsedUrl` | دالة |
| `ورلكانون_بارس_بارسيد_ورل_سورت` | `urlcanon.parse.ParsedUrl.ssurt` | دالة |
| `ورلكانون_بارس_بارسيد_ورل_سورت_2` | `urlcanon.parse.ParsedUrl.surt` | دالة |
| `ورلكانون_بارس_بارسيد_ورل_سورت_انسيستري` | `urlcanon.parse.ParsedUrl.surt_ancestry` | دالة |
| `ورلكانون_روليس_طابق_رول` | `urlcanon.rules.MatchRule` | دالة |
| `ورلكانون_روليس_طابق_رول_ابليس` | `urlcanon.rules.MatchRule.applies` | دالة |
| `ورلكانون_روليس_هوست_مطابقات_دومين` | `urlcanon.rules.host_matches_domain` | دالة |
| `ورلكانون_روليس_هوست_مطابقات_دومين_بالضبط` | `urlcanon.rules.host_matches_domain_exactly` | دالة |
| `ورلكانون_روليس_ورل_مطابقات_دومين` | `urlcanon.rules.url_matches_domain` | دالة |
| `ورلكانون_روليس_ورل_مطابقات_دومين_بالضبط` | `urlcanon.rules.url_matches_domain_exactly` | دالة |
| `ورلكانون_سورت_هوست` | `urlcanon.ssurt_host` | دالة |
| `ورلكانون_كانون_احذف_تابس_اند_نيولينيس` | `urlcanon.canon.remove_tabs_and_newlines` | دالة |
| `ورلكانون_كانون_احذف_ريدوندانت_امبيرساندس_فروم_كويري` | `urlcanon.canon.remove_redundant_ampersands_from_query` | دالة |
| `ورلكانون_كانون_احذف_فراجمينت` | `urlcanon.canon.remove_fragment` | دالة |
| `ورلكانون_كانون_احذف_ليدينج_تريلينج_جونك` | `urlcanon.canon.remove_leading_trailing_junk` | دالة |
| `ورلكانون_كانون_احذف_وسيرينفو` | `urlcanon.canon.remove_userinfo` | دالة |
| `ورلكانون_كانون_اطوِ_كونسيكوتيف_سلاشيس` | `urlcanon.canon.collapse_consecutive_slashes` | دالة |
| `ورلكانون_كانون_افتراضي_ستشيم_هتب` | `urlcanon.canon.default_scheme_http` | دالة |
| `ورلكانون_كانون_الفا_ريوردير_كويري` | `urlcanon.canon.alpha_reorder_query` | دالة |
| `ورلكانون_كانون_بكت_ديكود_توكين_ريبيتيدلي` | `urlcanon.canon.pct_decode_token_repeatedly` | دالة |
| `ورلكانون_كانون_بكت_ديكود_ريبيتيدلي` | `urlcanon.canon.pct_decode_repeatedly` | دالة |
| `ورلكانون_كانون_بكت_ديكود_ريبيتيدلي_يكسيبت_كويري` | `urlcanon.canon.pct_decode_repeatedly_except_query` | دالة |
| `ورلكانون_كانون_بكت_ديكود_هوست` | `urlcanon.canon.pct_decode_host` | دالة |
| `ورلكانون_كانون_بكت_ينكود` | `urlcanon.canon.pct_encode` | دالة |
| `ورلكانون_كانون_بكت_ينكود_فراجمينت` | `urlcanon.canon.pct_encode_fragment` | دالة |
| `ورلكانون_كانون_بكت_ينكود_كويري` | `urlcanon.canon.pct_encode_query` | دالة |
| `ورلكانون_كانون_بكت_ينكود_مسار` | `urlcanon.canon.pct_encode_path` | دالة |
| `ورلكانون_كانون_بكت_ينكود_هوست` | `urlcanon.canon.pct_encode_host` | دالة |
| `ورلكانون_كانون_بكت_ينكود_وسيرينفو` | `urlcanon.canon.pct_encode_userinfo` | دالة |
| `ورلكانون_كانون_بونيكود_سبيسيال_هوست` | `urlcanon.canon.punycode_special_host` | دالة |
| `ورلكانون_كانون_تو_سلاشيس` | `urlcanon.canon.two_slashes` | دالة |
| `ورلكانون_كانون_جوجل_بكت_ينكود` | `urlcanon.canon.google_pct_encode` | دالة |
| `ورلكانون_كانون_دوتيد_ديسيمال` | `urlcanon.canon.dotted_decimal` | دالة |
| `ورلكانون_كانون_ريبارس_هوست` | `urlcanon.canon.reparse_host` | دالة |
| `ورلكانون_كانون_ريسولف_مسار_دوتس` | `urlcanon.canon.resolve_path_dots` | دالة |
| `ورلكانون_كانون_ستريب_تريلينج_سلاش_ونليس_يمبتي` | `urlcanon.canon.strip_trailing_slash_unless_empty` | دالة |
| `ورلكانون_كانون_ستريب_سيسيون_يدس_فروم_كويري` | `urlcanon.canon.strip_session_ids_from_query` | دالة |
| `ورلكانون_كانون_ستريب_سيسيون_يدس_فروم_مسار` | `urlcanon.canon.strip_session_ids_from_path` | دالة |
| `ورلكانون_كانون_ستريب_و` | `urlcanon.canon.strip_www` | دالة |
| `ورلكانون_كانون_فيكس_باكسلاشيس` | `urlcanon.canon.fix_backslashes` | دالة |
| `ورلكانون_كانون_فيكس_هوست_دوتس` | `urlcanon.canon.fix_host_dots` | دالة |
| `ورلكانون_كانون_كانونيكاليزير` | `urlcanon.canon.Canonicalizer` | دالة |
| `ورلكانون_كانون_كانونيكاليزير_رول_ابليس` | `urlcanon.canon.Canonicalizer.rule_applies` | دالة |
| `ورلكانون_كانون_كانونيكاليزير_كانونيكاليز` | `urlcanon.canon.Canonicalizer.canonicalize` | دالة |
| `ورلكانون_كانون_كلين_وب_وسيرينفو` | `urlcanon.canon.clean_up_userinfo` | دالة |
| `ورلكانون_كانون_لويركاس_ستشيم` | `urlcanon.canon.lowercase_scheme` | دالة |
| `ورلكانون_كانون_لويركاس_كويري` | `urlcanon.canon.lowercase_query` | دالة |
| `ورلكانون_كانون_لويركاس_مسار` | `urlcanon.canon.lowercase_path` | دالة |
| `ورلكانون_كانون_ليدينج_سلاش` | `urlcanon.canon.leading_slash` | دالة |
| `ورلكانون_كانون_ليس_دومب_بكت_ريكود_كويري` | `urlcanon.canon.less_dumb_pct_recode_query` | دالة |
| `ورلكانون_كانون_ليس_دومب_بكت_ينكود` | `urlcanon.canon.less_dumb_pct_encode` | دالة |
| `ورلكانون_كانون_نورماليز_مسار_دوتس` | `urlcanon.canon.normalize_path_dots` | دالة |
| `ورلكانون_كانون_نورماليز_هوست` | `urlcanon.canon.normalize_host` | دالة |
| `ورلكانون_كانون_نورماليز_يب_ادريس` | `urlcanon.canon.normalize_ip_address` | دالة |
| `ورلكانون_كانون_هتبس_إلى_هتب` | `urlcanon.canon.https_to_http` | دالة |
| `ورلكانون_كانون_وميت_كويستيون_مارك_يف_كويري_يمبتي` | `urlcanon.canon.omit_question_mark_if_query_empty` | دالة |
| `ورلكانون_كانون_يليد_افتراضي_بورت` | `urlcanon.canon.elide_default_port` | دالة |
| `ورلكانون_كانون_يمبتي_مسار_إلى_سلاش` | `urlcanon.canon.empty_path_to_slash` | دالة |
