contacts = []

def add_contact():
    name = input("Enter name for new contact: ")
    number = input("Enter number for new contact: ")
    
    new_contact = {
        "name":name,
        "number":number
    }
    contacts.append(new_contact)

def remove_contact():
    number = input("Enter number of contact you want to delete: ")
    for i in range(len(contacts)):
        if number == contacts[i]["number"]:
            contacts.pop(i)
            break
        else:
            print("contact not found")

def read_contacts():
    return contacts

def update_contact():
    name = input("Enter name (press \"Enter\" to skip): ")
    number = input("Enter number (press\"Enter\" to skip): ")
    found = False
    
    if name:
        for i in range(len(contacts)):
            if name == contacts[i]["name"]:
                target = i
                print("contact found!")
                found = True
    elif number:
        for i in range(len(contacts)):
            if number == contacts[i]["number"]:
                target = i
                print("contact found!")
                found = True
    if not found:
        print("contact does not exist")
        return
    
    new_name = input("Enter new name (press \"Enter\" to skip): ")
    new_number = input("Enter new number (press\"Enter\" to skip): ")
    
    if new_name:
        contacts[target]["name"] = new_name
    if new_number:
        contacts[target]["number"] = new_number