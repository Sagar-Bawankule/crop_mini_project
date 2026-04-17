"""
Stub translation service for basic operation
"""

class TranslationService:
    def translate_text(self, text, source_lang, target_lang):
        # Return text as-is (no translation)
        return text
    
    def get_supported_languages(self):
        return [{"code": "en", "name": "English"}]

def get_translation_service():
    return TranslationService()
