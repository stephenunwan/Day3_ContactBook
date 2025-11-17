import json

def add():
    name = input("What is the name of the person: ").strip().title()
    phone_number = input("what is the person's phone number: ")
    if phone_number.startswith("+"):
        if not phone_number[1:].isdigit():
            print("Invalid phone number. Use only digits after +")
            return
    else:
        if not phone_number.isdigit():
            print("Invalid phone number. Use digits only")
            return
    contact_book[name] = phone_number
    print(f"Successfully added NAME:{name} with NUMBER:{phone_number}")
    return

def update():
    search = input("What's the name of the person you're searching for: ").strip().title()
    for key, value in list(contact_book.items()):
        if search == key:
            print(f"Name and Number found. Name: {key}   Number: {value}")
            while True:
                changes = input("Are you changing name or number?: ").lower()
                if changes == "name":
                    new_name = input("Input the new name: ").strip().title()
                    contact_book[new_name] = contact_book[key]
                    del contact_book[key]
                    break
    

                if changes == "number":
                    new_number = input("Input the new number: ")
                    if new_number.startswith("+"):
                        if not new_number[1:].isdigit():
                            print("Invalid phone number. Use only digits after +")
                            return
                    else:
                        if not new_number.isdigit():
                            print("Invalid phone number. Use digits only")
                            return
                    contact_book[key] = new_number
                    break

                else:
                    print("Please input 'name' or 'number'")
                    continue
            print("Name/Number updated successfully")
            return
            
    print("Contact wasn't found.")
    return

def search():
    search = input("What's the name of the person you're searching for: ").strip().title()
    for key, value in list(contact_book.items()):
        if search == key:
            print(f"Name and Number found. Name: {key}   Number: {value}")   
            print("Search Completed")
            return
    print("Contact wasn't found.")
    return

def delete():
    search_name = input("What's the name of the person you want to delete?: ").strip().title()
    for key, value in list(contact_book.items()):
        if search_name == key:
            print(f"Name and Number found. Name: {key}   Number: {value}")  
            while True:
                confirm_message = input(f"Are you sure you want to delete Name: {key}   Number: {value} yes/no: ").lower()
                if confirm_message == "yes":
                    del contact_book[key]
                    print("Delete confirmed")
                    break
                    

                elif confirm_message == "no":
                    print("Contact not deleted.")
                    break

                else:
                    print("Please type in yes or no.")
                    continue
            return
    print("Contact not found.")
    return

contact_book = {

}

actions ={
    "add": add,
    "update": update,
    "search": search,
    "delete": delete
}


try:
    with open("contact_book.json", "r") as file:
        contact_book = json.load(file)

except FileNotFoundError:
    pass


while True:
    print("Available actions:\n" + "\n".join(actions) + "\nquit")
    user_choice = input(f"What action do you want to perform on the contact book?: ").strip().lower()
    if user_choice == "quit":
        break

    elif user_choice not in actions:
        print("Invalid. Choose an available action.")

    else:
        actions[user_choice]()
        


with open("contact_book.json", "w") as file:
    json.dump(contact_book, file)
    
