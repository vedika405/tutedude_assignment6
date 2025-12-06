class phonebook:
    phone_directory = []

    def __init__(self, name ,phone_number):
        self.name = name 
        self.phone = phone_number
        phonebook.phone_directory.append(self)

    def show_contact(self):
        return f"name:{self.name},contact number:{self.phone}"

    @classmethod
    def show_all_contact(cls):
        if len(cls.phone_directory) == 0:
            print("No contacts found in the directory1!")
        else:
            for contact in cls.phone_directory:
                print(contact.show_contact())
c1 = phonebook("john", 9876543298)
print(phonebook.phone_directory)
print(c1.show_contact())