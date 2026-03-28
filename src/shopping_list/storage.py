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