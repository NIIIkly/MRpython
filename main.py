import json

from module15 import (
    t,
    normalize_lang,
    distance_to_origin,
    format_number_comma,
    format_simple,
    point_in_torus,
)

DATA_FILE = "MyData"


def read_data():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)

        x = float(data["x"])
        y = float(data["y"])
        r = float(data["r"])
        R = float(data["R"])
        lang = str(data.get("lang", "uk"))

        return {"x": x, "y": y, "r": r, "R": R, "lang": lang}
    except Exception:
        return None


def write_data(data: dict):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def input_and_save_then_exit():
    x_str, y_str = input(t("prompt_point", "uk")).split()
    r_str = input(t("prompt_r", "uk"))
    R_str = input(t("prompt_R", "uk"))
    lang = input(t("prompt_lang", "uk")).strip()

    data = {
        "x": float(x_str),
        "y": float(y_str),
        "r": float(r_str),
        "R": float(R_str),
        "lang": lang,
    }

    write_data(data)
    print(t("saved", "uk"))


def main():
    data = read_data()

    if not data:
        input_and_save_then_exit()
        return

    lang = normalize_lang(data.get("lang", "uk"))

    x = data["x"]
    y = data["y"]
    r = data["r"]
    R = data["R"]

    print(t("lang_line", lang))
    print(t("point_line", lang).format(x=format_simple(x), y=format_simple(y)))
    print(t("r_line", lang).format(r=format_simple(r)))
    print(t("R_line", lang).format(R=format_simple(R)))
    print()

    d = distance_to_origin(x, y)
    d_str = format_number_comma(d, 2) if lang == "uk" else f"{d:.2f}"

    print(t("dist_line", lang).format(d=d_str))

    inside = point_in_torus(x, y, r, R)

    if inside:
        print(t("inside", lang).format(x=format_simple(x), y=format_simple(y)))
    else:
        print(t("outside", lang).format(x=format_simple(x), y=format_simple(y)))


if __name__ == "__main__":
    main()