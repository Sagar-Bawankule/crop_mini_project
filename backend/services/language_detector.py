"""
Stub language detector for basic operation
"""

class LanguageDetector:
    def detect_language(self, text):
        # Return English with high confidence
        return ("en", 0.99)
    
    def get_language_name(self, code):
        return "English"

def get_language_detector():
    return LanguageDetector()
