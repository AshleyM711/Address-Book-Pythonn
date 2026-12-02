# Code Your Import statments below to import your Contacts class as well as your search and sorting functions (you will build these yourself!!!!):
from phone_information import Contact
from algorithms import quick_sort, binary_search

# ---------------------------------------- DO NOT MODIFY THE CODE BELOW THIS LINE ! IF YOU MODIFY THE BELOW CODE YOU WILL GET A 0 ! ---------------------------------------- #
# THIS CODE IS NECESSARY TO RUN YOUR FILES! 
#these imports let us create fake data below
#if the import does not work, open your Terminal and type: pip install Faker
from faker import Faker
# random lets the contact_list be extra shuffled so you can do your sorting algorithm
import random
#fake lets us create fake data
fake = Faker()

# Creates 11 instances of the Contact class (WHICH YOU MUST BUILD -- SEE PHONE_INFORMATION.PY), 10 of which use entirely random fake data
# NOTE: all of these calls (fake.first_name(), etc) return a string 
person1 = Contact(fake.first_name(), fake.last_name(), fake.phone_number())
person2 = Contact(fake.first_name(), fake.last_name(), fake.phone_number())
person3 = Contact(fake.first_name(), fake.last_name(), fake.phone_number())
person4 = Contact(fake.first_name(), fake.last_name(), fake.phone_number())
person5 = Contact(fake.first_name(), fake.last_name(), fake.phone_number())
person6 = Contact(fake.first_name(), fake.last_name(), fake.phone_number())
person7 = Contact(fake.first_name(), fake.last_name(), fake.phone_number())
person8 = Contact(fake.first_name(), fake.last_name(), fake.phone_number())
person9 = Contact(fake.first_name(), fake.last_name(), fake.phone_number())
person10 = Contact(fake.first_name(), fake.last_name(), fake.phone_number())
person11 = Contact("Stephen", "Colbert", fake.phone_number())

# THIS IS THE CONTACT LIST YOU WILL BE USING BELOW to SEARCH THROUGH
contact_list = [person1, person2, person3, person4, person5, person6, person7, person8, person9, person10, person11]
# THE LIST HAS BEEN SHUFFLED. THIS WILL BE RANDOM EVERY TIME. YOU HAVE NO IDEA WHERE ANY CONTACT IS!
random.shuffle(contact_list)
# ---------------------------------------- DO NOT MODIFY THE CODE ABOVE THIS LINE ! IF YOU MODIFY THE ABOVE CODE YOU WILL GET A 0 ! ---------------------------------------- #

# Code the remainder of your program below. See assignment for requirements.
quick_sort(contact_list)

print("Welcome!")
print("\n1. Show all contacts\n2. Add new contact\n3. Serch for a specific contact\n4. Quit the program")
choice = int(input("Enter your Choice: "))
while ( choice != 4):
    if choice == 1:
        if len(contact_list) == 0:
            print ("no contacts avaliable")
        else:
            for contact in contact_list:
                str(print(contact.first_name,contact.last_name, contact.mobile_number))
    elif (choice == 2):
        first = input("enter the first name: ")
        last = input("enter the last name: ")
        phone = input("enter the phone number: ")
        newContact = Contact(first, last, phone)
        contact_list.append(newContact)
        print ("contact has been added")
        quick_sort(contact_list)
    elif(choice == 3):
        firstName = input("what is the first name:")
        lastName = input("what is the last name:")
        target = Contact(firstName, lastName, "")
        found = binary_search(contact_list, 0, len(contact_list) -1, target)
        if found == -1:
            print("contact not found.")
        else: 
            print("Contact found:")
            print (contact_list[found].first_name, contact_list[found].last_name, contact_list[found].mobile_number)
    elif(choice == 4):
        break

    else:
        print("invalid choice, try again.")
    print("\n1. Show all contacts\n2. Add new contact\n3. Serch for a specific contact\n4. Quit the program")
    choice = int(input("Enter your Choice: "))