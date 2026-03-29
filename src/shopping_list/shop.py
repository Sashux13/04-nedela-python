# ======================
# Imports
# ======================

# Toolbox darbam ar komandrindas argumentiem (sys.argv)
import sys

from storage import load_list, save_list, get_price, set_price
# importējam iepirkumu saraksta un cenu datubāzes funkcijas

from utils import calc_line_total, calc_grand_total, count_units
# importējam palīgfunkcijas no utils.py, lai neveiktu aprēķinus šajā failā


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
            # pārbauda: vai pietiek argumentu (nosaukums + daudzums)

            print("Lietošana: add <nosaukums> <daudzums>")
            sys.exit()

        name = sys.argv[2].strip().capitalize()
        # produkta nosaukums

        try:
            quantity = int(sys.argv[3])
            # daudzums

        except ValueError:
            print("Daudzums nav derīgs skaitlis")
            sys.exit()

        if quantity <= 0:
            # pārbauda: vai daudzums ir pozitīvs

            print("Daudzumam jābūt lielākam par 0")
            sys.exit()

        saved_price = get_price(name)
        # mēģina atrast iepriekš saglabātu cenu

        if saved_price is not None:
            # ja cena ir atrasta datubāzē

            print(f"\nAtrasta cena: {saved_price:.2f} EUR/gab.\n")
            # parāda atrasto cenu

            choice = input("[A]kceptēt / [M]ainīt? > ").strip().lower()
            # nolasa lietotāja izvēli

            if choice == "a":
                # ja lietotājs akceptē cenu

                price = saved_price
                # izmanto saglabāto cenu

            elif choice == "m":
                # ja lietotājs grib mainīt cenu

                try:
                    price = float(input("Jaunā cena: > ").replace(",", "."))
                    # nolasa jauno cenu

                except ValueError:
                    print("Cena nav derīgs skaitlis")
                    sys.exit()

                if price <= 0:
                    print("Cenai jābūt lielākai par 0")
                    sys.exit()

                set_price(name, price)
                # saglabā jauno cenu

            else:
                print("Nezināma izvēle")
                sys.exit()

        else:
            # ja cena nav atrasta datubāzē

            print("\nCena nav zināma.\n")
            # izdrukā ziņu lietotājam

            try:
                price = float(input("Ievadi cenu: > ").replace(",", "."))
                # nolasa cenu no lietotāja

            except ValueError:
                print("Cena nav derīgs skaitlis")
                sys.exit()

            if price <= 0:
                print("Cenai jābūt lielākai par 0")
                sys.exit()

            set_price(name, price)
            # saglabā jauno cenu datubāzē

        items = load_list()
        # ielādē esošo sarakstu

        new_item = {
            "name": name,
            "price": price,
            "quantity": quantity
        }
        # izveido jaunu produktu

        items.append(new_item)
        # pievieno sarakstam

        save_list(items)
        # saglabā sarakstu

        total_price = calc_line_total(new_item)
        # aprēķina kopējo cenu

        print(f"\n✓ \033[1mPievienots:\033[0m {name} × {quantity} ({price:.2f} EUR/gab.) = {total_price:.2f} EUR\n")
            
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

            line_total = calc_line_total(item)
            # izsauc funkciju no utils.py, kas aprēķina viena produkta kopējo cenu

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

        total = calc_grand_total(items)
        # aprēķina visu produktu kopējo summu

        units = count_units(items)
        # saskaita kopējo vienību skaitu

        count = len(items)
        # nosaka produktu skaitu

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