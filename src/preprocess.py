import re, spacy, unicodedata
nlp = spacy.load("en_core_web_sm", disable=["parser","ner"])  # keep lemmatizer

STOP = nlp.Defaults.stop_words

def clean(text: str) -> str:
    text = unicodedata.normalize("NFKC", text)
    text = re.sub(r"\s+", " ", text).strip()
    doc = nlp(text.lower())
    tokens = [
        tok.lemma_ for tok in doc
        if tok.is_alpha and tok.lemma_ not in STOP
    ]
    return " ".join(tokens)
