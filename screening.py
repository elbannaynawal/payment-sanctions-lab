import unicodedata

def normalise_name(text):
    text = unicodedata.normalize("NFC", text)
    return " ".join(text.split()).casefold()

print(normalise_name(""))