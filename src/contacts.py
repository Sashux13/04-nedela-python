# ======================
# Programmas lietošana
# ======================

# Komandu piemēri:

# python contacts.py add "Anna Bērziņa" "+371 26123456"
# python contacts.py add "Jānis Kalniņš" "+371 29876543"

# python contacts.py list

# python contacts.py search Anna
# python contacts.py search ber

# Apraksts:
# - add    → pievieno jaunu kontaktu
# - list   → parāda visus kontaktus
# - search → meklē kontaktus pēc vārda

# Dati tiek saglabāti failā: contacts.json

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

# ======================
# Teksta normalizācija
# ======================

def normalize(text):
    # definē funkciju, kas "vienkāršo" tekstu (noņem garumzīmes un mīkstinājumus)

    replacements = {
        # vārdnīca (dict), kas nosaka, kā aizvietot latviešu burtus
        "ā": "a", "ē": "e", "ī": "i", "ū": "u",
        "č": "c", "š": "s", "ž": "z", "ģ": "g", "ķ": "k", "ļ": "l", "ņ": "n"
    }

    text = text.lower()
    # pārvērš visu tekstu par mazajiem burtiem
    # piemēram: "Jānis" → "jānis"

    for latvian, simple in replacements.items():
        # iziet cauri katram vārdnīcas pārim:
        # latvian = "ā", simple = "a" utt.

        text = text.replace(latvian, simple)
        # aizvieto visus konkrētā burta gadījumus tekstā
        # piemēram: "jānis" → "janis"

    return text
    # atgriež jau pārveidoto (normalizēto) tekstu

# Programmas izpildes sākums — nolasa komandu un izpilda attiecīgo darbību

if __name__ == "__main__":
    # pārbauda: vai lietotājs vispār ievadīja komandu
    if len(sys.argv) < 2:
        print("Nav ievadīta komanda")
        sys.exit()

    command = sys.argv[1]
    # paņem 2. argumentu — komandu (piemēram, add)

    if command == "add":
        # pārbauda: vai add komandai ir pietiekami argumentu
        if len(sys.argv) < 4:
            print("Lietošana: add <vārds> <telefons>")
            sys.exit()

        name = sys.argv[2]
        # paņem 3. argumentu (vārdu)

        phone = sys.argv[3]
        # paņem 4. argumentu (telefona numuru)

        contacts = load_contacts()
        # ielādē visus esošos kontaktus no faila

        new_contact = {
            "name": name,
            "phone": phone
        }
        # izveido jaunu kontaktu kā dictionary (vārds + telefons)

        contacts.append(new_contact)
        # pievieno jauno kontaktu sarakstam

        save_contacts(contacts)
        # saglabā visu sarakstu atpakaļ JSON failā

        print(f"Pievienots: {name} ({phone})")
        # izdrukā apstiprinājumu lietotājam

# ======================
# Kontaktu attēlošana (list)
# ======================

    elif command == "list":
        # pārbauda: vai lietotājs ievadīja komandu "list"

        contacts = load_contacts()
        # ielādē visus kontaktus no JSON faila

        for contact in contacts:
            # iziet cauri katram kontaktam sarakstā

            print(f"Vārds: {contact['name']}, Telefons: {contact['phone']}")
            # izdrukā katru kontaktu

    # ======================
    # Kontaktu meklēšana (search)
    # ======================

    elif command == "search":
        # pārbauda: vai lietotājs ievadīja komandu "search"

        if len(sys.argv) < 3:
            # pārbauda: vai ir ievadīts meklējamais teksts

            print("Lietošana: search <teksts>")
            # izdrukā pareizo lietošanas piemēru

            sys.exit()
            # pārtrauc programmas izpildi

        search_term = sys.argv[2]
        # paņem meklējamo tekstu

        contacts = load_contacts()
        # ielādē visus kontaktus

        found = []
        # izveido tukšu sarakstu, kurā glabāsim atrastos kontaktus

        for contact in contacts:
            # iziet cauri katram kontaktam

            if normalize(search_term) in normalize(contact["name"]):
                # pārbauda: vai meklējamais teksts ir kontaktā

                found.append(contact)
                # ja atbilst → pievieno sarakstam "found"

        # ======================
        # Rezultātu izvadīšana
        # ======================

        if len(found) == 0:
            # ja saraksts ir tukšs (nekas nav atrasts)

            print("Kontakti netika atrasti")
            # izdrukā ziņu lietotājam

        elif len(found) == 1:
            # ja atrasts tieši viens kontakts

            print("Atrasts 1 kontakts:")
            # izdrukā virsrakstu

            print(f"Vārds: {found[0]['name']}, Telefons: {found[0]['phone']}")
            # izdrukā vienīgo kontaktu (pirmais elements sarakstā)

        else:
            # ja atrasti vairāki kontakti

            print(f"Atrasti {len(found)} kontakti:")
            # izdrukā cik kopā atrasti

            for contact in found:
                # iziet cauri atrastajiem kontaktiem

                print(f"Vārds: {contact['name']}, Telefons: {contact['phone']}")
                # izdrukā katru
    else:
        print("Nezināma komanda")