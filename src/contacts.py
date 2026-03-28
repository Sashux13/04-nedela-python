# CLI rīks kontaktu pievienošanai, meklēšanai un saglabāšanai JSON failā

# Toolbox darbam ar JSON (lasīt/rakstīt datus failā)
import json

# Toolbox, lai nolasītu komandas no termināļa (sys.argv)
import sys

# Toolbox darbam ar failiem (piemēram, pārbaudīt vai fails eksistē)
import os

# Faila nosaukums, kurā glabāsies kontakti
CONTACTS_FILE = "contacts.json"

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