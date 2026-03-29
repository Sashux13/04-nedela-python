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

        if len(sys.argv) < 5:
            # pārbauda: vai pietiek argumentu (nosaukums + cena)

            print("Lietošana: add <nosaukums> <daudzums> <cena>")
            # parāda pareizo lietošanu

            sys.exit()
            # pārtrauc programmu

        name = sys.argv[2]
        # paņem produkta nosaukumu

        try:
            # mēģina pārvērst ievadīto cenu par skaitli

            quantity = int(sys.argv[3])
            # paņem daudzumu un pārvērš par veselu skaitli

            price = float(sys.argv[4].replace(",", "."))
            # paņem cenu un pārvērš par skaitli

        except ValueError:
            # ja ievadītais daudzums vai cena nav derīgs skaitlis

            print("Daudzums vai cena nav derīgs skaitlis")
            # izdrukā kļūdas paziņojumu

            sys.exit()
            # pārtrauc programmu

        items = load_list()
        # ielādē esošo iepirkumu sarakstu no faila

        new_item = {
            "name": name,
            "price": price,
            "quantity": quantity
        }
        # izveido jaunu produktu kā dictionary

        items.append(new_item)
        # pievieno produktu sarakstam

        save_list(items)
        # saglabā visu sarakstu JSON failā

        total_price = price * quantity
        # izrēķina kopējo cenu (cena * daudzums)

        print(f"\n✓ \033[1mPievienots:\033[0m {name} × {quantity} ({price:.2f} EUR/gab.) = {total_price:.2f} EUR\n")
        # izvada paziņojumu

# ======================
# Saraksta attēlošana (list)
# ======================

    elif command == "list":
        # pārbauda: vai komanda ir "list"

        items = load_list()
        # ielādē visus produktus no faila

        if len(items) == 0:
            # pārbauda: vai saraksts ir tukšs

            print("\n\033[1mIepirkumu saraksts ir tukšs:\033[0m\n")
            # izdrukā ziņu, ja nav produktu

            sys.exit()
            # pārtrauc programmu

        print("\n\033[1mIepirkumu saraksts:\033[0m\n")
        # izdrukā virsrakstu boldā

        for index, item in enumerate(items, start=1):
            # iziet cauri katram produktam un pievieno kārtas numuru

            line_total = item["price"] * item["quantity"]
            # izrēķina viena produkta kopējo summu

            print(f"{index}. {item['name']} × {item['quantity']} — {item['price']:.2f} EUR/gab. — {line_total:.2f} EUR")
            # izdrukā produkta numuru, nosaukumu, daudzumu, cenu par gabalu un rindas summu

        print()
        # tukša rinda pēc saraksta

# ======================
# Kopsummas aprēķins (total)
# ======================

    elif command == "total":
        # pārbauda: vai komanda ir "total"

        items = load_list()
        # ielādē visus produktus no faila

        if len(items) == 0:
            # pārbauda: vai saraksts ir tukšs

            print("\n\033[1mIepirkumu saraksts ir tukšs:\033[0m\n")
            # izdrukā ziņu, ja nav produktu

            sys.exit()
            # pārtrauc programmu

        total = 0  # kopējā summa EUR
        units = 0  # kopējais vienību skaits
        count = len(items)  # produktu skaits sarakstā

        for item in items:
            
            total += item["price"] * item["quantity"]
            # pieskaita katra produkta kopējo cenu (cena * daudzums)

            units += item["quantity"]
            # pieskaita kopējo vienību skaitu

        print(f"\n\033[1mKopā:\033[0m {total:.2f} EUR ({units} vienības, {count} produkti)\n")
        # izvada kopsavilkumu

# ======================
# Saraksta notīrīšana (clear)
# ======================

    elif command == "clear":
        # pārbauda: vai komanda ir "clear"

        save_list([])
        # saglabā tukšu sarakstu (izdzēš visus produktus)

        print("\n\033[1mIepirkumu saraksts notīrīts:\033[0m")
        # izdrukā apstiprinājumu

        print()
        # tukša rinda pēc saraksta

# ======================
# Nezināma komanda (error)
# ======================

    else:
        # ja komanda nav atpazīta

        print("Nezināma komanda")
        # izdrukā kļūdas paziņojumu