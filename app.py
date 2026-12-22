contacts = [
    {"name": "Papa", "phone": "+99890-222-33-44"},
    {"name": "Guljamila", "phone": "+99800-555-66-77"},
    {"name": "IT mugallim", "phone": "+99800-888-99-00"},
]

def contacts():
    for c in contacts:
        print(c["name"], "-", c["phone"])


def add():
    name = input("Atı: ")
    for c in contacts:
        if c["name"] == name:
            print("Bul kontakt bar")
            break

    phone = input("Nomeri: ")
    new = {"name": name, "phone": phone}
    contacts.append(new)
    print("Kontakt saqlandi!")


def search():
    name = input("Atı: ")
    for c in contacts:
        if c["name"] == name:
            print("Nomeri:", c["phone"])
            return

    print("Bunday kontakt joq")


def delete():
    name = input("Atı: ")
    for c in contacts:
        if c["name"] == name:
            contacts.remove(c)
            print("Kontakt óshirildi!")
            break

    print("Bunday kontakt joq")


def telefon_contact():
    """Tiykarǵı funkciya: menyudı while menen qaytalaydı."""
    while True:
        print("1. Kontaktlar")
        print("2. Kontakt qosıw")
        print("3. Izlew")
        print("4. Kontaktti óshiriw")
        print("5. Shıǵıw")

        try:
            choice = int(input("Tańlań (1-5): "))
        except ValueError:
            print("Tek san kerek")
            continue

        match choice:
            case 1:
                contacts()
            case 2:
                add()
            case 3:
                search()
            case 4:
                delete()
            case 5:
                break


telefon_contact()
