import math

TRANSLATIONS = {
    "uk": {
        "lang_name": "Українська",
        "lang_line": "Мова: Українська",

        "prompt_point": "Введіть координати точки А(x,y): ",
        "prompt_r": "Введіть радіус першого кола r: ",
        "prompt_R": "Введіть радіус другого кола R: ",
        "prompt_lang": "Введіть мову інтерфейсу: ",
        "saved": "Дані збережено в файл MyData",

        "point_line": "Координати точки А(x,y): {x} {y}",
        "r_line": "Радіус першого кола r: {r}",
        "R_line": "Радіус другого кола R: {R}",
        "dist_line": "Відстань до точки A: {d}",

        "inside": "Точка A({x}, {y}) знаходиться всередині тора.",
        "outside": "Точка A({x}, {y}) не знаходиться всередині тора.",
    },
    "en": {
        "lang_name": "English",
        "lang_line": "Language: English",

        "prompt_point": "Enter coordinates of point A(x,y): ",
        "prompt_r": "Enter radius of first circle r: ",
        "prompt_R": "Enter radius of second circle R: ",
        "prompt_lang": "Enter interface language: ",
        "saved": "Data saved to file MyData",

        "point_line": "Coordinates of point A(x,y): {x} {y}",
        "r_line": "Radius of first circle r: {r}",
        "R_line": "Radius of second circle R: {R}",
        "dist_line": "Distance to point A: {d}",

        "inside": "Point A({x}, {y}) is inside the torus area.",
        "outside": "Point A({x}, {y}) is not inside the torus area.",
    },
}


def normalize_lang(code: str) -> str:
    code = (code or "").strip().lower()
    return code if code in TRANSLATIONS else "uk"


def t(key: str, lang: str) -> str:
    lang = normalize_lang(lang)
    return TRANSLATIONS[lang].get(key, TRANSLATIONS["uk"].get(key, key))


def distance_to_origin(x: float, y: float) -> float:
    return math.sqrt(x * x + y * y)


def format_number_comma(value: float, decimals: int = 2) -> str:
    s = f"{value:.{decimals}f}"
    return s.replace(".", ",")


def format_simple(value):
    try:
        v = float(value)
        if v.is_integer():
            return str(int(v))
        return str(v)
    except Exception:
        return str(value)


def point_in_torus(x: float, y: float, r: float, R: float) -> bool:
    d = distance_to_origin(x, y)
    inner = min(r, R)
    outer = max(r, R)
    return inner <= d <= outer