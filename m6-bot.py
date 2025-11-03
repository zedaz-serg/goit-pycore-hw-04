def parse_input(user_input: str) -> tuple:
    try:
        parts = user_input.split()
        if not parts:
            return "", ()

        cmd = parts[0].strip().lower()
        args = parts[1:]
        
        return cmd, *args
    except Exception:
        return "", ()


def add_contact(args: list[str], contacts: dict) -> str:
    if len(args) != 2:
        return "Invalid arguments. Usage: add [name] [phone]"
    
    name, phone = args
    contacts[name] = phone
    return "Contact added."


def change_contact(args: list[str], contacts: dict) -> str:
    if len(args) != 2:
        return "Invalid arguments. Usage: change [name] [new_phone]"
        
    name, new_phone = args
    
    if name not in contacts:
        return f"Error: Contact '{name}' not found."
    
    contacts[name] = new_phone
    return "Contact updated."


def show_phone(args: list[str], contacts: dict) -> str:
    if len(args) != 1:
        return "Invalid arguments. Usage: phone [name]"
        
    name = args[0]
    
    if name not in contacts:
        return f"Error: Contact '{name}' not found."
    
    return contacts[name]


def show_all(contacts: dict) -> str:
    if not contacts:
        return "No contacts saved."
    
    output = "All contacts:\n"
    max_name_len = max(len(name) for name in contacts.keys())
    
    for name, phone in contacts.items():
        output += f"{name:<{max_name_len}}: {phone}\n"
    
    return output.strip()


def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    
    while True:
        try:
            user_input = input("Enter a command: ").strip()
            
            command, *args = parse_input(user_input)
        except Exception:
            command = ""
            args = []

        if command in ["close", "exit"]:
            print("Good bye!")
            break

        elif command == "hello":
            print("How can I help you?")

        elif command == "add":
            print(add_contact(args, contacts))

        elif command == "change":
            print(change_contact(args, contacts))

        elif command == "phone":
            print(show_phone(args, contacts))

        elif command == "all":
            print(show_all(contacts))

        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()