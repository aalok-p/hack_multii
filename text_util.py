import re
import unicodedata

TOKEN_RE = re.compile(r"[a-z0-9]+")
def whitespaces(text:str)->str:
    return re.sub(r"\s+", " ", text or "").strip()

def to_ascii(text: str) -> str:
    normalized = unicodedata.normalize("NFKD", text or "")
    return normalized.encode("ascii", "ignore").decode("ascii")


def clean_text(text: str) -> str:
    text = to_ascii(text).lower()
    text = whitespaces(text)
    return text


def tokenize(text: str) -> list[str]:
    cleaned = clean_text(text)
    return TOKEN_RE.findall(cleaned)