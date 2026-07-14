class Student:
    all_students = []

    def __init__(self, name, roll_number, marks):
        self.name = name
        self.roll_number = roll_number
        self.marks = marks
    
def menu():
  while True:
    print("\n============= Student Mgmt System===========")
    print("1. Add Student")
    print("2. Update Marks")
    print("3. Show All Student")
    print("4. Exit")

    choice = input("Enter your option(1-4): ")
    if choice == "1":
        Student.add_student()

    elif choice == "2":
        Student.update_marks()

    elif choice == "3":
        Student.show_all_students()

    elif choice == "4":
        print("Exiting Stu. Mgmt System , bye")
        break

    else:
        print("invalid choice , please try again.")
        
#         student.menu()
    
# if __name__ == "main":
#     while True:
#         student.menu()


    