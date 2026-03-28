# CLI rīks kontaktu pievienošanai, meklēšanai un saglabāšanai JSON failā

# Toolbox darbam ar JSON (lasīt/rakstīt datus failā)
import json

# Toolbox, lai nolasītu komandas no termināļa (sys.argv)
import sys

# Toolbox darbam ar failiem (piemēram, pārbaudīt vai fails eksistē)
import os

# Faila nosaukums, kurā glabāsies kontakti
CONTACTS_FILE = "contacts.json"

# ======================
# Datu ielāde (read)
# ======================

def load_contacts():  
    # definē funkciju, kas ielādēs kontaktus no faila

    if not os.path.exists(CONTACTS_FILE):  
        # pārbauda: vai fails "contacts.json" eksistē?

        return []  
        # ja fails neeksistē → atgriež tukšu sarakstu (nav kontaktu)

    with open(CONTACTS_FILE, "r", encoding="utf-8") as f:  
        # atver failu lasīšanai ("r" = read režīms)
        # encoding="utf-8" ļauj strādāt ar latviešu burtiem
        # "as f" → failu sauksim par f

        return json.load(f)  
        # nolasa JSON failu un pārvērš to Python datu struktūrā (list/dict)
        # atgriež šo rezultātu

# ======================
# Datu saglabāšana (write)
# ======================

def save_contacts(contacts):
    # definē funkciju, kas saglabā kontaktu sarakstu failā
    # contacts = saraksts ar kontaktiem (list[dict])

    with open(CONTACTS_FILE, "w", encoding="utf-8") as f:
        # atver failu rakstīšanai ("w" = write režīms)
        # ja fails neeksistē → tas tiks izveidots
        # ja eksistē → tas tiks pārrakstīts
        # encoding="utf-8" ļauj izmantot latviešu burtus
        # "as f" → failu sauksim par f

        json.dump(contacts, f, indent=2, ensure_ascii=False)
        # saglabā kontaktu sarakstu JSON formātā failā
        # contacts → dati, ko saglabāt
        # f → fails, kur saglabāt
        # indent=2 → skaistāks, salasāms formāts
        # ensure_ascii=False → saglabā latviešu burtus pareizi
