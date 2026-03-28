# ======================
# Imports
# ======================

# Toolbox darbam ar komandrindas argumentiem (sys.argv)
import sys

# Importējam funkcijas no storage.py (datu ielāde un saglabāšana)
from storage import load_list, save_list


# ======================
# Programmas sākums (CLI)
# ======================

if __name__ == "__main__":
    # pārbauda: vai lietotājs ievadīja komandu

    if len(sys.argv) < 2:
        # ja nav ievadīta komanda (piemēram, tikai "python shop.py")

        print("Nav ievadīta komanda")
        # izdrukā kļūdas paziņojumu

        sys.exit()
        # pārtrauc programmu

    command = sys.argv[1]
    # paņem 2. argumentu — komandu (piemēram: add, list, total, clear)

# ======================
# Produkta pievienošana (add)
# ======================

    if command == "add":
        # pārbauda: vai komanda ir "add"

        if len(sys.argv) < 4:
            # pārbauda: vai pietiek argumentu (nosaukums + cena)

            print("Lietošana: add <nosaukums> <cena>")
            # parāda pareizo lietošanu

            sys.exit()
            # pārtrauc programmu

        name = sys.argv[2]
        # paņem produkta nosaukumu

        try:
            # mēģina pārvērst ievadīto cenu par skaitli

            price = float(sys.argv[3].replace(",", "."))
            # paņem cenu un pārvērš par skaitli (float)

        except ValueError:
            # ja ievadītā cena nav derīgs skaitlis

            print("Cena nav derīgs skaitlis")
            # izdrukā kļūdas paziņojumu

            sys.exit()
            # pārtrauc programmu

        items = load_list()
        # ielādē esošo iepirkumu sarakstu no faila

        new_item = {
            "name": name,
            "price": price
        }
        # izveido jaunu produktu kā dictionary

        items.append(new_item)
        # pievieno produktu sarakstam

        save_list(items)
        # saglabā visu sarakstu JSON failā

        print(f"Pievienots: {name} ({price:.2f} EUR)")
        # izdrukā apstiprinājumu lietotājam

# ======================
# Saraksta attēlošana (list)
# ======================

    elif command == "list":
        # pārbauda: vai komanda ir "list"

        items = load_list()
        # ielādē visus produktus

        print("Iepirkumu saraksts:")
        # izdrukā virsrakstu

        for item in items:
            # iziet cauri katram produktam

            print(f"{item['name']} — {item['price']:.2f} EUR")
            # izdrukā produktu un cenu

# ======================
# Kopsummas aprēķins (total)
# ======================

    elif command == "total":
        # pārbauda: vai komanda ir "total"

        items = load_list()
        # ielādē visus produktus no faila

        total = 0
        # izveido mainīgo kopsummai

        for item in items:
            # iziet cauri katram produktam

            total += item["price"]
            # pieskaita produkta cenu pie kopējās summas

        print(f"Kopā: {total:.2f} EUR")
        # izdrukā kopsummu ar 2 cipariem aiz komata

# ======================
# Saraksta notīrīšana (clear)
# ======================

    elif command == "clear":
        # pārbauda: vai komanda ir "clear"

        save_list([])
        # saglabā tukšu sarakstu (izdzēš visus produktus)

        print("Saraksts notīrīts")
        # izdrukā apstiprinājumu

# ======================
# Nezināma komanda (error)
# ======================

    else:
        # ja komanda nav atpazīta

        print("Nezināma komanda")
        # izdrukā kļūdas paziņojumu