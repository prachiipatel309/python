class JournalManager:

    def __init__(self):
        self.filename = "journal.txt"

#_________________________________________________________________________


    def add_entry(self):

     entry = input("\nEnter your journal entry: ")

     if entry == "":
         print("Entry cannot be empty!")

     else:
         try:
             file = open(self.filename, "a")

             file.write(entry)
             file.write("\n")

             file.close()

             print("Entry added successfully!")

         except Exception:
             print("Error while adding entry!")


#_________________________________________________________________________


    def view_entries(self):

     try:
         file = open(self.filename, "r")
         print(file.read())
         file.close()

     except FileNotFoundError:
         print("No journal entries found. Start by adding a new entry!")

     except PermissionError:
         print("Permission denied!")

     except Exception as e:
         print("Error while reading file:", e)


#_________________________________________________________________________


    
    def search_entry(self):

        search = input("\nEnter keyword or date: ")

        try:
            file = open(self.filename, "r")

            for entry in file:
                if search in entry:
                    print(entry)

            file.close()

        except FileNotFoundError:
            print("Journal file does not exist!")

        except Exception:
            print("Error while searching!")



# ______________________________________________________________________


    def delete_entries(self):
   
           if input("\nAre you sure you want to delete all entries? (yes/no): ") == "yes":
   
               try:
                   file = open(self.filename, "w")
                   file.close()
   
                   print("All journal entries have been deleted.")
   
               except PermissionError:
                   print("Permission denied!")
   
               except Exception as e:
                   print("Error while deleting:", e)
   
           else:
               print("Deletion cancelled!")


#_________________________________________________________________________


journal = JournalManager()

print("Welcome to Personal Journal Manager")

while True:

    print("\nPlease select an option:")
    print("1. Add a New Entry")
    print("2. View All Entries")
    print("3. Search for an Entry")
    print("4. Delete All Entries")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ")

    if choice == '1':
        journal.add_entry()


    elif choice == '2':
        journal.view_entries()


    elif choice == '3':
        journal.search_entry()


    elif choice == '4':
        journal.delete_entries()


    elif choice == '5':
        print("Exiting the program. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
