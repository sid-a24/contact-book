import json

FILENAME = "contacts.json"

def load_contacts():
    try:
        with open(FILENAME,"r"):
            return json.load(FILENAME)
    except FileNotFoundError:
        return{}
def save_contacts(data):
    with open(FILENAME,"w"):
        json.dump(data, FILENAME, indent=2)

def add_contact(contacts,name,phone,email):
    contacts[name] = {"phone" : phone, "email" : email}
    save_contacts(contacts) 

def list_contacts(contacts):
    for name,info in contacts.items():
        print(name)
        print(info["phone"])
        print(info["email"])

if __name__ == "__main__":
    pass