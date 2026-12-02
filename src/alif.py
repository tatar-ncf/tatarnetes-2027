"""Cyrillic Tatar -> Latin (Yañalif/Zamanälif) and Arabic script (Yaña imlâ).

A Python port of the substitution rules in tatarnetes/lib/alif.sh
(cyrl_to_latin, cyrl_to_arab), kept in the same order so both produce the same
output. tests/test_alif.sh compares the two when the sibling repo is present.
"""

import re

_LATIN = [
    ("Къ", "Q"), ("къ", "q"), ("Гъ", "Ğ"), ("гъ", "ğ"),
    ("Я", "Ya"), ("я", "ya"), ("Ю", "Yu"), ("ю", "yu"), ("Ё", "Yo"), ("ё", "yo"),
    ("Щ", "Şç"), ("щ", "şç"), ("Ц", "Ts"), ("ц", "ts"),
]
_LATIN_SINGLE = dict(zip(
    "АаӘәБбВвГгДдЕеЖжҖҗЗзИиЙйКкЛлМмНнҢңОоӨөПпРрСсТтУуҮүФфХхҺһЧчШшЫыЭэ",
    ["A", "a", "Ä", "ä", "B", "b", "W", "w", "G", "g", "D", "d", "E", "e",
     "J", "j", "C", "c", "Z", "z", "İ", "i", "Y", "y", "K", "k", "L", "l",
     "M", "m", "N", "n", "Ñ", "ñ", "O", "o", "Ö", "ö", "P", "p", "R", "r",
     "S", "s", "T", "t", "U", "u", "Ü", "ü", "F", "f", "X", "x", "H", "h",
     "Ç", "ç", "Ş", "ş", "I", "ı", "E", "e"]))
_DROP = set("ЪъЬь")

_ARAB = [
    ("Къ", "ق"), ("къ", "ق"), ("Гъ", "غ"), ("гъ", "غ"),
    ("я", "یا"), ("Я", "یا"), ("ю", "یو"), ("Ю", "یو"), ("ё", "یو"), ("Ё", "یو"),
    ("щ", "شچ"), ("Щ", "شچ"), ("ц", "تس"), ("Ц", "تس"),
]
_ARAB_SINGLE = {}
for pair in ("аا Аا әە Әە бب Бب вو Вو гگ Гگ дد Дد еې Еې жژ Жژ җج Җج зز Зز "
             "иی Иی йی Йی кك Кك лل Лل мم Мم нن Нن ңڭ Ңڭ оۇ Оۇ өۆ Өۆ пپ Пپ "
             "рر Рر сس Сس тت Тت уو Уو үۈ Үۈ фف Фف хخ Хخ һھ Һھ чچ Чچ шش Шش "
             "ыى Ыى эې Эې").split():
    _ARAB_SINGLE[pair[0]] = pair[1]
_VOWEL_START = re.compile(r"^[аәоөуүыиэеяюёАӘОӨУҮЫИЭЕЯЮЁ]")


def _apply(text, multi, single):
    for a, b in multi:
        text = text.replace(a, b)
    return "".join("" if ch in _DROP else single.get(ch, ch) for ch in text)


def to_latin(text):
    return _apply(text, _LATIN, _LATIN_SINGLE)


def to_arab(text):
    words = ["ئ" + w if _VOWEL_START.match(w) else w for w in text.split(" ")]
    return _apply(" ".join(words), _ARAB, _ARAB_SINGLE)


if __name__ == "__main__":
    import sys
    mode = sys.argv[1] if len(sys.argv) > 1 else "latin"
    for line in sys.stdin:
        line = line.rstrip("\n")
        print(to_arab(line) if mode == "arab" else to_latin(line))
