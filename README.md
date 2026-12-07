# مكتبة quom للغة APL

مكتبة quom للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `quom`.

## التثبيت

```
عمار مكتبة تحميل quom
```

أو من داخل مشروعك:

```apl
استورد quom
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `quom`، فلازم تكون متسطبة:

```
pip install quom
```

## الكلمات اللي بتضيفها

**55 عنصراً عربياً** (الدوال: 52، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كوم_توكينيزير_بريبروسيسور_توكينيزير_بريبروسيسور_براجما_توكين` | `quom.tokenizer.preprocessor_tokenizer.PreprocessorPragmaToken` | دالة |
| `كوم_توكينيزير_بريبروسيسور_توكينيزير_بريبروسيسور_براجما_ونك_توكين` | `quom.tokenizer.preprocessor_tokenizer.PreprocessorPragmaOnceToken` | دالة |
| `كوم_توكينيزير_بريبروسيسور_توكينيزير_بريبروسيسور_تضمين_توكين` | `quom.tokenizer.preprocessor_tokenizer.PreprocessorIncludeToken` | دالة |
| `كوم_توكينيزير_بريبروسيسور_توكينيزير_بريبروسيسور_توكين` | `quom.tokenizer.preprocessor_tokenizer.PreprocessorToken` | دالة |
| `كوم_توكينيزير_بريبروسيسور_توكينيزير_بريبروسيسور_ديفين_توكين` | `quom.tokenizer.preprocessor_tokenizer.PreprocessorDefineToken` | دالة |
| `كوم_توكينيزير_بريبروسيسور_توكينيزير_بريبروسيسور_نهاية_يف_توكين` | `quom.tokenizer.preprocessor_tokenizer.PreprocessorEndIfToken` | دالة |
| `كوم_توكينيزير_بريبروسيسور_توكينيزير_بريبروسيسور_ونكنون_تضمين_توكين` | `quom.tokenizer.preprocessor_tokenizer.PreprocessorUnknownIncludeToken` | دالة |
| `كوم_توكينيزير_بريبروسيسور_توكينيزير_بريبروسيسور_يف_نوت_ديفينيد_توكين` | `quom.tokenizer.preprocessor_tokenizer.PreprocessorIfNotDefinedToken` | دالة |
| `كوم_توكينيزير_بريبروسيسور_توكينيزير_سكان_فور_بريبروسيسور` | `quom.tokenizer.preprocessor_tokenizer.scan_for_preprocessor` | دالة |
| `كوم_توكينيزير_بريبروسيسور_توكينيزير_سكان_فور_بريبروسيسور_براجما` | `quom.tokenizer.preprocessor_tokenizer.scan_for_preprocessor_pragma` | دالة |
| `كوم_توكينيزير_بريبروسيسور_توكينيزير_سكان_فور_بريبروسيسور_تضمين` | `quom.tokenizer.preprocessor_tokenizer.scan_for_preprocessor_include` | دالة |
| `كوم_توكينيزير_بريبروسيسور_توكينيزير_سكان_فور_سطر_نهاية` | `quom.tokenizer.preprocessor_tokenizer.scan_for_line_end` | دالة |
| `كوم_توكينيزير_بريبروسيسور_توكينيزير_سكان_فور_وهيتيسباسيس_اند_كومينتس` | `quom.tokenizer.preprocessor_tokenizer.scan_for_whitespaces_and_comments` | دالة |
| `كوم_توكينيزير_توكين_بدء_توكين` | `quom.tokenizer.token.StartToken` | دالة |
| `كوم_توكينيزير_توكين_توكين` | `quom.tokenizer.token.Token` | دالة |
| `كوم_توكينيزير_توكين_نهاية_توكين` | `quom.tokenizer.token.EndToken` | دالة |
| `كوم_توكينيزير_توكين_يمبتي_توكين` | `quom.tokenizer.token.EmptyToken` | دالة |
| `كوم_توكينيزير_توكينيز_خطأ_توكينيز_خطأ` | `quom.tokenizer.tokenize_error.TokenizeError` | دالة |
| `كوم_توكينيزير_رقم_توكينيزير_رقم_توكين` | `quom.tokenizer.number_tokenizer.NumberToken` | دالة |
| `كوم_توكينيزير_رقم_توكينيزير_سكان_فور_رقم` | `quom.tokenizer.number_tokenizer.scan_for_number` | دالة |
| `كوم_توكينيزير_ريمينينج_توكينيزير_ريمينينج_توكين` | `quom.tokenizer.remaining_tokenizer.RemainingToken` | دالة |
| `كوم_توكينيزير_ريمينينج_توكينيزير_سكان_فور_ريمينينج` | `quom.tokenizer.remaining_tokenizer.scan_for_remaining` | دالة |
| `كوم_توكينيزير_ريمينينج_توكينيزير_هل_سيمبول` | `quom.tokenizer.remaining_tokenizer.is_symbol` | دالة |
| `كوم_توكينيزير_كوت_توكينيزير_تشيك_هل_راو_ينكودينج` | `quom.tokenizer.quote_tokenizer.check_is_raw_encoding` | دالة |
| `كوم_توكينيزير_كوت_توكينيزير_داوبل_كوت_توكين` | `quom.tokenizer.quote_tokenizer.DoubleQuoteToken` | دالة |
| `كوم_توكينيزير_كوت_توكينيزير_سكان_فور_كوت` | `quom.tokenizer.quote_tokenizer.scan_for_quote` | دالة |
| `كوم_توكينيزير_كوت_توكينيزير_سكان_فور_كوت_داوبل` | `quom.tokenizer.quote_tokenizer.scan_for_quote_double` | دالة |
| `كوم_توكينيزير_كوت_توكينيزير_سكان_فور_كوت_سينجل` | `quom.tokenizer.quote_tokenizer.scan_for_quote_single` | دالة |
| `كوم_توكينيزير_كوت_توكينيزير_سينجل_كوت_توكين` | `quom.tokenizer.quote_tokenizer.SingleQuoteToken` | دالة |
| `كوم_توكينيزير_كوت_توكينيزير_كوت_توكين` | `quom.tokenizer.quote_tokenizer.QuoteToken` | دالة |
| `كوم_توكينيزير_كومينت_توكينيزير_C_كومينت_توكين` | `quom.tokenizer.comment_tokenizer.CCommentToken` | دالة |
| `كوم_توكينيزير_كومينت_توكينيزير_سكان_فور_كومينت` | `quom.tokenizer.comment_tokenizer.scan_for_comment` | دالة |
| `كوم_توكينيزير_كومينت_توكينيزير_سكان_فور_كومينت_ك_ستيل` | `quom.tokenizer.comment_tokenizer.scan_for_comment_c_style` | دالة |
| `كوم_توكينيزير_كومينت_توكينيزير_سكان_فور_كومينت_كب_ستيل` | `quom.tokenizer.comment_tokenizer.scan_for_comment_cpp_style` | دالة |
| `كوم_توكينيزير_كومينت_توكينيزير_كب_كومينت_توكين` | `quom.tokenizer.comment_tokenizer.CppCommentToken` | دالة |
| `كوم_توكينيزير_كومينت_توكينيزير_كومينت_توكين` | `quom.tokenizer.comment_tokenizer.CommentToken` | دالة |
| `كوم_توكينيزير_مكرر_راو_مكرر` | `quom.tokenizer.iterator.RawIterator` | دالة |
| `كوم_توكينيزير_مكرر_راو_مكرر_التالي` | `quom.tokenizer.iterator.RawIterator.next` | دالة |
| `كوم_توكينيزير_مكرر_راو_مكرر_انسخ` | `quom.tokenizer.iterator.RawIterator.copy` | دالة |
| `كوم_توكينيزير_مكرر_سبان` | `quom.tokenizer.iterator.Span` | دالة |
| `كوم_توكينيزير_مكرر_سطر_وراب_مكرر` | `quom.tokenizer.iterator.LineWrapIterator` | دالة |
| `كوم_توكينيزير_مكرر_مكرر` | `quom.tokenizer.iterator.Iterator` | دالة |
| `كوم_توكينيزير_مكرر_يتيرابل` | `quom.tokenizer.iterator.Iterable` | دالة |
| `كوم_توكينيزير_مكرر_يتيرابل_انسخ` | `quom.tokenizer.iterator.Iterable.copy` | دالة |
| `كوم_توكينيزير_وهيتيسباك_توكينيزير_سكان_فور_وهيتيسباك` | `quom.tokenizer.whitespace_tokenizer.scan_for_whitespace` | دالة |
| `كوم_توكينيزير_وهيتيسباك_توكينيزير_لينيبريك_وهيتيسباك_توكين` | `quom.tokenizer.whitespace_tokenizer.LinebreakWhitespaceToken` | دالة |
| `كوم_توكينيزير_وهيتيسباك_توكينيزير_وهيتيسباك_توكين` | `quom.tokenizer.whitespace_tokenizer.WhitespaceToken` | دالة |
| `كوم_توكينيزير_وهيتيسباك_توكينيزير_وهيتيسباك_وهيتيسباك_توكين` | `quom.tokenizer.whitespace_tokenizer.WhitespaceWhitespaceToken` | دالة |
| `كوم_كوم_جد_توكين` | `quom.quom.find_token` | دالة |
| `كوم_كوم_خطأ_كوم_خطأ` | `quom.quom_error.QuomError` | دالة |
| `كوم_كوم_كوم` | `quom.quom.Quom` | دالة |
| `كوم_كوم_يحتوي_فقط_وهيتيسباك_اند_كومينت_توكينس` | `quom.quom.contains_only_whitespace_and_comment_tokens` | دالة |
| `كوم_توكينيزير_وهيتيسباك_توكينيزير_وهيتيسباك_تشاراكتيرس` | `quom.tokenizer.whitespace_tokenizer.WHITESPACE_CHARACTERS` | ثابت |
| `كوم_كوم_كونتينواوس_BREAK_ريتشيد` | `quom.quom.CONTINUOUS_BREAK_REACHED` | ثابت |
| `كوم_كوم_كونتينواوس_LINE_BREAK_START` | `quom.quom.CONTINUOUS_LINE_BREAK_START` | ثابت |
