"""مولّد تلقائياً — مكتبة quom لـ APL.

مكتبة quom للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية quom، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QUOM_FUNCS = {
    "كوم_توكينيزير_بريبروسيسور_توكينيزير_بريبروسيسور_براجما_توكين": "quom.tokenizer.preprocessor_tokenizer.PreprocessorPragmaToken",
    "كوم_توكينيزير_بريبروسيسور_توكينيزير_بريبروسيسور_براجما_ونك_توكين": "quom.tokenizer.preprocessor_tokenizer.PreprocessorPragmaOnceToken",
    "كوم_توكينيزير_بريبروسيسور_توكينيزير_بريبروسيسور_تضمين_توكين": "quom.tokenizer.preprocessor_tokenizer.PreprocessorIncludeToken",
    "كوم_توكينيزير_بريبروسيسور_توكينيزير_بريبروسيسور_توكين": "quom.tokenizer.preprocessor_tokenizer.PreprocessorToken",
    "كوم_توكينيزير_بريبروسيسور_توكينيزير_بريبروسيسور_ديفين_توكين": "quom.tokenizer.preprocessor_tokenizer.PreprocessorDefineToken",
    "كوم_توكينيزير_بريبروسيسور_توكينيزير_بريبروسيسور_نهاية_يف_توكين": "quom.tokenizer.preprocessor_tokenizer.PreprocessorEndIfToken",
    "كوم_توكينيزير_بريبروسيسور_توكينيزير_بريبروسيسور_ونكنون_تضمين_توكين": "quom.tokenizer.preprocessor_tokenizer.PreprocessorUnknownIncludeToken",
    "كوم_توكينيزير_بريبروسيسور_توكينيزير_بريبروسيسور_يف_نوت_ديفينيد_توكين": "quom.tokenizer.preprocessor_tokenizer.PreprocessorIfNotDefinedToken",
    "كوم_توكينيزير_بريبروسيسور_توكينيزير_سكان_فور_بريبروسيسور": "quom.tokenizer.preprocessor_tokenizer.scan_for_preprocessor",
    "كوم_توكينيزير_بريبروسيسور_توكينيزير_سكان_فور_بريبروسيسور_براجما": "quom.tokenizer.preprocessor_tokenizer.scan_for_preprocessor_pragma",
    "كوم_توكينيزير_بريبروسيسور_توكينيزير_سكان_فور_بريبروسيسور_تضمين": "quom.tokenizer.preprocessor_tokenizer.scan_for_preprocessor_include",
    "كوم_توكينيزير_بريبروسيسور_توكينيزير_سكان_فور_سطر_نهاية": "quom.tokenizer.preprocessor_tokenizer.scan_for_line_end",
    "كوم_توكينيزير_بريبروسيسور_توكينيزير_سكان_فور_وهيتيسباسيس_اند_كومينتس": "quom.tokenizer.preprocessor_tokenizer.scan_for_whitespaces_and_comments",
    "كوم_توكينيزير_توكين_بدء_توكين": "quom.tokenizer.token.StartToken",
    "كوم_توكينيزير_توكين_توكين": "quom.tokenizer.token.Token",
    "كوم_توكينيزير_توكين_نهاية_توكين": "quom.tokenizer.token.EndToken",
    "كوم_توكينيزير_توكين_يمبتي_توكين": "quom.tokenizer.token.EmptyToken",
    "كوم_توكينيزير_توكينيز_خطأ_توكينيز_خطأ": "quom.tokenizer.tokenize_error.TokenizeError",
    "كوم_توكينيزير_رقم_توكينيزير_رقم_توكين": "quom.tokenizer.number_tokenizer.NumberToken",
    "كوم_توكينيزير_رقم_توكينيزير_سكان_فور_رقم": "quom.tokenizer.number_tokenizer.scan_for_number",
    "كوم_توكينيزير_ريمينينج_توكينيزير_ريمينينج_توكين": "quom.tokenizer.remaining_tokenizer.RemainingToken",
    "كوم_توكينيزير_ريمينينج_توكينيزير_سكان_فور_ريمينينج": "quom.tokenizer.remaining_tokenizer.scan_for_remaining",
    "كوم_توكينيزير_ريمينينج_توكينيزير_هل_سيمبول": "quom.tokenizer.remaining_tokenizer.is_symbol",
    "كوم_توكينيزير_كوت_توكينيزير_تشيك_هل_راو_ينكودينج": "quom.tokenizer.quote_tokenizer.check_is_raw_encoding",
    "كوم_توكينيزير_كوت_توكينيزير_داوبل_كوت_توكين": "quom.tokenizer.quote_tokenizer.DoubleQuoteToken",
    "كوم_توكينيزير_كوت_توكينيزير_سكان_فور_كوت": "quom.tokenizer.quote_tokenizer.scan_for_quote",
    "كوم_توكينيزير_كوت_توكينيزير_سكان_فور_كوت_داوبل": "quom.tokenizer.quote_tokenizer.scan_for_quote_double",
    "كوم_توكينيزير_كوت_توكينيزير_سكان_فور_كوت_سينجل": "quom.tokenizer.quote_tokenizer.scan_for_quote_single",
    "كوم_توكينيزير_كوت_توكينيزير_سينجل_كوت_توكين": "quom.tokenizer.quote_tokenizer.SingleQuoteToken",
    "كوم_توكينيزير_كوت_توكينيزير_كوت_توكين": "quom.tokenizer.quote_tokenizer.QuoteToken",
    "كوم_توكينيزير_كومينت_توكينيزير_C_كومينت_توكين": "quom.tokenizer.comment_tokenizer.CCommentToken",
    "كوم_توكينيزير_كومينت_توكينيزير_سكان_فور_كومينت": "quom.tokenizer.comment_tokenizer.scan_for_comment",
    "كوم_توكينيزير_كومينت_توكينيزير_سكان_فور_كومينت_ك_ستيل": "quom.tokenizer.comment_tokenizer.scan_for_comment_c_style",
    "كوم_توكينيزير_كومينت_توكينيزير_سكان_فور_كومينت_كب_ستيل": "quom.tokenizer.comment_tokenizer.scan_for_comment_cpp_style",
    "كوم_توكينيزير_كومينت_توكينيزير_كب_كومينت_توكين": "quom.tokenizer.comment_tokenizer.CppCommentToken",
    "كوم_توكينيزير_كومينت_توكينيزير_كومينت_توكين": "quom.tokenizer.comment_tokenizer.CommentToken",
    "كوم_توكينيزير_مكرر_راو_مكرر": "quom.tokenizer.iterator.RawIterator",
    "كوم_توكينيزير_مكرر_راو_مكرر_التالي": "quom.tokenizer.iterator.RawIterator.next",
    "كوم_توكينيزير_مكرر_راو_مكرر_انسخ": "quom.tokenizer.iterator.RawIterator.copy",
    "كوم_توكينيزير_مكرر_سبان": "quom.tokenizer.iterator.Span",
    "كوم_توكينيزير_مكرر_سطر_وراب_مكرر": "quom.tokenizer.iterator.LineWrapIterator",
    "كوم_توكينيزير_مكرر_مكرر": "quom.tokenizer.iterator.Iterator",
    "كوم_توكينيزير_مكرر_يتيرابل": "quom.tokenizer.iterator.Iterable",
    "كوم_توكينيزير_مكرر_يتيرابل_انسخ": "quom.tokenizer.iterator.Iterable.copy",
    "كوم_توكينيزير_وهيتيسباك_توكينيزير_سكان_فور_وهيتيسباك": "quom.tokenizer.whitespace_tokenizer.scan_for_whitespace",
    "كوم_توكينيزير_وهيتيسباك_توكينيزير_لينيبريك_وهيتيسباك_توكين": "quom.tokenizer.whitespace_tokenizer.LinebreakWhitespaceToken",
    "كوم_توكينيزير_وهيتيسباك_توكينيزير_وهيتيسباك_توكين": "quom.tokenizer.whitespace_tokenizer.WhitespaceToken",
    "كوم_توكينيزير_وهيتيسباك_توكينيزير_وهيتيسباك_وهيتيسباك_توكين": "quom.tokenizer.whitespace_tokenizer.WhitespaceWhitespaceToken",
    "كوم_كوم_جد_توكين": "quom.quom.find_token",
    "كوم_كوم_خطأ_كوم_خطأ": "quom.quom_error.QuomError",
    "كوم_كوم_كوم": "quom.quom.Quom",
    "كوم_كوم_يحتوي_فقط_وهيتيسباك_اند_كومينت_توكينس": "quom.quom.contains_only_whitespace_and_comment_tokens",
}

QUOM_CONSTS = {
    "كوم_توكينيزير_وهيتيسباك_توكينيزير_وهيتيسباك_تشاراكتيرس": "quom.tokenizer.whitespace_tokenizer.WHITESPACE_CHARACTERS",
    "كوم_كوم_كونتينواوس_BREAK_ريتشيد": "quom.quom.CONTINUOUS_BREAK_REACHED",
    "كوم_كوم_كونتينواوس_LINE_BREAK_START": "quom.quom.CONTINUOUS_LINE_BREAK_START",
}

IMPORT_MODULES = ['quom', 'quom.quom', 'quom.quom_error', 'quom.tokenizer.comment_tokenizer', 'quom.tokenizer.iterator', 'quom.tokenizer.number_tokenizer', 'quom.tokenizer.preprocessor_tokenizer', 'quom.tokenizer.quote_tokenizer', 'quom.tokenizer.remaining_tokenizer', 'quom.tokenizer.token', 'quom.tokenizer.tokenize', 'quom.tokenizer.tokenize_error', 'quom.tokenizer.whitespace_tokenizer']
IMPORT_CHECK = r"(?<![\w.])(?:quom)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QUOM_HELP = [
    "# quom - مكتبة quom للغة APL",
]

_QUOM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _quom_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QUOM_CONSTS:
        return QUOM_CONSTS[word]
    if word in QUOM_FUNCS:
        return QUOM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QUOM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QUOM_TOKEN.sub(_quom_replace, text)
