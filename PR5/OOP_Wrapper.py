
class Employee:
    def __init__(self, employee_id, name, age, salary):
        self.__employee_id = employee_id
        self.name = name
        self.age = age
        self.__salary = salary

    def get_employee_id(self):
        return self.__employee_id

    def set_employee_id(self, employee_id):
        self.__employee_id = employee_id

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        self.__salary = salary

    def display(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Employee ID: {self.__employee_id}")
        print(f"Salary: {self.__salary}")

    def __del__(self):
        print(f"Employee ID {self.__employee_id} is destroyed")

#________________________________________________________________________


class Manager(Employee):
    def __init__(self, employee_id, name, age, salary, department):
        super().__init__(employee_id, name, age, salary)
        self.department = department

    def display(self):
        super().display()
        print(f"Department: {self.department}")

    def __del__(self):
        print(f"Manager {self.name} is destroyed")

#________________________________________________________________________


class Developer(Employee):
    def __init__(self, employee_id, name, age, salary, programming_language):
        super().__init__(employee_id, name, age, salary)
        self.programming_language = programming_language

    def display(self):
        super().display()
        print(f"Programming Language: {self.programming_language}")

    def __del__(self):
        print(f"Developer {self.name} is destroyed")

#________________________________________________________________________


# Storage Lists

emp = []
mgr = []
dev = []


while True:

    print("\n--- Python OOP Project: Employee Management System ---")

    print("\n1. Create an Employee")
    print("2. Create a Manager")
    print("3. Create a Developer")
    print("4. Show Details")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

#________________________________________________________________________


    if choice == 1:

        print("\n----- Create Employee -----")

        emp_id = input("Enter Employee ID: ")
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        salary = int(input("Enter Salary: "))

        emp.append(Employee(emp_id, name, age, salary))

        print("..... Employee Created Successfully!.....")
        print("=" * 80)

#________________________________________________________________________


    elif choice == 2:

        print("\n----- Create Manager -----")

        manager_id = input("Enter Manager ID: ")
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        salary = int(input("Enter Salary: "))
        department = input("Enter Department: ")

        mgr.append(Manager(manager_id, name, age, salary, department))

        print("..... Manager Created Successfully!.....")
        print("=" * 80)

#________________________________________________________________________


    elif choice == 3:

        print("\n----- Create Developer -----")

        developer_id = input("Enter Developer ID: ")
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        salary = int(input("Enter Salary: "))
        programming_language = input("Enter Programming Language: ")

        dev.append(Developer(developer_id, name, age, salary, programming_language))

        print("..... Developer Created Successfully!.....")
        print("=" * 80)

#________________________________________________________________________


    elif choice == 4:

        print("\n----- Show Details -----")

        print("\n1. Employee")
        print("2. Manager")
        print("3. Developer")

        show = int(input("\nEnter your choice: "))

        if show == 1:

            if emp == []:
                print("No Employee found.")
            else:
                for obj in emp:
                    obj.display()

        elif show == 2:

            if mgr == []:
                print("No Manager found.")
            else:
                for obj in mgr:
                    obj.display()

        elif show == 3:

            if dev == []:
                print("No Developer found.")
            else:
                for obj in dev:
                    obj.display()

        else:
            print("Invalid Choice. Please try again.")

        print("=" * 80)

#________________________________________________________________________


    elif choice == 5:

        print("\nThank You!")
        print("Exiting the Employee Management System.")
        break

#________________________________________________________________________


    else:

        print("\nInvalid Choice. Please try again.")

        print("\n--- Choose another operation ---")
        print("=" * 80)
