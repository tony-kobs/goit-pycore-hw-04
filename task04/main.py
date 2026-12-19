def parse_input(user_input):
    parts = user_input.strip().split()
    if not parts:
        return "", []

    command = parts[0].lower()
    return command, parts[1:]


def add_contact(args, contacts):
    if len(args) != 2:
        return "Invalid command."

    name, phone = args
    contacts[name] = phone
    return "Contact added."


def change_contact(args, contacts):
    if len(args) != 2:
        return "Invalid command."

    name, phone = args
    if name not in contacts:
        return "Contact not found."

    contacts[name] = phone
    return "Contact updated."


def show_phone(args, contacts):
    if len(args) != 1:
        return "Invalid command."

    name = args[0]
    if name not in contacts:
        return "Contact not found."

    return contacts[name]


def show_all(contacts):
    if not contacts:
        return "No contacts."

    return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())


def main():
    contacts = {}
    print("Welcome to the assistant bot!")

    while True:
        command, args = parse_input(input("Enter a command: "))

        if command in ("close", "exit"):
            if args:
                print("Invalid command.")
            else:
                print("Good bye!")
                break
        elif command == "hello":
            print("How can I help you?" if not args else "Invalid command.")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts) if not args else "Invalid command.")
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
