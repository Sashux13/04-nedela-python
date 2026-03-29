# ======================
# Imports
# ======================

# Toolbox darbam ar JSON (lasīt/rakstīt datus failā)
import json

# Toolbox darbam ar failiem (piemēram, pārbaudīt vai fails eksistē)
import os


# ======================
# Konstante
# ======================

# Faila nosaukums, kurā glabāsies iepirkumu saraksts
SHOPPING_FILE = "shopping.json"

# ======================
# Datu ielāde (read)
# ======================

def load_list():
    # definē funkciju, kas ielādē iepirkumu sarakstu no JSON faila

    if not os.path.exists(SHOPPING_FILE):
        # pārbauda: vai fails "shopping.json" eksistē

        return []
        # ja fails neeksistē → atgriež tukšu sarakstu (nav produktu)

    with open(SHOPPING_FILE, "r", encoding="utf-8") as f:
        # atver failu lasīšanai ("r" = read režīms)
        # encoding="utf-8" ļauj strādāt ar latviešu burtiem
        # "as f" → failu saucam par f

        return json.load(f)
        # nolasa JSON failu un pārvērš to Python datu struktūrā (list/dict)
        # šajā gadījumā tas būs saraksts ar produktiem

# ======================
# Datu saglabāšana (write)
# ======================

def save_list(items):
    # definē funkciju, kas saglabā produktu sarakstu JSON failā
    # items = saraksts ar produktiem (list[dict])

    with open(SHOPPING_FILE, "w", encoding="utf-8") as f:
        # atver failu rakstīšanai ("w" = write režīms)
        # ja fails neeksistē → tas tiks izveidots
        # ja eksistē → tas tiks pārrakstīts
        # encoding="utf-8" ļauj izmantot latviešu burtus
        # "as f" → failu saucam par f

        json.dump(items, f, indent=2, ensure_ascii=False)
        # saglabā produktu sarakstu JSON formātā failā
        # items → dati, ko saglabāt
        # f → fails, kur saglabāt
        # indent=2 → skaistāks, salasāms formāts
        # ensure_ascii=False → saglabā latviešu burtus pareizi

# ======================
# Cenu datubāze (prices.json)
# ======================

# Faila nosaukums, kurā glabāsies produktu cenas
PRICES_FILE = "prices.json"


def load_prices():
    # definē funkciju, kas ielādē cenu datubāzi no JSON faila

    if not os.path.exists(PRICES_FILE):
        # pārbauda: vai fails "prices.json" eksistē?

        return {}
        # ja fails neeksistē → atgriež tukšu vārdnīcu

    with open(PRICES_FILE, "r", encoding="utf-8") as f:
        # atver failu lasīšanai

        return json.load(f)
        # nolasa cenas no JSON faila un atgriež kā vārdnīcu


def save_prices(prices):
    # definē funkciju, kas saglabā cenu vārdnīcu JSON failā
    # prices = dict ar produktu nosaukumiem un cenām

    with open(PRICES_FILE, "w", encoding="utf-8") as f:
        # atver failu rakstīšanai

        json.dump(prices, f, indent=2, ensure_ascii=False)
        # saglabā cenu vārdnīcu JSON formātā


def get_price(name):
    # atgriež produkta cenu vai None, ja cena nav atrasta

    prices = load_prices()
    # ielādē visu cenu datubāzi

    return prices.get(name)
    # mēģina atrast cenu pēc produkta nosaukuma


def set_price(name, price):
    # saglabā vai atjaunina produkta cenu datubāzē

    prices = load_prices()
    # ielādē esošās cenas

    prices[name] = price
    # saglabā vai atjaunina konkrētā produkta cenu

    save_prices(prices)
    # saglabā atjaunoto cenu datubāzi