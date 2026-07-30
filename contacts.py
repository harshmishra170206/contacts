# contacts.py
# A simple contact book program

contacts = {}

def add_contact(name, phone):
    contacts[name]=phone

def search_contacts(name):
    return contacts.get(name, "Not Found")

if __name__=="__main__":
    add_contact("Arun",9876543210)
    add_contact("Priya",9887766552)
    print("Arun's number: ",search_contacts("Arun"))
    print("Kabir's number: ",search_contacts("Kabir"))