import re

BASIC_STOPWORDS = {"is","or","and","are","the","with","for","to","in","on"}

def preprocess_text(text:str,remove_stopwords:bool = False )->str:
    if not text:
        return ""
    text = text.lower()

    text = re.sub(r"[^a-z0-9\s]"," ",text)

    text = re.sub(r"\s+"," ",text).strip()

    if remove_stopwords:
        words = text.split()
        words = [w for w in words if w not in BASIC_STOPWORDS]
        text = " ".join(words)

    return text    
