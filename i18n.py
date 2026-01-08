# Sorani Kurdish (ckb) translations for Money Conversion App
# Translation dictionary for UI text localization

TRANSLATIONS = {
    "app_title": "بەرنامەی گۆڕینی پول",
    "app_subtitle": "گۆڕینی دراوە، بەڕێوەبەری نرخ، و پێگەیاندنی گۆڕینەکانتان.",
    
    # Tabs
    "tab_converter": "🔄 گۆڕینەوە",
    "tab_currencies": "💰 بەڕێوەبەری دراوە",
    "tab_rates": "📊 بەڕێوەبەری نرخ",
    "tab_history": "📜 مێژوو",
    
    # Converter Section
    "converter_title": "گۆڕکاری دراوە",
    "from_currency": "لە دراوەی",
    "to_currency": "بۆ دراوەی",
    "swap_button": "🔄 جێگەبۆری",
    "amount": "بڕی پول",
    "convert_button": "گۆڕین",
    "conversion_success": "✅ گۆڕینەوە سەرکەوتوو بوو!",
    "conversion_rate": "نرخی گۆڕینەوە",
    "converted_amount": "بڕی گۆڕابوو",
    
    # Currency Management Section
    "currencies_title": "بەڕێوەبەری دراوە",
    "current_currencies": "**دراوە بوونیەکان:**",
    "currency_code": "کۆدی دراوە",
    "currency_name": "ناوی دراوە",
    "currency_symbol": "نیشانەی دراوە (بەختیار)",
    "add_currency_section": "**زیادکردنی دراوەی نوێ:**",
    "add_currency_button": "زیادکردنی دراوە",
    "edit_currency_section": "**دەستکاریکردنی دراوەی هەبوو:**",
    "select_currency_edit": "دراوەی هەڵبژێرە بۆ دەستکاری",
    "new_currency_code": "کۆدی نوێی دراوە",
    "new_currency_name": "ناوی نوێی دراوە",
    "new_symbol": "نیشانەی نوێ",
    "update_currency_button": "نوێکردنی دراوە",
    "remove_currency_section": "**بەسڕینەوەی دراوە:**",
    "select_currency_remove": "دراوەی هەڵبژێرە بۆ بەسڕینەوە",
    "remove_currency_button": "بەسڕینەوەی دراوە",
    
    # Rates Management Section
    "rates_title": "بەڕێوەبەری نرخی گۆڕینەوە",
    "current_rates": "**نرخی گۆڕینەوەی ئێستا:**",
    "set_rate_section": "**ڕێکخستنی/نوێکردنی نرخی گۆڕینەوە:**",
    "from_currency_rate": "لە دراوەی",
    "to_currency_rate": "بۆ دراوەی",
    "conversion_rate_input": "نرخی گۆڕینەوە",
    "set_rate_button": "ڕێکخستنی نرخ",
    
    # History Section
    "history_title": "مێژووی گۆڕینەوە",
    "history_time": "کات",
    "history_from": "لە",
    "history_to": "بۆ",
    "history_rate": "نرخ",
    "clear_history_button": "پاکسازیی مێژوو",
    "no_history": "📭 هێشتا مێژوویی گۆڕینەوە نیە. دەست پێ بکە بە گۆڕینی دراوە.",
    
    # Validation Messages
    "success_currency_added": "✅ دراوەی '{code}' بە سەرکەوتوویی زیاد کرا.",
    "success_currency_updated": "✅ دراوە بە سەرکەوتوویی نوێ کرا.",
    "success_currency_removed": "✅ دراوەی '{code}' بە سەرکەوتوویی سڕای.",
    "success_rate_set": "✅ نرخی {from_code} → {to_code} بۆ {rate:.6f} ڕێکخرا.",
    
    "error_currency_required": "کۆدی دراوە و ناوی دراوە پێویستن.",
    "error_code_length": "کۆدی دراوە دەبێت 3 پیت یان کمتر بێت.",
    "error_code_exists": "کۆدی دراوە '{code}' بە هێندە پیشتر هەیە.",
    "error_currency_not_found": "دراوە نەدۆزرایەوە.",
    "error_code_invalid": "کۆدی دراوە '{code}' پیدا نەکراوە.",
    "error_target_not_found": "دراوەی مەبەستی '{to_code}' پیدا نەکراوە.",
    "error_rate_positive": "نرخی گۆڕینەوە دەبێت ژمارەیەکی مثبت بێت.",
    "error_amount_positive": "بڕی پول دەبێت ژمارەیەکی مثبت بێت.",
    "error_rate_not_found": "هیچ نرخی گۆڕینەوە بۆ {from_code} → {to_code} نەدۆزرایەوە.",
    "error_source_not_found": "دراوەی سەرچاوە '{from_code}' پیدا نەکراوە.",
    
    # Table Headers
    "table_code": "کۆد",
    "table_name": "ناو",
    "table_symbol": "نیشانە",
    "table_from": "لە",
    "table_to": "بۆ",
    "table_rate": "نرخ",
    
    # Messages
    "currency_code_example": "بۆ نموونە، CHF",
    "currency_name_example": "بۆ نموونە، فرانکی سویسری",
    "symbol_example": "بۆ نموونە، CHF",
}


def get_text(key: str, **kwargs) -> str:
    """
    Get translated text from the translations dictionary.
    
    Args:
        key: The translation key
        **kwargs: Format string arguments
        
    Returns:
        Translated text, with optional formatting applied
    """
    text = TRANSLATIONS.get(key, key)
    if kwargs:
        try:
            return text.format(**kwargs)
        except (KeyError, ValueError):
            return text
    return text


def t(key: str, **kwargs) -> str:
    """Shorthand for get_text()"""
    return get_text(key, **kwargs)
