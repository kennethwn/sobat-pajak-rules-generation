import re

class TextCleaner:
    def clean(self, text: str) -> str:
        if len(text) <= 0:
            return text
        
        text = re.sub(r'\n+', '\n', text)
        text = re.sub(r'\s+', ' ', text)
        return text.strip()