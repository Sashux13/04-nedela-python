# ======================
# Aprēķinu funkcijas (utils)
# ======================

# Šajā failā atrodas palīgfunkcijas aprēķiniem
# Šīs funkcijas NEIZVADA datus (nav print), bet tikai aprēķina un atgriež rezultātu


def calc_line_total(item):
    # definē funkciju, kas aprēķina viena produkta kopējo cenu

    return item["price"] * item["quantity"]
    # reizinām cenu ar daudzumu (piemēram: 1.20 * 3 = 3.60)


def calc_grand_total(items):
    # definē funkciju, kas aprēķina visu produktu kopējo summu

    total = 0
    # izveido mainīgo, kurā krāsim kopējo summu

    for item in items:
        # iziet cauri katram produktam sarakstā

        total += calc_line_total(item)
        # pieskaita katra produkta kopējo cenu (izmantojam jau gatavu funkciju)

    return total
    # atgriež visu produktu kopējo summu


def count_units(items):
    # definē funkciju, kas saskaita visu produktu kopējo daudzumu

    total_units = 0
    # izveido mainīgo vienību skaitam

    for item in items:
        # iziet cauri katram produktam

        total_units += item["quantity"]
        # pieskaita katra produkta daudzumu

    return total_units
    # atgriež kopējo vienību skaitu